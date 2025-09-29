# 🚀 一键部署 - 3分钟上线！

**选择最适合你的一键部署方案，3分钟内让全世界都能访问你的AI图片生成器！**

## 🥇 Railway - 最简单（推荐新手）

### 第一步：准备GitHub仓库
```bash
# 1. 访问 GitHub 创建新仓库
https://github.com/new

# 2. 推送代码
git init
git add .
git commit -m "Deploy free AI image generator"
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

### 第二步：Railway部署
1. 访问 [Railway](https://railway.app)
2. 点击 "Start a New Project"
3. 选择 "Deploy from GitHub repo"
4. 选择你的仓库
5. 🎉 自动部署完成！

**获得域名**: `https://your-app.railway.app`

---

## 🥈 Render - 最稳定（推荐长期使用）

### 快速部署
1. 推送代码到GitHub（同上）
2. 访问 [Render](https://render.com)
3. 连接GitHub，选择 "New Web Service"
4. 选择仓库，配置：
   - **Build Command**: `pip install -r requirements_deploy.txt`
   - **Start Command**: `gunicorn app:app`
5. 点击 "Create Web Service"

**获得域名**: `https://your-app.onrender.com`

---

## 🥉 Heroku - 最经典（推荐学习）

### 命令行部署
```bash
# 1. 安装Heroku CLI
# https://devcenter.heroku.com/articles/heroku-cli

# 2. 一键部署
heroku login
heroku create your-app-name
git push heroku main
heroku open
```

**获得域名**: `https://your-app.herokuapp.com`

---

## ⚡ 超级快速：Deploy按钮

点击下面的按钮直接部署：

### Railway
[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/template/free-ai-image-generator)

### Render  
[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/your-username/your-repo)

### Heroku
[![Deploy](https://www.herokucdn.com/deploy/button.svg)](https://heroku.com/deploy?template=https://github.com/your-username/your-repo)

---

## 📱 部署后测试

### 功能测试清单
访问你的域名后测试：

- [ ] ✅ 页面正常加载
- [ ] ✅ 输入中文提示词："一只可爱的小猫"
- [ ] ✅ 点击"生成图片"等待10-15秒
- [ ] ✅ 图片成功显示
- [ ] ✅ 手机访问正常
- [ ] ✅ 多次生成测试

### 服务状态检查
```bash
# 访问健康检查接口
https://your-domain.com/health

# 应该返回：
{"status": "healthy", "timestamp": "2024-01-01T00:00:00"}
```

---

## 🌐 自定义域名（可选）

### 免费域名
- **Freenom**: 免费 .tk, .ml, .ga 域名
- **默认域名**: 使用平台提供的域名

### 添加自定义域名

**Railway**:
```
Railway Console → Settings → Domain → Custom Domain
```

**Render**:
```  
Render Dashboard → Settings → Custom Domains
```

**Heroku**:
```bash
heroku domains:add www.yoursite.com
```

---

## 📊 监控和维护

### 查看日志
```bash
# Railway
railway logs

# Render
# 在控制台查看 Logs 标签

# Heroku  
heroku logs --tail
```

### 性能监控
所有平台都提供：
- ✅ CPU和内存使用情况
- ✅ 请求响应时间  
- ✅ 错误率统计
- ✅ 自动重启机制

---

## 🎯 快速对比选择

| 平台 | 部署难度 | 免费额度 | 域名 | 性能 |
|------|----------|----------|------|------|
| 🥇 **Railway** | ⭐ 最简单 | 500小时/月 | 免费子域名 | 🔥 优秀 |
| 🥈 **Render** | ⭐⭐ 简单 | 750小时/月 | 免费子域名 | 🔥 优秀 |  
| 🥉 **Heroku** | ⭐⭐⭐ 普通 | 550小时/月 | 免费子域名 | ✅ 良好 |

---

## 🚨 常见问题

### Q: 部署失败怎么办？
**A**: 检查日志，通常是依赖问题：
```bash
pip install -r requirements_deploy.txt  # 本地测试
```

### Q: 图片生成失败？
**A**: 云服务器网络限制，系统会自动降级到离线模式

### Q: 访问速度慢？
**A**: 正常，免费额度限制，可升级付费计划

### Q: 域名被屏蔽？
**A**: 使用自定义域名或更换部署平台

---

## 🎉 一键部署脚本

### 自动化脚本
```bash
# Railway部署  
bash deploy_railway.sh

# Render部署
bash deploy_render.sh
```

### 手动快速版
```bash
# 最快3步
git add . && git commit -m "Deploy" && git push
# 然后去对应平台连接仓库即可
```

---

**🌟 选择任一方案，3分钟内全世界都能访问你的免费AI图片生成器！**

**🔗 推荐顺序：Railway → Render → Heroku**

立即开始：选择平台 → 推送代码 → 连接仓库 → 🎉 完成！