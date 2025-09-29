# 快速开始指南 🚀

## 1. 安装依赖

```bash
pip install -r requirements.txt
```

## 2. 配置API密钥

编辑 `config.yaml` 文件，将你的OpenAI API密钥替换进去：

```yaml
openai:
  api_key: "sk-your-actual-api-key-here"  # 替换为你的真实API密钥
```

## 3. 获取OpenAI API密钥

1. 访问 [OpenAI API Keys](https://platform.openai.com/api-keys)
2. 登录你的OpenAI账户
3. 创建新的API密钥
4. 复制密钥并粘贴到配置文件中

## 4. 运行程序

### 交互模式
```bash
python main.py
```

### 直接生成
```bash
python main.py -p "一只可爱的小猫坐在彩虹上"
```

### 系统诊断
```bash
python main.py --diagnose
```

## 5. 示例用法

### 基础示例
```bash
# 中文提示词
python main.py -p "一只可爱的小猫"

# 英文提示词
python main.py -p "a beautiful sunset over the ocean"

# 艺术风格
python main.py -p "科幻风格的未来城市，digital art, high quality"
```

### 批量生成
创建文件 `my_prompts.txt`:
```
一只可爱的小猫
美丽的山脉风景
未来科幻城市
```

运行批量生成:
```bash
python main.py -b my_prompts.txt
```

## 6. 无API密钥测试

如果你没有OpenAI API密钥，可以：

1. 测试系统功能（不生成实际图片）：
```bash
python main.py --diagnose
```

2. 查看提示词分析功能：
```bash
python test_system.py
```

## 7. 故障排除

### 问题：API密钥错误
**解决方案：** 检查 `config.yaml` 中的API密钥是否正确

### 问题：依赖包缺失
**解决方案：** 运行系统诊断，会自动安装缺失的包
```bash
python main.py --diagnose
```

### 问题：GPU内存不足
**解决方案：** 在 `config.yaml` 中设置：
```yaml
stable_diffusion:
  use_gpu: false  # 使用CPU模式
```

## 8. 高级功能

### 查看生成统计
```bash
python main.py --stats
```

### 查看生成历史
```bash
python main.py --history
```

### 导出历史记录（交互模式中）
运行程序后输入相关命令查看历史和统计信息

## 9. 文件结构

```
python/
├── main.py                 # 主程序
├── agent.py               # 智能体核心
├── image_generator.py     # 图片生成模块
├── debug_system.py        # 调试系统
├── config.yaml           # 配置文件
├── requirements.txt       # 依赖包
├── README.md             # 完整文档
├── QUICK_START.md        # 快速开始指南
├── test_system.py        # 系统测试
└── batch_prompts_example.txt  # 批量生成示例
```

## 10. 支持与帮助

如果遇到问题：

1. 首先运行系统诊断：`python main.py --diagnose`
2. 查看日志文件：`app.log` 和 `image_generator.log`
3. 运行测试：`python test_system.py`
4. 查看完整文档：`README.md`

---

🎉 **开始使用你的智能图片生成器吧！**