#!/bin/bash
# 运行测试

echo "运行单元测试..."
cd backend
pytest tests/ -v
