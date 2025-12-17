@echo off
chcp 65001 >nul
REM ============================================
REM 会议监控一体化平台 - 完整停止脚本
REM ============================================

echo ============================================
echo   停止所有服务
echo ============================================
echo.

set PROJECT_ROOT=%~dp0..

REM ============================================
REM 1. 停止后端服务
REM ============================================
echo [STEP 1/3] 检查并停止后端服务...

netstat -ano | findstr ":8080" | findstr "LISTENING" >nul 2>nul
if %errorlevel% equ 0 (
    echo [INFO] 关闭后端服务窗口...
    taskkill /FI "WINDOWTITLE eq Meeting Monitor Backend*" /F >nul 2>&1
    REM 如果窗口标题匹配失败，尝试杀掉占用端口的进程
    for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":8080" ^| findstr "LISTENING"') do (
        taskkill /PID %%a /F >nul 2>&1
    )
    echo [INFO] 后端服务已停止
) else (
    echo [INFO] 后端服务未运行，跳过
)

REM ============================================
REM 2. 停止前端服务
REM ============================================
echo.
echo [STEP 2/3] 检查并停止前端服务...

netstat -ano | findstr ":5173" | findstr "LISTENING" >nul 2>nul
if %errorlevel% equ 0 (
    echo [INFO] 关闭前端服务窗口...
    taskkill /FI "WINDOWTITLE eq Meeting Monitor Frontend*" /F >nul 2>&1
    REM 如果窗口标题匹配失败，尝试杀掉占用端口的进程
    for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":5173" ^| findstr "LISTENING"') do (
        taskkill /PID %%a /F >nul 2>&1
    )
    echo [INFO] 前端服务已停止
) else (
    echo [INFO] 前端服务未运行，跳过
)

REM ============================================
REM 3. 停止 Supabase 容器
REM ============================================
echo.
echo [STEP 3/3] 检查并停止 Supabase 容器...

docker ps --filter "name=supabase-" --format "{{.Names}}" 2>nul | findstr "supabase-" >nul 2>&1
if %errorlevel% equ 0 (
    echo [INFO] 停止 Supabase 容器...
    cd /d "%PROJECT_ROOT%\supabase"
    docker compose down
    echo [INFO] Supabase 容器已停止
) else (
    echo [INFO] Supabase 容器未运行，跳过
)

echo.
echo ============================================
echo   所有服务已停止
echo ============================================
pause
