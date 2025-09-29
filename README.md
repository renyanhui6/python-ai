# 智能图片生成器 🎨

一个功能强大的智能体，能够根据中英文文案自动生成高质量图片，并具有自动调试功能。

## ✨ 主要特性

- **🧠 智能提示词处理**: 自动优化和翻译中文提示词
- **🎭 多后端支持**: 支持 OpenAI DALL-E 和 Stable Diffusion
- **🔧 自动调试**: 智能诊断和修复系统问题
- **📊 性能监控**: 详细的生成统计和历史记录
- **⚡ 批量生成**: 支持批量处理多个提示词
- **🎯 智能推荐**: 根据内容类型推荐最适合的生成后端

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置设置

编辑 `config.yaml` 文件：

```yaml
# OpenAI配置
openai:
  api_key: "your_openai_api_key_here"  # 替换为你的OpenAI API密钥

# 其他配置...
```

### 3. 运行程序

```bash
# 交互模式
python main.py

# 直接生成
python main.py -p "一只可爱的小猫坐在彩虹上"

# 批量生成
python main.py -b prompts.txt

# 系统诊断
python main.py --diagnose
```

## 📖 使用方法

### 交互模式

运行 `python main.py` 进入交互模式，支持以下命令：

- **输入提示词**: 直接输入文字生成图片
- **help**: 显示帮助信息
- **stats**: 查看生成统计
- **history**: 查看生成历史
- **diagnose**: 运行系统诊断
- **quit**: 退出程序

### 命令行模式

```bash
# 单次生成
python main.py -p "prompt here"

# 批量生成 (从文件读取提示词)
python main.py -b batch_prompts.txt

# 显示统计
python main.py --stats

# 显示历史
python main.py --history

# 系统诊断
python main.py --diagnose
```

## 🎯 提示词优化建议

系统会自动分析和优化你的提示词，但以下技巧可以获得更好效果：

### 基本原则
- 使用具体描述而非抽象概念
- 指定艺术风格 (`digital art`, `oil painting`)
- 添加质量关键词 (`high quality`, `detailed`)
- 描述光照条件 (`soft lighting`, `dramatic lighting`)

### 示例

**原始**: "猫"
**优化**: "cute kitten sitting on a rainbow, digital art, high quality, detailed"

**原始**: "风景"
**优化**: "beautiful mountain landscape at sunset, landscape photography, dramatic lighting, high quality"

## ⚙️ 配置说明

### config.yaml 配置文件

```yaml
# OpenAI配置
openai:
  api_key: "your_api_key"     # OpenAI API密钥
  model: "dall-e-3"           # 模型版本
  quality: "standard"         # 图片质量 (standard/hd)
  size: "1024x1024"          # 图片尺寸

# Stable Diffusion配置
stable_diffusion:
  model_id: "stabilityai/stable-diffusion-xl-base-1.0"
  use_gpu: true               # 是否使用GPU
  num_inference_steps: 50     # 推理步数
  guidance_scale: 7.5         # 引导强度

# 默认设置
default:
  backend: "openai"           # 默认后端
  output_dir: "./generated_images"  # 输出目录
  max_retries: 3              # 最大重试次数
  timeout: 300                # 超时时间(秒)

# 调试设置
debug:
  enable_logging: true        # 启用日志
  log_level: "INFO"          # 日志级别
  save_debug_info: true      # 保存调试信息
  auto_retry: true           # 自动重试
```

## 🔧 自动调试功能

系统包含智能调试功能，能自动检测和修复常见问题：

### 自动检查项目
- 网络连接状态
- OpenAI API连接
- 系统资源使用
- Python依赖包
- 配置文件完整性

### 自动修复功能
- 安装缺失的依赖包
- 创建默认配置文件
- 清理GPU内存
- 提供配置指导

### 手动诊断
```bash
python main.py --diagnose
```

## 📊 功能模块

### 🖼️ 图片生成模块 (image_generator.py)
- 支持多种生成后端
- 自动后端选择
- 重试机制
- 错误处理

### 🤖 智能体核心 (agent.py)
- 提示词分析和优化
- 智能后端推荐
- 批量处理
- 生成历史管理

### 🔍 调试系统 (debug_system.py)
- 系统健康检查
- 自动问题修复
- 调试信息记录
- 性能监控

### 💻 主程序 (main.py)
- 命令行界面
- 交互模式
- 批量处理
- 统计报告

## 📋 系统要求

### Python版本
- Python 3.8+

### 必需依赖
- requests >= 2.31.0
- openai >= 1.3.0
- pillow >= 10.0.0
- pyyaml >= 6.0.1
- colorama >= 0.4.6

### 可选依赖 (Stable Diffusion)
- torch >= 2.0.0
- transformers >= 4.35.0
- diffusers >= 0.21.0
- accelerate >= 0.24.0
- xformers >= 0.0.22

### GPU要求 (可选)
- NVIDIA GPU with CUDA support
- 8GB+ VRAM (推荐)

## 🐛 常见问题

### Q: OpenAI API密钥错误
A: 请检查 `config.yaml` 中的 `openai.api_key` 设置，确保使用有效的API密钥。

### Q: 依赖包安装失败
A: 运行系统诊断 `python main.py --diagnose`，系统会尝试自动安装缺失的包。

### Q: Stable Diffusion内存不足
A: 可以在配置文件中设置 `stable_diffusion.use_gpu: false` 使用CPU模式，或者减少 `num_inference_steps`。

### Q: 生成的图片质量不好
A: 尝试使用更详细的提示词，添加风格描述和质量关键词。系统会提供优化建议。

## 📝 更新日志

### v1.0.0
- 初始版本发布
- 支持OpenAI DALL-E和Stable Diffusion
- 智能提示词处理
- 自动调试系统
- 交互式CLI界面

## 🤝 贡献

欢迎提交问题报告和功能请求！

## 📄 许可证

MIT License

## 📞 支持

如有问题，请创建Issue或联系开发者。