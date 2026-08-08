@echo off
chcp 65001 >nul
title 岁安 - 多智能体记忆系统启动器
color 0A

echo ==========================================
echo    岁安 - 多智能体记忆系统启动器
echo ==========================================
echo.
echo 正在检查环境...
echo.

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到Python，请先安装Python 3.10+
    pause
    exit /b 1
)

echo [OK] Python已安装

REM 检查依赖
echo [检查] 检查项目依赖...
python -c "import fastapi" >nul 2>&1
if errorlevel 1 (
    echo [提示] 正在安装依赖...
    python -m pip install -r requirements.txt --index-url https://mirrors.aliyun.com/pypi/simple/ --trusted-host mirrors.aliyun.com
)

echo [OK] 依赖检查完成
echo.

REM 检查端口是否被占用
echo [检查] 检查端口 8000...
netstat -ano | findstr :8000 >nul
if not errorlevel 1 (
    echo [警告] 端口 8000 已被占用，尝试关闭占用进程...
    for /f "tokens=5" %%a in ('netstat -ano ^| findstr :8000') do (
        taskkill /PID %%a /F >nul 2>&1
        echo [OK] 已关闭占用进程 PID: %%a
    )
)

echo [OK] 端口 8000 可用
echo.

echo ==========================================
echo    正在启动 岁安 服务...
echo    访问地址: http://localhost:8000
echo ==========================================
echo.
echo 按 Ctrl+C 停止服务
echo.

REM 启动服务并记录日志
python api.py

if errorlevel 1 (
    echo.
    echo [错误] 服务启动失败
    pause
) else (
    echo.
    echo [信息] 服务已停止
    pause
)
