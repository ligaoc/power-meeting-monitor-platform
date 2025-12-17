@echo off
chcp 65001 >nul
REM ============================================
REM 会议监控一体化平台 - 停止脚本 (Windows)
REM 功能：停止后端FastAPI和前端Vue开发服务器
REM ============================================

setlocal enabledelayedexpansion

echo ============================================
echo   会议监控一体化平台 - 服务停止
echo ============================================
echo.

set BACKEND_PORT=8000
set FRONTEND_PORT=5173

REM ============================================
REM 1. 停止后端服务
REM ============================================
echo [STEP 1/2] 停止后端服务...

for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":%BACKEND_PORT%" ^| findstr "LISTENING"') do (
    echo [INFO] 终止后端进程 PID: %%a
    taskkill /F /PID %%a >nul 2>nul
)

netstat -ano | findstr ":%BACKEND_PORT%" | findstr "LISTENING" >nul 2>nul
if %errorlevel% neq 0 (
    echo [INFO] 后端服务已停止
) else (
    echo [WARNING] 后端服务可能未完全停止
)

REM ============================================
REM 2. 停止前端服务
REM ============================================
echo.
echo [STEP 2/2] 停止前端服务...

for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":%FRONTEND_PORT%" ^| findstr "LISTENING"') do (
    echo [INFO] 终止前端进程 PID: %%a
    taskkill /F /PID %%a >nul 2>nul
)

netstat -ano | findstr ":%FRONTEND_PORT%" | findstr "LISTENING" >nul 2>nul
if %errorlevel% neq 0 (
    echo [INFO] 前端服务已停止
) else (
    echo [WARNING] 前端服务可能未完全停止
)

REM ============================================
REM 3. 清理Node进程（可选）
REM ============================================
echo.
echo [INFO] 清理相关Node进程...
taskkill /F /IM "node.exe" /FI "WINDOWTITLE eq Meeting Monitor*" >nul 2>nul

REM ============================================
REM 完成
REM ============================================
echo.
echo ============================================
echo   所有服务已停止
echo ============================================
echo.

pause
