@echo off
chcp 65001 >nul
echo.
echo ========================================
echo   🆓 免费智能图片生成器 - 一键安装
echo ========================================
echo.

echo 📦 正在检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 未找到Python，请先安装Python 3.8+
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ Python环境正常

echo.
echo 📦 正在安装必需的依赖包...
pip install PyYAML colorama requests pillow

echo.
echo 🎨 正在创建快捷启动脚本...

echo @echo off > run_free.bat
echo chcp 65001 ^>nul >> run_free.bat
echo echo. >> run_free.bat
echo echo 🚀 启动免费智能图片生成器... >> run_free.bat
echo echo. >> run_free.bat
echo python free_main.py >> run_free.bat
echo pause >> run_free.bat

echo @echo off > generate.bat
echo chcp 65001 ^>nul >> generate.bat
echo echo. >> generate.bat
echo echo 🎨 快速生成图片... >> generate.bat
echo set /p prompt=请输入提示词: >> generate.bat
echo python free_main.py -p "%%prompt%%" >> generate.bat
echo pause >> generate.bat

echo.
echo ✅ 安装完成！
echo.
echo 🎯 使用方法:
echo   • 双击 run_free.bat    - 启动交互模式
echo   • 双击 generate.bat    - 快速生成单张图片
echo   • 或手动运行: python free_main.py
echo.
echo 🎉 开始你的免费AI创作之旅吧！
echo.
pause