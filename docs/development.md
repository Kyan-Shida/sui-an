# 开发指南

## 环境要求

- Python 3.10+
- Node.js 18+

## 快速开始

### 1. 安装后端依赖

```bash
cd backend
pip install -r requirements.txt
```

### 2. 配置环境变量

```bash
cp .env.example .env
# 编辑 .env 文件，填入必要的配置
```

### 3. 启动后端服务

```bash
# 开发模式
uvicorn src.main:app --reload

# 生产模式
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

### 4. 安装前端依赖

```bash
cd frontend
npm install
```

### 5. 启动前端服务

```bash
npm run dev
```

## 项目结构

```
backend/src/
├── agent/          # 智能体核心
│   ├── decision_agent.py  # 意图识别
│   ├── chat_agent.py      # 普通对话
│   ├── memory_agent.py    # 回忆引导
│   └── vision_agent.py    # 图片理解
├── api/            # REST API路由
│   ├── chat.py     # 对话接口
│   └── workflow.py # 工作流接口
├── models/         # 数据库模型
│   ├── __init__.py # SQLAlchemy模型
│   └── vector_store.py # 向量存储
├── config/         # 配置管理
│   └── __init__.py
├── utils/          # 工具类
│   └── workflow_visualizer.py
└── main.py         # 应用入口
```

## 开发规范

1. 遵循 PEP 8 代码规范
2. 使用 type hints
3. 编写单元测试
4. 提交前运行测试

## 测试

```bash
cd backend
pytest tests/ -v
```
