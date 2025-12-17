@echo off
chcp 65001 >nul
REM ============================================
REM 会议监控一体化平台 - 一键启动脚本 (Windows)
REM 功能：启动后端FastAPI和前端Vue开发服务器
REM 幂等性：已运行的服务不重复启动
REM ============================================

setlocal enabledelayedexpansion

echo ============================================
echo   会议监控一体化平台 - 服务启动
echo ============================================
echo.

REM 配置变量
set CONDA_ENV_NAME=power-meeting
set PROJECT_ROOT=%~dp0..
set BACKEND_PORT=8080
set FRONTEND_PORT=5173

REM ============================================
REM 1. 检查conda环境
REM ============================================
echo [STEP 1/4] 检查Conda环境...

call conda env list | findstr /C:"%CONDA_ENV_NAME%" >nul 2>nul
if %errorlevel% neq 0 (
    echo [ERROR] 未找到conda环境 %CONDA_ENV_NAME%
    echo 请先运行 scripts\setup.bat 初始化环境
    pause
    exit /b 1
)

echo [INFO] 环境检查通过

REM ============================================
REM 2. 检查配置文件
REM ============================================
echo.
echo [STEP 2/4] 检查配置文件...

if not exist "%PROJECT_ROOT%\backend\.env" (
    echo [ERROR] 未找到 backend/.env 配置文件
    echo 请先运行 scripts\setup.bat 并填写配置
    pause
    exit /b 1
)

REM 检查是否填写了Supabase配置
findstr /C:"your_supabase_url" "%PROJECT_ROOT%\backend\.env" >nul 2>nul
if %errorlevel% equ 0 (
    echo [WARNING] backend/.env 中的Supabase配置尚未填写
    echo 请编辑 backend/.env 填写实际的Supabase配置
)

echo [INFO] 配置文件检查完成

REM ============================================
REM 3. 启动后端服务
REM ============================================
echo.
echo [STEP 3/4] 启动后端服务...

REM 检查后端是否已运行
netstat -ano | findstr ":%BACKEND_PORT%" | findstr "LISTENING" >nul 2>nul
if %errorlevel% equ 0 (
    echo [INFO] 后端服务已在端口 %BACKEND_PORT% 运行，跳过启动
) else (
    echo [INFO] 启动后端FastAPI服务...
    
    REM 在新窗口中启动后端
    start "Meeting Monitor Backend" cmd /k "cd /d %PROJECT_ROOT%\backend && conda activate %CONDA_ENV_NAME% && copy /Y .env.local .env >nul && python -m uvicorn app.main:app --host 0.0.0.0 --port %BACKEND_PORT% --reload"
    
    REM 等待服务启动
    echo [INFO] 等待后端服务启动...
    timeout /t 3 /nobreak >nul
    
    netstat -ano | findstr ":%BACKEND_PORT%" | findstr "LISTENING" >nul 2>nul
    if %errorlevel% equ 0 (
        echo [INFO] 后端服务启动成功: http://localhost:%BACKEND_PORT%
    ) else (
        echo [WARNING] 后端服务可能仍在启动中，请检查后端窗口
    )
)

REM ============================================
REM 4. 启动前端服务
REM ============================================
echo.
echo [STEP 4/4] 启动前端服务...

if not exist "%PROJECT_ROOT%\frontend\package.json" (
    echo [WARNING] 前端项目未初始化，跳过前端启动
    echo 请先初始化Vue项目后再启动前端
    goto :done
)

REM 检查前端是否已运行
netstat -ano | findstr ":%FRONTEND_PORT%" | findstr "LISTENING" >nul 2>nul
if %errorlevel% equ 0 (
    echo [INFO] 前端服务已在端口 %FRONTEND_PORT% 运行，跳过启动
) else (
    echo [INFO] 启动前端Vue开发服务器...
    
    REM 在新窗口中启动前端
    start "Meeting Monitor Frontend" cmd /k "cd /d %PROJECT_ROOT%\frontend && npm run dev"
    
    REM 等待服务启动
    echo [INFO] 等待前端服务启动...
    timeout /t 5 /nobreak >nul
    
    netstat -ano | findstr ":%FRONTEND_PORT%" | findstr "LISTENING" >nul 2>nul
    if %errorlevel% equ 0 (
        echo [INFO] 前端服务启动成功: http://localhost:%FRONTEND_PORT%
    ) else (
        echo [WARNING] 前端服务可能仍在启动中，请检查前端窗口
    )
)

:done
REM ============================================
REM 完成
REM ============================================
echo.
echo ============================================
echo   服务启动完成!
echo ============================================
echo.
echo 服务地址:
echo   后端API: http://localhost:%BACKEND_PORT%
echo   API文档: http://localhost:%BACKEND_PORT%/docs
echo   前端页面: http://localhost:%FRONTEND_PORT%
echo.
echo 停止服务请运行: scripts\stop.bat
echo.

pause
