# 🚀 免费图片生成器 - 部署指南

提供多种简单的部署方案，选择最适合你的方式！

## 📦 方案1: 一键安装包（推荐新手）

### Windows用户
```bash
# 双击运行
setup.bat
```

安装后会自动创建：
- `run_free.bat` - 启动交互模式
- `generate.bat` - 快速生成单张图片

### 手动安装
```bash
# 安装依赖
pip install PyYAML colorama requests pillow

# 直接运行
python free_main.py
```

## 🌐 方案2: Web版本（推荐多人使用）

### 启动Web版
```bash
# 方式1: 双击启动
start_web.bat

# 方式2: 手动启动
pip install flask
python web_app.py
```

### Web版特点
- 🖥️ **浏览器界面**: 美观易用的网页界面
- 📱 **移动友好**: 支持手机和平板访问
- 🔗 **多人共享**: 局域网内其他人也能使用
- 🎨 **实时预览**: 图片直接在网页中显示
- 📊 **智能提示**: 内置示例和服务说明

### 访问方式
- 本机访问: http://127.0.0.1:5000
- 局域网访问: http://你的IP:5000

## 💻 方案3: 命令行版本（推荐开发者）

### 基础使用
```bash
# 交互模式
python free_main.py

# 单次生成
python free_main.py -p "你的提示词"

# 批量生成
python free_main.py -b prompts.txt

# 查看服务状态
python free_main.py --services

# 查看统计信息
python free_main.py --stats
```

### 高级用法
```bash
# 跳过分析直接生成
python free_main.py -p "prompt" --no-analysis

# 指定输出目录（修改config.yaml）
# 自定义配置文件路径
python free_main.py --config custom_config.yaml
```

## 🎯 方案4: 打包为可执行文件

### 安装PyInstaller
```bash
pip install pyinstaller
```

### 打包命令行版本
```bash
# 打包为单文件
pyinstaller --onefile --console free_main.py

# 生成的可执行文件在 dist/ 目录
```

### 打包Web版本
```bash
# 打包Web版本
pyinstaller --onefile --console web_app.py

# 使用方法：双击 web_app.exe
```

## 🐳 方案5: Docker部署（推荐服务器）

### 创建Dockerfile
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements_web.txt .
RUN pip install -r requirements_web.txt

COPY . .

EXPOSE 5000

CMD ["python", "web_app.py"]
```

### Docker部署命令
```bash
# 构建镜像
docker build -t free-image-generator .

# 运行容器
docker run -p 5000:5000 free-image-generator

# 访问地址: http://localhost:5000
```

## 📋 部署选择指南

| 使用场景 | 推荐方案 | 特点 |
|----------|----------|------|
| 🆕 **新手用户** | 一键安装包 | 最简单，双击即用 |
| 👨‍👩‍👧‍👦 **家庭共享** | Web版本 | 浏览器访问，家人共用 |
| 💼 **办公室使用** | Web版本 | 局域网共享，多人访问 |
| 👨‍💻 **开发者** | 命令行版本 | 灵活强大，可定制 |
| 🖥️ **单机使用** | 可执行文件 | 无需Python环境 |
| 🌐 **服务器部署** | Docker版本 | 容器化，易维护 |

## 🛠️ 快速对比

### 安装复杂度
- 🟢 **一键安装**: 双击即可
- 🟡 **Web版本**: 需安装Flask
- 🟢 **命令行**: 基础Python包
- 🟡 **可执行文件**: 需安装打包工具
- 🔴 **Docker**: 需Docker环境

### 使用体验
- 🟡 **一键安装**: 命令行界面
- 🟢 **Web版本**: 美观的网页界面
- 🟡 **命令行**: 纯文本交互
- 🟢 **可执行文件**: 双击启动
- 🟢 **Docker**: 标准化部署

### 功能完整度
- 🟢 **所有方案**: 功能完全相同
- 🟢 **智能分析**: 全部支持
- 🟢 **多服务**: 全部支持
- 🟢 **免费使用**: 全部免费

## 📱 移动设备支持

### Web版本移动优化
- ✅ 响应式设计，适配手机屏幕
- ✅ 触摸优化的按钮和输入框
- ✅ 移动端浏览器完美支持
- ✅ 图片自动适应屏幕大小

### 移动端访问
1. 在电脑上启动Web版本
2. 查看电脑IP地址（如：192.168.1.100）
3. 手机连接同一WiFi
4. 浏览器访问：http://192.168.1.100:5000

## 🔧 故障排除

### 常见问题

**Q: pip install 失败**
```bash
# 使用国内源
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple PyYAML colorama requests pillow
```

**Q: Web版本无法访问**
```bash
# 检查防火墙设置
# Windows: 允许Python通过防火墙
# 或更改端口号，修改web_app.py中的port参数
```

**Q: 图片生成失败**
```bash
# 检查网络连接
python free_main.py --services

# 如果所有在线服务都不可用，会自动使用离线占位符模式
```

**Q: 占用内存过高**
```bash
# 重启应用即可释放内存
# Web版本：刷新浏览器页面
```

## 🎉 部署完成检查

### 功能测试清单
- [ ] ✅ 基础图片生成功能
- [ ] ✅ 中文提示词智能优化
- [ ] ✅ 多服务自动切换
- [ ] ✅ 图片保存和显示
- [ ] ✅ 统计信息正常
- [ ] ✅ 错误处理正常

### 性能测试
```bash
# 测试生成速度
python free_main.py -p "test image generation speed"

# 测试批量生成
python free_main.py -b batch_prompts_example.txt
```

## 📞 技术支持

如遇到问题：
1. 📖 查看详细文档：`FREE_README.md`
2. 🔍 检查错误日志输出
3. 🌐 确认网络连接状态
4. 🔄 重启应用程序

---

🎉 **选择适合你的部署方案，开始免费AI创作之旅！** ✨