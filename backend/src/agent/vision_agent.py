from zhipuai import ZhipuAI
from src.config import ZHIPUAI_API_KEY
from src.models import db_instance

client = ZhipuAI(api_key=ZHIPUAI_API_KEY)

class VisionAgent:
    def __init__(self):
        self.client = client

    def process_image(self, image_data: str, user_input: str = None, conversation_id: int = None, user_id: int = None) -> dict:
        if user_input:
            prompt = f"用户问题：{user_input}\n\n请根据图片回答用户的问题。"
        else:
            prompt = "请描述这张图片的内容。"

        response = self.client.chat.completions.create(
            model="glm-4v",
            messages=[{
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": f"data:image/jpeg;base64,{image_data}"}
                ]
            }]
        )
        
        response_text = response.choices[0].message.content

        if conversation_id:
            db_instance.add_message(conversation_id, "user", f"[图片] {user_input or '请描述这张图片'}", "vision")
            db_instance.add_message(conversation_id, "assistant", response_text, "vision")

        return {
            "response": response_text,
            "intent": "vision"
        }

vision_agent = VisionAgent()
