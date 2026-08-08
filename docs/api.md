# API文档

## 基础信息

- 基础URL: `http://localhost:8000/api`
- 数据格式: JSON

## 接口列表

### 1. 健康检查

**GET** `/health`

检查服务是否正常运行。

**响应示例:**
```json
{
  "status": "ok",
  "timestamp": "2024-01-01T12:00:00Z"
}
```

### 2. 智能对话

**POST** `/chat`

与智能体进行对话。

**请求体:**
```json
{
  "message": "你好",
  "user_id": 1,
  "conversation_id": null
}
```

**响应示例:**
```json
{
  "response": "你好！我是岁安，很高兴为你服务。",
  "intent": "chat",
  "conversation_id": 1
}
```

### 3. 图片对话

**POST** `/chat/image`

上传图片进行对话。

**请求参数:**
- `message`: 用户消息（可选）
- `user_id`: 用户ID（可选）
- `conversation_id`: 对话ID（可选）
- `image`: 图片文件

### 4. 获取历史记录

**GET** `/chat/history`

获取对话历史记录。

**查询参数:**
- `user_id`: 用户ID（可选，不传则返回所有）

### 5. 工作流相关

**GET** `/workflow/latest`

获取最新的工作流数据。

**GET** `/workflow/stream`

SSE实时推送工作流更新。

**GET** `/workflow/history`

获取历史工作流列表。

**GET** `/workflow/detail/{workflow_id}`

获取指定工作流的完整数据。
