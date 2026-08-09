# 📔 岁安 · AI回忆录 Sui-An

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Vue 3](https://img.shields.io/badge/Vue-3.x-4FC08D?logo=vue.js&logoColor=white)](https://vuejs.org/)
[![智谱 GLM](https://img.shields.io/badge/GLM-AI%E7%94%9F%E6%88%90-0077FF?logo=zhipuai&logoColor=white)](https://open.bigmodel.cn/)
[![SQLite](https://img.shields.io/badge/SQLite-%E9%BB%98%E8%AE%A4%E6%94%AF%E6%8C%81-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Docker](https://img.shields.io/badge/Docker-%E6%94%AF%E6%8C%81%E9%83%A8%E7%BD%B2-2496ED?logo=docker&logoColor=white)](https://www.docker.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)


> 
> 💛 **项目理念**：岁序安然，回忆长存。
> 
> 
> 一款基于大语言模型的个人数字回忆录系统，帮你珍藏人生片段、梳理时光脉络，用AI唤醒温暖记忆，打造专属于你的私有数字时光宝库。

## 📖 项目介绍

**岁安·AI回忆录**是一款面向个人与家庭的轻量化数字记忆管理平台，采用前后端分离架构，默认本地轻量数据库，支持一键启动与私有化部署。

你可以录入文字回忆、上传老照片、标记人生重要节点，平台会自动按时间线梳理记忆脉络；结合大语言模型与Agent工作流技术，可自动生成叙事化回忆文章、模拟跨时空对话、智能总结人生阶段故事，让零散的记忆变得鲜活、完整、可回溯。

项目兼顾隐私性与易用性，所有记忆数据默认本地存储，可完全离线私有化部署，既适合打造个人成长回忆录，也可用于家族记忆整理、旅行纪念册、人生里程碑归档等场景。

## ✨ 核心特性

### ✅ 已落地能力

- 🕰️ **时光轴记忆库**
按时间线全景呈现所有回忆，支持按年份、标签、场景分类筛选，人生脉络一目了然
- ✍️ **AI回忆叙事生成**
基于零散的记忆片段、照片备注，AI自动润色生成完整的回忆散文、阶段总结、人生故事
- 💬 **跨时空对话**
基于你的记忆库，模拟与不同年龄段的自己对话，回溯过往、对话初心
- 🖼️ **照片记忆归档**
支持批量上传生活照、老照片，自动关联时间与标签，为每张照片生成专属故事文案
- 🏷️ **智能标签分类**
AI自动识别回忆内容，生成情感、场景、人物等多维度标签，无需手动整理
- 💻 **开箱即用体验**
Windows 环境提供一键启动脚本，无需复杂配置，快速搭建专属回忆录
- 🔒 **本地私有化存储**
所有记忆数据、照片全部本地保存，不上传第三方，隐私完全可控
- 🐳 **容器化部署**
完整 Docker 部署方案，支持家庭内网服务器部署，多设备访问

### 🚧 迭代规划

- 🎞️ 老照片 AI 修复与画质增强
- 🎙️ 语音录入回忆，自动转文字归档
- 📖 回忆录一键生成电子书 / 可打印 PDF
- 👨‍👩‍👧‍👦 多人协作模式，共建家族回忆录
- 📱 移动端 H5 适配，随时记录点滴回忆
- 🗺️ 回忆地图模式，按地点标记人生足迹
- 📅 纪念日提醒，定时推送当年今日回忆

## 🏗️ 系统架构

```
┌─────────────────────────────────────────────────────────┐
│                     前端展示层 (frontend)                │
│  时光轴 | 回忆录入 | AI创作 | 照片库 | 标签管理         │
└───────────────────────────┬─────────────────────────────┘
                            │ HTTP/RESTful
┌───────────────────────────▼─────────────────────────────┐
│                     业务服务层 (backend)                 │
│  回忆管理 | 照片管理 | 标签体系 | AI能力编排 | 定时任务 │
└───────────────────────────┬─────────────────────────────┘
                            │
┌───────────────────────────▼─────────────────────────────┐
│                     AI 能力层                           │
│  GLM 大模型推理 | 向量记忆检索 | LangGraph工作流编排     │
│  提示词工程 | 人设控制 | 内容质量校验                   │
└───────────────────────────┬─────────────────────────────┘
                            │
┌───────────────────────────▼─────────────────────────────┐
│                     数据存储层                           │
│  SQLite/MySQL(业务数据) | ChromaDB(向量数据)            │
│  本地文件(照片/导出文件)                                │
└─────────────────────────────────────────────────────────┘
```

## 🛠️ 技术栈

### 前端技术栈

| 分类 | 技术选型 | 说明 |
| --- | --- | --- |
| 核心框架 | Vue 3 + Vue Router + Pinia | 组合式 API 开发，全局状态管理 |
| UI 组件 | Element Plus | 现代化桌面端组件库 |
| 时间轴可视化 | 自定义组件 + ECharts | 时光轴、人生阶段统计渲染 |
| 网络请求 | Axios | 接口统一封装与拦截处理 |
| 构建工具 | Vite | 快速热更新与生产构建 |

### 后端技术栈

| 分类 | 技术选型 | 说明 |
| --- | --- | --- |
| 核心框架 | FastAPI + Python 3.10+ | 高性能异步 API 服务 |
| 数据库 | SQLite（默认零配置）/ MySQL（可选） | 回忆、标签、用户数据存储 |
| ORM | SQLAlchemy 2.x | 数据库对象关系映射 |
| 大模型接入 | 智谱 GLM 系列 + langchain-zhipuai | 标准化封装大模型调用接口 |
| Agent 编排 | LangGraph + LangChain 生态 | 多步骤AI工作流编排，实现对话、生成、标签提取等可控流程 |
| 向量检索 | ChromaDB | 回忆内容向量化存储，实现语义检索与记忆召回 |
| 文件处理 | Pillow + python-docx | 图片处理、回忆录导出 |
| 任务调度 | APScheduler | 纪念日提醒、后台异步任务 |

### 部署与工具

- **容器化**：Docker + Docker Compose
- **脚本工具**：接口测试、历史数据查看、数据导入导出
- **静态资源**：本地 static 目录托管照片与文件

## 🧠 AI核心技术实现

本项目基于LangChain生态构建了面向回忆录场景的专用AI工作流，通过轻量化Agent架构结合RAG检索增强，确保AI输出贴合个人真实记忆，同时保持流程可控、风格稳定。

### 1. 检索增强生成（RAG）记忆体系
- 所有回忆文本、照片描述自动向量化后存入本地ChromaDB向量库，AI生成内容前先基于语义召回相关记忆片段，从根源避免虚构与偏离
- 支持按时间范围、标签、人物、场景等维度过滤召回结果，可精准控制AI的记忆参考边界
- 增量更新机制：新增/修改回忆后自动同步更新向量库，保证记忆数据一致性

### 2. LangGraph工作流式Agent编排
采用有状态工作流替代单次大模型调用，将复杂AI任务拆解为多节点可控流程，提升输出质量与稳定性：
- **跨时空对话**：固定「年龄人设加载 → 对应时期记忆召回 → 角色扮演生成 → 合规校验」执行链路，确保对话语气、认知水平、记忆细节完全匹配对应年龄段设定
- **回忆叙事生成**：分步执行「核心片段提取 → 叙事框架搭建 → 细节润色扩充 → 风格统一优化」，输出更具画面感与情感温度的回忆文章
- **智能标签分类**：自动完成「内容语义理解 → 多维度标签生成 → 标签去重归一化」全流程，覆盖情感、场景、人物、事件四大标签体系

### 3. 精细化提示词与人设控制
- 针对回忆生成、对话、标签提取、照片描述等不同场景定制专属Prompt模板，保证输出风格与质量稳定
- 内置多套年龄段人设Prompt，可匹配童年、少年、青年、中年等不同人生阶段的语言习惯与认知特点
- 支持自定义人设与文风参数，可灵活调整AI的表达风格

### 4. 私有化与可控性设计
- 所有向量数据、提示词模板、工作流逻辑均本地存储，仅大模型推理环节调用API
- 支持配置生成温度、最大Token数、召回片段数量等核心参数，可根据需求在创意性与真实性之间平衡
- 生成内容支持二次编辑与人工确认，AI输出仅作为辅助创作参考

## 📁 项目结构

```
sui-an/
├── backend/                # 后端服务（FastAPI）
│   ├── app/
│   │   ├── api/            # 接口路由：回忆、照片、AI、用户等
│   │   ├── models/         # 数据库表模型
│   │   ├── schemas/        # 请求/响应数据结构
│   │   ├── services/       # 核心业务逻辑
│   │   └── core/           # 配置、鉴权、AI调用封装
│   ├── main.py             # 服务启动入口
│   └── requirements.txt    # Python 依赖清单
│
├── frontend/               # 前端工程（Vue3）
│   ├── src/
│   │   ├── views/          # 业务页面
│   │   ├── components/     # 时光轴、照片墙等公共组件
│   │   ├── api/            # 后端接口封装
│   │   ├── store/          # 全局状态管理
│   │   └── assets/         # 样式与静态资源
│   └── package.json
│
├── data/                   # 业务数据目录
│   ├── memories/           # 回忆导出、备份数据
│   └── vector_db/          # ChromaDB 向量数据库文件
│
├── database/               # 数据库脚本
│   ├── init.sql            # 初始化建表脚本
│   └── demo_data.sql       # 示例回忆数据
│
├── docker/                 # Docker 部署配置
│   ├── Dockerfile
│   └── docker-compose.yml
│
├── docs/                   # 项目文档
│   ├── deploy_guide.md     # 部署指南
│   └── api_doc.md          # 接口说明
│
├── scripts/                # 工具脚本集
│   ├── init_db.py          # 数据库初始化
│   ├── data_backup.py      # 回忆数据备份
│   └── import_memories.py  # 批量导入回忆
│
├── static/                 # 静态资源
│   └── uploads/            # 用户上传的照片、文件
│
├── test_api.py             # 接口自动化测试脚本
├── view_history.py         # 命令行查看回忆历史工具
├── 启动岁安.bat            # Windows 一键启动脚本
├── .gitignore
└── README.md
```

## 🚀 快速开始

### 环境要求

- Python 3.10 及以上
- Node.js 16+ 与 npm（前端开发/构建时需要）
- 智谱 AI API Key（启用 AI 生成功能需要）
- 支持 Windows 10+ / Linux / macOS 系统

### 方式一：Windows 一键启动（推荐新手）

1. 克隆项目到本地

```
git clone https://github.com/Kyan-Shida/sui-an.git
cd sui-an
```

2. 双击根目录下的 **启动岁安.bat**
3. 脚本将自动安装依赖、初始化数据库并启动前后端服务
4. 启动成功后浏览器自动打开 `http://localhost:5173` 即可使用

### 方式二：手动分步启动

#### 1. 启动后端服务

```
# 进入后端目录
cd backend

# 安装依赖
pip install -r requirements.txt

# 初始化数据库（首次运行执行）
python ../scripts/init_db.py

# 启动服务
python main.py
```

后端默认地址：`http://localhost:8000`
接口文档：`http://localhost:8000/docs`

#### 2. 启动前端服务

```
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 启动开发服务
npm run dev
```

前端访问地址：`http://localhost:5173`

### 方式三：Docker 部署

```
# 进入 docker 目录
cd docker

# 一键启动所有服务
docker-compose up -d
```

部署完成后访问：`http://localhost:80`

## 🧩 核心功能说明

### 1. 时光轴记忆库

以时间为主线呈现所有回忆内容，支持按年份跳转、标签筛选、关键词搜索；支持标记人生重要节点（生日、毕业、入职、旅行等），形成完整的人生时间脉络。

### 2. AI回忆创作

录入零散的记忆片段、关键词或照片备注，AI 自动扩写为完整的叙事散文、阶段总结、旅行日记等多种风格的文章；支持多次润色调整，生成的内容可保存至回忆库。

### 3. 跨时空对话

基于你已录入的全部记忆，AI 模拟对应年龄段的视角与语气，支持和「过去的自己」对话，回溯当年心境、解答当下困惑，打造沉浸式的时光对话体验。

### 4. 照片记忆归档

支持批量上传照片，自动关联时间与地点；AI 可为每张照片生成描述文案与情感标签，自动归类到对应时光节点，让照片不再沉睡在文件夹里。

### 5. 实用工具脚本

- `test_api.py`：一键测试所有接口可用性，排查部署问题
- `view_history.py`：命令行快速浏览回忆摘要，无需打开网页
- `scripts/` 目录：提供数据批量导入、备份导出、数据库重置等运维工具

## ⚙️ 配置说明

在 `backend` 目录下创建 `.env` 文件，可自定义配置：

```
# 服务基础配置
SERVER_HOST=0.0.0.0
SERVER_PORT=8000

# 数据库配置（默认 SQLite，可切换 MySQL）
DATABASE_URL=sqlite:///./data/suian.db
# DATABASE_URL=mysql+pymysql://root:password@localhost:3306/suian

# AI 大模型配置
ZHIPU_API_KEY=your_api_key_here
GLM_MODEL=glm-4-flash

# AI 高级配置（可选）
# 向量检索召回片段数
RECALL_TOP_K=5
# 大模型生成温度，值越高创意性越强
LLM_TEMPERATURE=0.7
# 单次最大生成长度
MAX_TOKENS=2048

# 文件存储配置
UPLOAD_PATH=./static/uploads
MAX_FILE_SIZE=10485760

# 安全配置
SECRET_KEY=your_custom_secret_key
TOKEN_EXPIRE_DAYS=30
```

## 🗺️ 版本路线图

### v1.1.0（开发中）

- AI 回忆生成与润色功能正式上线
- 跨时空对话功能落地
- 照片批量上传与标签自动生成
- 回忆导出为 Markdown 文档

### v1.2.0（规划中）

- 纪念日提醒与「当年今日」推送
- 回忆回收站与数据备份恢复
- 多套主题皮肤切换
- 移动端 H5 适配优化

### v2.0.0（远期规划）

- 老照片 AI 修复与上色
- 语音录入回忆，自动转写归档
- 家族多人协作回忆录
- 回忆录一键生成电子书 / PDF 打印版
- 回忆地图：按地点标记人生足迹

## 🤝 参与贡献

欢迎通过 Issue 反馈建议，或提交 Pull Request 参与项目共建：

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 📄 许可证与说明

本项目采用 **MIT 许可证** 开源，详见 [LICENSE](LICENSE) 文件。

> 
> 💡 温馨提示：AI 生成的回忆内容为基于你输入信息的创作延展，仅作纪念与情感陪伴用途，请以真实记忆为准。

## 📬 联系方式

- 项目地址：[Kyan-Shida/sui-an](https://github.com/Kyan-Shida/sui-an)
- 问题反馈：[Issues](https://github.com/Kyan-Shida/sui-an/issues)
- 开发者：Kyan-Shida

---

**💛 岁安 — 珍藏每一段时光，让回忆岁岁安然**

项目持续迭代中，欢迎 Star ⭐ 关注更新！

[⬆️ 返回顶部](#-%E5%B2%81%E5%AE%89-ai%E5%9B%9E%E5%BF%86%E5%BD%95-sui-an)
