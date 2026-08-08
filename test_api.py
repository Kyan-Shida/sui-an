import requests
import json

print("=== 测试对话API ===")

print("\n1. 测试普通对话...")
resp = requests.post(
    "http://localhost:8000/api/chat/",
    json={"message": "你好，你叫什么名字？", "user_id": 1}
)
print(f"状态码: {resp.status_code}")
data = resp.json()
print(f"意图: {data.get('intent')}")
response_text = data.get("response", "")
print(f"回复: {response_text[:200]}")

print("\n2. 测试记忆引导...")
resp = requests.post(
    "http://localhost:8000/api/chat/",
    json={"message": "我之前叫什么名字？", "user_id": 1}
)
print(f"状态码: {resp.status_code}")
data = resp.json()
print(f"意图: {data.get('intent')}")
print(f"回复: {data.get('response', '')[:200]}")

print("\n=== 对话API测试完成 ===")
