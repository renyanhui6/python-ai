#!/bin/bash
# Render 一键部署脚本

echo "🎨 Render 一键部署免费AI图片生成器"
echo "================================="

# 检查文件
echo "📦 检查部署文件..."

required_files=("app.py" "requirements_deploy.txt" "render.yaml")
for file in "${required_files[@]}"; do
    if [ ! -f "$file" ]; then
        echo "❌ 缺少文件: $file"
        exit 1
    fi
done

echo "✅ 所有文件齐全"

# Git 检查
if [ ! -d ".git" ]; then
    echo "📁 初始化 Git 仓库..."
    git init
    git add .
    git commit -m "Initial commit for Render deployment"
fi

echo ""
echo "🔗 Render 部署步骤："
echo ""
echo "1. 推送代码到 GitHub:"
echo "   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git"
echo "   git push -u origin main"
echo ""
echo "2. 访问 Render: https://render.com"
echo "3. 连接 GitHub 账号"
echo "4. 点击 'New Web Service'"
echo "5. 选择你的仓库"
echo ""
echo "6. 配置设置:"
echo "   Name: free-image-generator"
echo "   Environment: Python 3"
echo "   Build Command: pip install -r requirements_deploy.txt"
echo "   Start Command: gunicorn app:app"
echo ""
echo "7. 点击 'Create Web Service'"
echo ""
echo "🎉 部署完成后，你将获得域名: https://your-app.onrender.com"

echo ""
echo "⚡ 快速链接："
echo "• Render: https://render.com"
echo "• GitHub: https://github.com/new"