@echo off
chcp 65001 >nul
REM ============================================
REM 会议监控一体化平台 - 完整启动脚本
REM 包含: Supabase + 后端 + 前端
REM ============================================

setlocal enabledelayedexpansion

echo ============================================
echo   会议监控一体化平台 - 完整启动
echo ============================================
echo.

set PROJECT_ROOT=%~dp0..
set CONDA_ENV_NAME=power-meeting

REM ============================================
REM 1. 检查 Docker
REM ============================================
echo [STEP 1/4] 检查 Docker...

where docker >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] 未安装 Docker，请先安装 Docker Desktop
    pause
    exit /b 1
)

docker version >nul 2>&1
if %errorlevel% neq 0 (
    echo [WARNING] Docker 守护进程未运行，正在尝试启动 Docker Desktop...
    start "" "C:\Program Files\Docker\Docker\Docker Desktop.exe"
    echo [INFO] 等待 Docker 启动...
    timeout /t 30 /nobreak >nul
    
    docker version >nul 2>&1
    if %errorlevel% neq 0 (
        echo [ERROR] Docker 启动失败，请手动启动 Docker Desktop 后重试
        pause
        exit /b 1
    )
)
echo [INFO] Docker 运行正常

REM ============================================
REM 2. 启动 Supabase
REM ============================================
echo.
echo [STEP 2/4] 启动 Supabase 服务...

cd /d "%PROJECT_ROOT%\supabase"

REM 检查 Supabase 核心容器是否已运行
docker ps --filter "name=supabase-db" --format "{{.Names}}" 2>nul | findstr "supabase-db" >nul 2>&1
if %errorlevel% equ 0 (
    echo [INFO] Supabase 已在运行，跳过启动
) else (
    echo [INFO] 启动 Supabase 容器...
    docker compose up -d
    
    echo [INFO] 等待数据库就绪...
    :wait_db
    docker inspect --format="{{.State.Health.Status}}" supabase-db 2>nul | findstr "healthy" >nul 2>&1
    if %errorlevel% neq 0 (
        timeout /t 2 /nobreak >nul
        goto wait_db
    )
    echo [INFO] 数据库已就绪
    
    echo [INFO] 等待认证服务就绪...
    :wait_auth
    docker inspect --format="{{.State.Health.Status}}" supabase-auth 2>nul | findstr "healthy" >nul 2>&1
    if %errorlevel% neq 0 (
        timeout /t 2 /nobreak >nul
        goto wait_auth
    )
    echo [INFO] Supabase 核心服务已就绪
)

REM ============================================
REM 3. 启动后端
REM ============================================
echo.
echo [STEP 3/4] 启动后端服务...

cd /d "%PROJECT_ROOT%"

netstat -ano | findstr ":8080" | findstr "LISTENING" >nul 2>nul
if %errorlevel% equ 0 (
    echo [INFO] 后端服务已在端口 8080 运行，跳过启动
) else (
    echo [INFO] 启动后端 FastAPI 服务...
    
    start "Meeting Monitor Backend" cmd /k "cd /d %PROJECT_ROOT%\backend && conda activate %CONDA_ENV_NAME% && python -m uvicorn app.main:app --host 0.0.0.0 --port 8080 --reload"
    
    timeout /t 5 /nobreak >nul
)

REM ============================================
REM 4. 启动前端
REM ============================================
echo.
echo [STEP 4/4] 启动前端服务...

netstat -ano | findstr ":5173" | findstr "LISTENING" >nul 2>nul
if %errorlevel% equ 0 (
    echo [INFO] 前端服务已在端口 5173 运行，跳过启动
) else (
    echo [INFO] 启动前端 Vue 开发服务器...
    start "Meeting Monitor Frontend" cmd /k "cd /d %PROJECT_ROOT%\frontend && npm run dev"
    
    timeout /t 5 /nobreak >nul
)

REM ============================================
REM 完成
REM ============================================
echo.
echo ============================================
echo   所有服务启动完成!
echo ============================================
echo.
echo 服务地址:
echo   Supabase Studio: http://localhost:3000
echo   Supabase API:    http://localhost:8000
echo   后端 API:        http://localhost:8080
echo   后端文档:        http://localhost:8080/docs
echo   前端页面:        http://localhost:5173
echo.
echo 测试账号: admin@example.com / admin123
echo.
echo 停止所有服务: scripts\stop-all.bat
echo.

pause
