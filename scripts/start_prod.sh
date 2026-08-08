#!/bin/bash
# 启动生产服务器

echo "启动生产服务器..."
cd backend
uvicorn src.main:app --host 0.0.0.0 --port 8000 --workers 4
