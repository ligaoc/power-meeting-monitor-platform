@echo off
REM ============================================
REM 本地 Supabase 停止脚本
REM ============================================

echo [INFO] 停止 Supabase 容器...
docker compose down

echo [INFO] Supabase 服务已停止
pause
