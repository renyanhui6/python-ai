# 🌐 云端部署指南 - 公开域名访问

**让你的免费AI图片生成器运行在云端，全世界都能访问！**

## 🚀 快速部署（推荐平台）

### 🥇 Railway（最简单，推荐）

Railway提供免费额度，部署最简单：

1. **准备代码**
   ```bash
   # 确保有这些文件：
   # app.py (生产版本)
   # requirements_deploy.txt 
   # railway.json
   # Procfile
   ```

2. **一键部署**
   - 访问 [railway.app](https://railway.app)
   - 连接GitHub仓库
   - 选择项目自动部署
   - 获得类似：`https://your-app-name.railway.app` 的域名

3. **自定义域名**（可选）
   - Railway控制台 → Settings → Domain
   - 添加你的域名

### 🥈 Render（免费额度好）

1. **部署步骤**
   - 访问 [render.com](https://render.com)
   - 连接GitHub仓库
   - 选择"Web Service"
   - 自动检测Python项目

2. **配置**
   - Build Command: `pip install -r requirements_deploy.txt`
   - Start Command: `gunicorn app:app`
   - 获得域名：`https://your-app.onrender.com`

### 🥉 Heroku（经典选择）

1. **部署命令**
   ```bash
   # 安装Heroku CLI
   npm install -g heroku
   
   # 登录并创建应用
   heroku login
   heroku create your-app-name
   
   # 部署
   git add .
   git commit -m "Deploy to Heroku"
   git push heroku main
   ```

2. **获取域名**
   - `https://your-app-name.herokuapp.com`

### 🏅 Vercel（快速CDN）

适合静态部署，但对Python支持有限：

```bash
# 安装Vercel CLI
npm install -g vercel

# 部署
vercel --prod
```

## 📋 部署前准备

### 1. 检查文件清单
```
✅ app.py                    # 生产版本主程序
✅ free_image_generator.py   # 核心功能（已修复）
✅ agent.py                  # 智能分析模块
✅ requirements_deploy.txt   # 生产依赖
✅ Procfile                  # Heroku配置
✅ railway.json              # Railway配置
✅ render.yaml               # Render配置
✅ runtime.txt               # Python版本
```

### 2. 测试本地生产环境
```bash
# 安装生产依赖
pip install -r requirements_deploy.txt

# 测试生产版本
python app.py

# 访问 http://localhost:5000 确认正常
```

## 🔧 详细部署步骤

### Railway部署（推荐新手）

1. **上传代码到GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/username/repo-name.git
   git push -u origin main
   ```

2. **Railway部署**
   - 访问 [railway.app](https://railway.app)
   - 点击"Start a New Project"
   - 选择"Deploy from GitHub repo"
   - 选择你的仓库
   - Railway自动检测并部署

3. **获取域名**
   - 部署完成后，Railway会分配域名
   - 类似：`https://free-image-generator-production-abcd.up.railway.app`

### Render部署（推荐稳定）

1. **Render部署**
   - 访问 [render.com](https://render.com)
   - 连接GitHub账号
   - 点击"New Web Service"
   - 选择你的仓库

2. **配置设置**
   ```
   Name: free-image-generator
   Environment: Python 3
   Build Command: pip install -r requirements_deploy.txt
   Start Command: gunicorn app:app
   ```

3. **部署完成**
   - 自动获得域名：`https://free-image-generator.onrender.com`

### Heroku部署（经典平台）

1. **安装Heroku CLI**
   - 下载：[devcenter.heroku.com/articles/heroku-cli](https://devcenter.heroku.com/articles/heroku-cli)

2. **部署命令**
   ```bash
   # 登录
   heroku login
   
   # 创建应用
   heroku create free-image-ai-generator
   
   # 设置Python版本
   heroku config:set PYTHON_VERSION=3.11.0
   
   # 部署
   git push heroku main
   
   # 打开应用
   heroku open
   ```

## 🌐 自定义域名

### 免费域名服务
- **Freenom** (.tk, .ml, .ga, .cf)
- **Netlify** (yourname.netlify.app)
- **Vercel** (yourname.vercel.app)

### 添加自定义域名

**Railway:**
```bash
# Railway控制台
Settings → Domain → Custom Domain → 添加域名
```

**Render:**
```bash  
# Render控制台
Settings → Custom Domains → Add Custom Domain
```

**Heroku:**
```bash
# 命令行添加
heroku domains:add www.yoursite.com

# 配置DNS
CNAME www your-app-name.herokuapp.com
```

## 📊 性能优化

### 生产环境配置
```python
# app.py 已包含的优化：
- gunicorn WSGI服务器
- 多线程处理
- 健康检查接口
- 错误日志记录
- 状态监控接口
```

### 监控和日志
```bash
# Heroku查看日志
heroku logs --tail

# Railway查看日志
railway logs

# Render自动提供日志界面
```

## 🔐 安全设置

### 环境变量（如果需要）
```bash
# Heroku
heroku config:set SECRET_KEY=your-secret-key

# Railway
railway variables set SECRET_KEY=your-secret-key

# Render在控制台Environment Variables设置
```

## 📱 移动优化

生产版本已包含：
- ✅ 响应式设计
- ✅ 移动端优化
- ✅ 触摸友好界面  
- ✅ PWA支持准备

## 🎯 部署检查清单

### 部署前
- [ ] ✅ 本地测试通过
- [ ] ✅ 所有依赖文件齐全
- [ ] ✅ 代码推送到GitHub
- [ ] ✅ 选择部署平台

### 部署后
- [ ] ✅ 应用正常启动
- [ ] ✅ 健康检查通过 (/health)
- [ ] ✅ 图片生成功能正常
- [ ] ✅ 移动端访问正常
- [ ] ✅ 错误处理正常

## 🚨 故障排除

### 常见问题

**1. 部署失败 - 依赖错误**
```bash
# 解决方案：检查requirements_deploy.txt
pip install -r requirements_deploy.txt  # 本地测试
```

**2. 应用无法启动**
```bash
# 解决方案：检查日志
heroku logs --tail
railway logs
```

**3. 图片生成失败**
```bash
# 检查网络连接（云服务器网络限制）
# 自动降级到离线模式
```

**4. 域名访问超时**
```bash
# 检查健康检查接口
curl https://your-domain.com/health
```

## 🎉 推荐部署方案

### 个人项目
**Railway** - 最简单，一键部署

### 商业项目  
**Render** - 稳定，免费额度高

### 学习项目
**Heroku** - 经典，学习价值高

### 静态展示
**Vercel** - 速度快，CDN分发

---

## 🏆 一键部署命令

### Railway（最推荐）
```bash
# 1. 推送到GitHub
git add . && git commit -m "Deploy" && git push

# 2. 访问 railway.app 连接仓库即可
```

### Render
```bash  
# 1. 推送到GitHub  
git add . && git commit -m "Deploy" && git push

# 2. 访问 render.com 连接仓库即可
```

### Heroku
```bash
# 一键部署脚本
heroku create free-ai-image-gen-$(date +%s)
git push heroku main
heroku open
```

**🎯 选择任一方案，10分钟内你的应用就能全世界访问！** 🌍✨