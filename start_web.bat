@echo off
chcp 65001 >nul
echo.
echo ========================================
echo      🌐 免费图片生成器 - Web版启动
echo ========================================
echo.

echo 📦 检查Web依赖...
pip show flask >nul 2>&1
if errorlevel 1 (
    echo 📦 安装Web依赖...
    pip install flask
)

echo.
echo 🚀 启动Web服务器...
echo 📱 浏览器将自动打开网页界面
echo ❌ 按 Ctrl+C 停止服务器
echo.
python web_app.py
pause