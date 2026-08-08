from zhipuai import ZhipuAI
from src.config import ZHIPUAI_API_KEY
from src.models import memory_store, db_instance
import json
import os
from datetime import datetime

client = ZhipuAI(api_key=ZHIPUAI_API_KEY)

class MemoryAgent:
    def __init__(self):
        self.client = client
        from src.config import LOG_DIR
        self.log_dir = LOG_DIR
        os.makedirs(self.log_dir, exist_ok=True)

    def log_glm_request(self, model, messages, temperature, response, agent_type="记忆"):
        """记录发送给GLM的完整数据"""
        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        log_file = os.path.join(self.log_dir, f'glm_requests_{datetime.now().strftime("%Y-%m-%d")}.log')
        
        log_entry = {
            "timestamp": timestamp,
            "agent_type": agent_type,
            "model": model,
            "temperature": temperature,
            "request_messages": messages,
            "response_content": response
        }
        
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(json.dumps(log_entry, ensure_ascii=False, indent=2))
            f.write('\n' + '='*80 + '\n')
        
        print('\n' + '='*60)
        print(f'[GLM请求日志 - {agent_type}] {timestamp}')
        print('='*60)
        print(f'模型: {model}')
        print(f'温度: {temperature}')
        print('-'*60)
        print('发送的消息:')
        for msg in messages:
            print(f"  角色: {msg['role']}")
            print(f"  内容: {msg['content'][:200]}...")
        print('-'*60)
        print(f'回复内容: {response[:200]}...')
        print('='*60 + '\n')

    def recall(self, user_input: str, conversation_id: int = None, user_id: int = None) -> dict:
        search_results = memory_store.search(user_input, k=10, user_id=user_id)

        prompt = f"""基于以下记忆片段，回答用户的问题。如果记忆中没有相关信息，请如实告知用户。

记忆片段：
{chr(10).join([f'- {r["content"]}' for r in search_results])}

用户问题：{user_input}
"""
        messages = [{"role": "user", "content": prompt}]
        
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
            response=response_text,
            agent_type="记忆检索"
        )

        if conversation_id:
            db_instance.add_message(conversation_id, "user", user_input, "memory")
            db_instance.add_message(conversation_id, "assistant", response_text, "memory")

        return {
            "response": response_text,
            "intent": "memory",
            "memories_found": len(search_results)
        }

memory_agent = MemoryAgent()
