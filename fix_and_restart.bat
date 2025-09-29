@echo off
chcp 65001 >nul
echo.
echo ========================================
echo      🔧 修复并重启Web服务
echo ========================================
echo.

echo 📋 停止正在运行的服务...
taskkill /f /im python.exe 2>nul || echo 服务已停止

echo.
echo 🔧 等待服务完全停止...
timeout /t 2 /nobreak >nul

echo.
echo 🚀 重新启动Web服务...
echo 📱 浏览器将自动打开: http://127.0.0.1:5000
echo ❌ 按 Ctrl+C 停止服务器
echo.

start "" http://127.0.0.1:5000
python web_app.py

pause