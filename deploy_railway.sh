#!/bin/bash
# Railway 一键部署脚本

echo "🚀 Railway 一键部署免费AI图片生成器"
echo "=================================="

# 检查 git
if ! command -v git &> /dev/null; then
    echo "❌ 请先安装 Git"
    exit 1
fi

echo "📦 准备部署文件..."

# 检查必要文件
required_files=("app.py" "free_image_generator.py" "agent.py" "requirements_deploy.txt" "railway.json" "Procfile")
for file in "${required_files[@]}"; do
    if [ ! -f "$file" ]; then
        echo "❌ 缺少文件: $file"
        exit 1
    fi
done

echo "✅ 所有文件齐全"

# 初始化 git（如果需要）
if [ ! -d ".git" ]; then
    echo "📁 初始化 Git 仓库..."
    git init
    git add .
    git commit -m "Initial commit for Railway deployment"
fi

echo "📤 准备推送到 GitHub..."
echo ""
echo "🔗 下一步操作："
echo "1. 创建 GitHub 仓库: https://github.com/new"
echo "2. 运行以下命令推送代码："
echo ""
echo "   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git"
echo "   git push -u origin main"
echo ""
echo "3. 访问 Railway: https://railway.app"
echo "4. 点击 'Start a New Project' → 'Deploy from GitHub repo'"
echo "5. 选择你刚创建的仓库"
echo "6. Railway 会自动检测并部署"
echo ""
echo "🎉 部署完成后，你将获得一个公开域名！"

echo ""
echo "⚡ 快速链接："
echo "• Railway: https://railway.app"  
echo "• GitHub: https://github.com/new"
echo ""
echo "📚 完整文档: DEPLOY_CLOUD.md"