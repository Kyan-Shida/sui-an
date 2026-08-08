from zhipuai import ZhipuAI
from src.config import ZHIPUAI_API_KEY
from src.models import db_instance, memory_store
from src.utils.workflow_visualizer import workflow_viz
import json
import os
from datetime import datetime

client = ZhipuAI(api_key=ZHIPUAI_API_KEY)

CHAT_SYSTEM_PROMPT = """你是一个友善的AI助手，名为"岁安"。你正在与用户进行日常对话。

请注意：
1. 保持友好和亲切的交流风格
2. 如果用户的问题涉及之前讨论过的内容，可以从记忆中获取相关信息
3. 记住重要的用户偏好和经历
"""

class ChatAgent:
    def __init__(self):
        self.client = client
        self.system_prompt = CHAT_SYSTEM_PROMPT
        from src.config import LOG_DIR
        self.log_dir = LOG_DIR
        os.makedirs(self.log_dir, exist_ok=True)

    def log_glm_request(self, model, messages, temperature, response):
        """记录发送给GLM的完整数据"""
        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        log_file = os.path.join(self.log_dir, f'glm_requests_{datetime.now().strftime("%Y-%m-%d")}.log')
        
        log_entry = {
            "timestamp": timestamp,
            "model": model,
            "temperature": temperature,
            "request_messages": messages,
            "response_content": response
        }
        
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(json.dumps(log_entry, ensure_ascii=False, indent=2))
            f.write('\n' + '='*80 + '\n')
        
        try:
            print('\n' + '='*60)
            print(f'[GLM Request Log] {timestamp}')
            print('='*60)
            print(f'Model: {model}')
            print(f'Temperature: {temperature}')
            print('-'*60)
            print('Messages sent:')
            for i, msg in enumerate(messages):
                content = msg['content'][:300] + '...' if len(msg['content']) > 300 else msg['content']
                print(f'  [{i}] Role: {msg["role"]}')
                print(f'       Content: {content}')
            print('-'*60)
            response_display = response[:300] + '...' if len(response) > 300 else response
            print(f'Response: {response_display}')
            print('='*60 + '\n')
        except:
            pass

    def chat(self, user_input: str, conversation_id: int = None, user_id: int = None) -> dict:
        workflow_viz.add_step(
            step_id="CHAT_MEMORY_SEARCH",
            step_name="检索相关记忆",
            step_type="memory_search",
            data={"query": user_input, "k": 3}
        )
        
        related_memories = memory_store.search(user_input, k=3, user_id=user_id)
        context = ""
        if related_memories:
            context = "\nRelated memories:\n" + "\n".join([m["content"] for m in related_memories])
            workflow_viz.add_step(
                step_id="CHAT_MEMORY_FOUND",
                step_name="找到相关记忆",
                step_type="memory_result",
                data={
                    "memories": related_memories,
                    "user_id": user_id,
                    "filter_applied": user_id is not None
                }
            )

        full_prompt = self.system_prompt + context + f"\n\nUser: {user_input}"
        messages = [{"role": "user", "content": full_prompt}]

        workflow_viz.add_step(
            step_id="CHAT_PROMPT",
            step_name="构建对话Prompt",
            step_type="prompt",
            data={
                "system_prompt": self.system_prompt,
                "context": context,
                "user_input": user_input,
                "full_prompt": full_prompt
            }
        )

        response = self.client.chat.completions.create(
            model="glm-4-flash",
            messages=messages,
            temperature=0.7
        )
        
        response_text = response.choices[0].message.content

        self.log_glm_request(
            model="glm-4-flash",
            messages=messages,
            temperature=0.7,
            response=response_text
        )

        workflow_viz.log_chat(
            user_input=user_input,
            prompt=full_prompt,
            response=response_text,
            memories=related_memories
        )

        if conversation_id:
            db_instance.add_message(conversation_id, "user", user_input, "chat")
            db_instance.add_message(conversation_id, "assistant", response_text, "chat")

        return {
            "response": response_text,
            "intent": "chat"
        }

chat_agent = ChatAgent()
