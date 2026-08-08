from zhipuai import ZhipuAI
from src.config import ZHIPUAI_API_KEY
import json
import os
from datetime import datetime
from src.utils.workflow_visualizer import workflow_viz

client = ZhipuAI(api_key=ZHIPUAI_API_KEY)

INTENT_CLASSIFICATION_PROMPT = """你是一个意图识别专家。请分析用户输入，判断用户的意图类型。

可分类的意图：
1. chat - 普通对话：闲聊、问答、讨论等日常交流
2. memory - 回忆引导：用户询问过去的事情、经历、记忆相关内容
3. vision - 图片理解：用户上传图片并希望理解图片内容

请根据用户输入返回一个最合适的意图类型（只能返回 chat/memory/vision 其中之一）。

用户输入：{user_input}
"""

class DecisionAgent:
    def __init__(self):
        self.client = client
        from src.config import LOG_DIR
        self.log_dir = LOG_DIR
        os.makedirs(self.log_dir, exist_ok=True)

    def log_glm_request(self, model, messages, temperature, response, agent_type="决策"):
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
        
        try:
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
        except:
            pass

    def classify_intent(self, user_input: str) -> str:
        prompt = INTENT_CLASSIFICATION_PROMPT.format(user_input=user_input)
        messages = [{"role": "user", "content": prompt}]
        
        workflow_viz.add_step(
            step_id="DECISION_PROMPT",
            step_name="构建意图识别Prompt",
            step_type="prompt",
            data={
                "prompt_template": INTENT_CLASSIFICATION_PROMPT,
                "user_input": user_input,
                "full_prompt": prompt
            }
        )
        
        response = self.client.chat.completions.create(
            model="glm-4-flash",
            messages=messages,
            temperature=0.7
        )
        
        intent = response.choices[0].message.content.strip().lower()

        workflow_viz.log_decision(
            user_input=user_input,
            intent=intent,
            prompt=prompt,
            response=intent
        )

        self.log_glm_request(
            model="glm-4-flash",
            messages=messages,
            temperature=0.7,
            response=intent,
            agent_type="决策"
        )
        
        return intent

    def decide(self, user_input: str, has_image: bool = False) -> str:
        if has_image:
            return "vision"
        return self.classify_intent(user_input)

decision_agent = DecisionAgent()
