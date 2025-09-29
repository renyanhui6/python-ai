# 🚀 Railway 部署详细指南

**3分钟部署你的免费AI图片生成器到Railway，获得公开域名！**

## 📋 第一步：准备GitHub仓库

### 1.1 创建GitHub仓库
1. 访问 [GitHub](https://github.com/new)
2. 仓库名称建议：`free-ai-image-generator`
3. 设置为Public（公开）
4. 不要添加README（我们已经有了）
5. 点击 "Create repository"

### 1.2 推送代码到GitHub
```bash
# 在你的项目目录运行以下命令：

# 初始化Git（如果还没有）
git init

# 添加所有文件
git add .

# 提交代码
git commit -m "Deploy free AI image generator to Railway"

# 连接到GitHub仓库（替换YOUR_USERNAME和YOUR_REPO）
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git

# 推送代码
git push -u origin main
```

**⚠️ 注意替换**：
- `YOUR_USERNAME` 替换为你的GitHub用户名
- `YOUR_REPO` 替换为你的仓库名

## 🚂 第二步：Railway部署

### 2.1 访问Railway
1. 打开浏览器访问：https://railway.app
2. 点击右上角 "Login" 
3. 选择 "Login with GitHub"（推荐）
4. 授权Railway访问你的GitHub

### 2.2 创建新项目
1. 登录后点击 "Start a New Project"
2. 选择 "Deploy from GitHub repo"
3. 在仓库列表中找到你刚创建的仓库
4. 点击你的仓库名进行选择

### 2.3 自动部署
Railway会自动：
- ✅ 检测到Python项目
- ✅ 读取`railway.json`配置
- ✅ 安装`requirements_deploy.txt`中的依赖
- ✅ 使用`Procfile`启动应用
- ✅ 分配公开域名

### 2.4 等待部署完成
- 部署过程大约需要2-5分钟
- 你会看到实时日志输出
- 看到"Build successful"表示成功

## 🌐 第三步：访问你的应用

### 3.1 获取域名
部署完成后，Railway会为你分配域名，格式类似：
```
https://free-ai-image-generator-production-abcd1234.up.railway.app
```

### 3.2 测试应用
1. 点击Railway提供的域名链接
2. 应该看到你的AI图片生成器界面
3. 测试功能：输入"一只可爱的小猫"
4. 点击"生成图片"，等待10-15秒
5. 🎉 成功生成图片！

## 🔧 第四步：自定义设置（可选）

### 4.1 自定义域名
如果你有自己的域名：
1. 在Railway项目中点击 "Settings"
2. 找到 "Domains" 部分
3. 点击 "Custom Domain"
4. 输入你的域名
5. 按照说明配置DNS记录

### 4.2 环境变量
如果需要添加环境变量：
1. 在Railway项目中点击 "Variables"
2. 添加需要的环境变量
3. 应用会自动重启

## 📊 第五步：监控和维护

### 5.1 查看日志
- 在Railway项目页面点击 "Deployments"
- 选择最新的部署查看日志
- 可以看到应用运行状态

### 5.2 重新部署
当你更新代码时：
1. 推送到GitHub：`git push`
2. Railway会自动检测并重新部署
3. 无需手动操作

## 🎯 完整命令总结

```bash
# 一键执行所有Git操作
git init
git add .
git commit -m "Deploy to Railway"
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

**然后去Railway网站操作：**
1. https://railway.app → Login with GitHub
2. Start New Project → Deploy from GitHub repo
3. 选择你的仓库 → 自动部署
4. 🎉 获得公开域名！

## ⚡ 预期效果

部署成功后，你将得到：
- 🌍 **全球可访问**的公开域名
- 🎨 **完整功能**的AI图片生成器
- 📱 **移动友好**的响应式界面
- 🧠 **智能优化**中文提示词
- 🔄 **自动重启**和错误恢复

## 🚨 常见问题

### Q: 部署失败怎么办？
A: 查看Railway的部署日志，通常是依赖问题：
```bash
# 本地测试依赖
pip install -r requirements_deploy.txt
python app.py
```

### Q: 域名访问不了？
A: 等待3-5分钟，DNS传播需要时间

### Q: 图片生成失败？
A: 正常现象，系统会自动降级到离线模式

### Q: 想更新代码？
A: 直接推送到GitHub，Railway自动更新：
```bash
git add .
git commit -m "Update"
git push
```

## 🎉 成功标志

当你看到以下内容时，说明部署成功：
- ✅ Railway显示"Deployed"状态
- ✅ 访问域名能看到界面
- ✅ 输入提示词能生成图片
- ✅ 手机访问正常显示

---

**🌟 现在就开始部署，3分钟后你的AI图片生成器就能被全世界访问了！** 🚀