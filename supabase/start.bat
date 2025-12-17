@echo off
chcp 65001 >nul
REM ============================================
REM 本地 Supabase 启动脚本
REM ============================================

echo ============================================
echo   启动本地 Supabase 服务
echo ============================================
echo.

REM 检查 Docker 是否运行
docker info >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Docker 未运行，请先启动 Docker Desktop
    pause
    exit /b 1
)

REM 检查 Supabase 核心容器是否已运行
docker ps --filter "name=supabase-db" --format "{{.Names}}" 2>nul | findstr "supabase-db" >nul 2>&1
if %errorlevel% equ 0 (
    echo [INFO] Supabase 容器已在运行，跳过启动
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
    
    REM 初始化数据库表
    echo [INFO] 初始化数据库表...
    docker cp ..\backend\database\schema.sql supabase-db:/tmp/schema.sql
    docker exec supabase-db psql -U postgres -f /tmp/schema.sql >nul 2>&1
    echo [INFO] 数据库表初始化完成
    
    echo [INFO] 等待认证服务就绪...
    :wait_auth
    docker inspect --format="{{.State.Health.Status}}" supabase-auth 2>nul | findstr "healthy" >nul 2>&1
    if %errorlevel% neq 0 (
        timeout /t 2 /nobreak >nul
        goto wait_auth
    )
    echo [INFO] Supabase 核心服务已就绪 (Studio 管理界面在后台启动中)
)

echo.
echo ============================================
echo   Supabase 服务已启动!
echo ============================================
echo.
echo 服务地址:
echo   API 地址:     http://localhost:8000
echo   Studio 管理:  http://localhost:3000
echo   数据库:       localhost:5432
echo.
echo 连接信息:
echo   SUPABASE_URL: http://localhost:8000
echo   SUPABASE_KEY: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0
echo.
echo 停止服务: docker compose down
echo.

pause
