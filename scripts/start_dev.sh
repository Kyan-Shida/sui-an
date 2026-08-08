#!/bin/bash
# 启动开发服务器

echo "启动开发服务器..."
cd backend
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
