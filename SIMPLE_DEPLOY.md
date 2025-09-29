# 🚀 超简单部署 - 3种方式任你选！

## 🎯 选择你的部署方式

### 🆔 方式1: 一键安装（最简单）
```bash
# Windows: 双击运行
setup.bat
```
安装完成后：
- 双击 `run_free.bat` → 进入交互模式
- 双击 `generate.bat` → 快速单图生成

### 🌐 方式2: Web版本（最美观）
```bash
# Windows: 双击运行
start_web.bat

# 或手动启动
python web_app.py
```
浏览器自动打开 → 美观网页界面 → 支持手机访问

### 💻 方式3: 命令行（最灵活）
```bash
# 直接运行
python free_main.py
```

## ⚡ 5秒钟测试

无论选择哪种方式，都可以立即测试：

### Web版测试
1. 启动后浏览器自动打开
2. 输入："一只可爱的小猫"
3. 点击"生成图片" 
4. 等待10秒 → 图片出现！

### 命令行测试  
```bash
python free_main.py -p "一只可爱的小猫"
```

## 🎨 立即体验

### 推荐提示词
- `"一只可爱的小猫"`（中文智能优化）
- `"beautiful sunset landscape"`（英文效果更好）
- `"futuristic robot character"`（科幻风格）
- `"abstract colorful art"`（抽象艺术）

### 3大免费服务
- 🤖 **Pollinations.ai** - 真正的AI，效果最好
- 🤖 **RoboHash** - 独特机器人头像  
- 📝 **占位符** - 离线文字图片

## 📱 各方式对比

| 特点 | 一键安装 | Web版本 | 命令行 |
|------|----------|---------|--------|
| 🆚 **难度** | ⭐ 最简单 | ⭐⭐ 简单 | ⭐⭐⭐ 普通 |
| 🎨 **界面** | 黑白命令行 | 🌈 彩色网页 | 黑白命令行 |
| 📱 **移动端** | ❌ 不支持 | ✅ 完美支持 | ❌ 不支持 |
| 👥 **多人使用** | ❌ 单人 | ✅ 多人共享 | ❌ 单人 |
| ⚡ **启动速度** | 快 | 中等 | 最快 |
| 🔧 **功能** | 完整 | 完整 | 完整 |

## 🛠️ 故障速查

### 问题1: pip install失败
```bash
# 使用国内源
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple PyYAML colorama requests pillow flask
```

### 问题2: 图片生成失败  
```bash
# 检查服务状态
python free_main.py --services

# 如果都不可用，会自动使用离线模式
```

### 问题3: Web版无法打开
- 检查是否显示启动成功
- 手动访问: http://127.0.0.1:5000
- 关闭防火墙/杀毒软件拦截

## 🎉 5分钟完整体验流程

### 新手推荐路线
1. **双击 `setup.bat`** (安装)
2. **双击 `start_web.bat`** (启动Web版)  
3. **浏览器输入提示词** (体验生成)
4. **手机访问同一地址** (移动端测试)

### 高级用户路线  
1. **python free_main.py** (命令行体验)
2. **python free_main.py -b batch_prompts_example.txt** (批量生成)
3. **python free_main.py --stats** (查看统计)

## 📞 需要帮助？

- 📖 详细文档: `FREE_README.md`
- 🚀 快速指南: `QUICK_START_FREE.md`  
- 🔧 完整部署: `deploy_guide.md`

---

**🎯 选择任一方式，30秒内开始AI创作！** ✨