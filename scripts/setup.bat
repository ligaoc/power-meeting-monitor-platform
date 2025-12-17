@echo off
chcp 65001 >nul
REM ============================================
REM 会议监控一体化平台 - 环境初始化脚本 (Windows)
REM 功能：创建conda环境、安装依赖、下载YOLO模型
REM ============================================

setlocal enabledelayedexpansion

echo ============================================
echo   会议监控一体化平台 - 环境初始化
echo ============================================
echo.

REM 配置变量
set CONDA_ENV_NAME=power-meeting
set PYTHON_VERSION=3.11
set YOLO_MODEL=yolov8n.pt
set PROJECT_ROOT=%~dp0..

REM 检查conda是否安装
where conda >nul 2>nul
if %errorlevel% neq 0 (
    echo [ERROR] 未检测到conda，请先安装Anaconda或Miniconda
    echo 下载地址: https://docs.conda.io/en/latest/miniconda.html
    pause
    exit /b 1
)

echo [INFO] 检测到conda: 
call conda --version

REM ============================================
REM 1. 创建/更新 Conda 环境
REM ============================================
echo.
echo [STEP 1/5] 检查Conda环境...

call conda env list | findstr /C:"%CONDA_ENV_NAME%" >nul 2>nul
if %errorlevel% equ 0 (
    echo [INFO] 环境 %CONDA_ENV_NAME% 已存在，跳过创建
) else (
    echo [INFO] 创建新环境 %CONDA_ENV_NAME%...
    call conda create -n %CONDA_ENV_NAME% python=%PYTHON_VERSION% -y
    if %errorlevel% neq 0 (
        echo [ERROR] 创建conda环境失败
        pause
        exit /b 1
    )
    echo [INFO] 环境创建成功
)

REM 激活环境
echo [INFO] 激活环境 %CONDA_ENV_NAME%...
call conda activate %CONDA_ENV_NAME%

REM ============================================
REM 2. 创建项目目录结构
REM ============================================
echo.
echo [STEP 2/5] 创建项目目录结构...

if not exist "%PROJECT_ROOT%\backend\yolo\models" mkdir "%PROJECT_ROOT%\backend\yolo\models"
if not exist "%PROJECT_ROOT%\logs" mkdir "%PROJECT_ROOT%\logs"

echo [INFO] 目录结构创建完成

REM ============================================
REM 3. 安装后端依赖
REM ============================================
echo.
echo [STEP 3/5] 安装后端Python依赖...

echo [INFO] 安装Python依赖...
pip install -r "%PROJECT_ROOT%\backend\requirements.txt" --quiet
if %errorlevel% neq 0 (
    echo [ERROR] Python依赖安装失败
    pause
    exit /b 1
)
echo [INFO] Python依赖安装完成


REM ============================================
REM 4. 下载YOLO模型
REM ============================================
echo.
echo [STEP 4/5] 检查/下载YOLO模型...

set YOLO_MODEL_PATH=%PROJECT_ROOT%\backend\yolo\models\%YOLO_MODEL%

if exist "%YOLO_MODEL_PATH%" (
    echo [INFO] YOLO模型已存在: %YOLO_MODEL%
) else (
    echo [INFO] 下载YOLO模型: %YOLO_MODEL%...
    python -c "from ultralytics import YOLO; model = YOLO('%YOLO_MODEL%'); import shutil; shutil.move('%YOLO_MODEL%', r'%YOLO_MODEL_PATH%')"
    if %errorlevel% neq 0 (
        echo [WARNING] YOLO模型下载失败，将在首次运行时自动下载
    ) else (
        echo [INFO] YOLO模型下载完成
    )
)

REM ============================================
REM 5. 初始化前端项目
REM ============================================
echo.
echo [STEP 5/5] 检查/初始化前端项目...

where node >nul 2>nul
if %errorlevel% neq 0 (
    echo [WARNING] 未检测到Node.js，请手动安装Node.js 18+
    echo 下载地址: https://nodejs.org/
) else (
    echo [INFO] 检测到Node.js:
    node --version
    
    if exist "%PROJECT_ROOT%\frontend\package.json" (
        echo [INFO] 安装前端依赖...
        cd /d "%PROJECT_ROOT%\frontend"
        call npm install --silent
        if %errorlevel% neq 0 (
            echo [WARNING] 前端依赖安装失败
        ) else (
            echo [INFO] 前端依赖安装完成
        )
    )
)

REM ============================================
REM 完成
REM ============================================
echo.
echo ============================================
echo   环境初始化完成!
echo ============================================
echo.
echo 下一步操作:
echo   1. 启动 Supabase: cd supabase ^&^& start.bat
echo   2. 启动后端: scripts\start.bat
echo   3. 启动前端: cd frontend ^&^& npm run dev
echo.
echo 激活环境命令: conda activate %CONDA_ENV_NAME%
echo.

pause
