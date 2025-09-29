#!/usr/bin/env python3
"""
免费图片生成器 - 生产环境版本
优化用于云部署的Web应用
"""

import os
import sys
import threading
import time
from datetime import datetime
from flask import Flask, render_template_string, request, jsonify
import base64
from io import BytesIO
import logging

from free_image_generator import FreeImageAgent

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
agent = None

# 获取端口（云平台会设置PORT环境变量）
PORT = int(os.environ.get('PORT', 5000))
HOST = '0.0.0.0'  # 允许外部访问

# HTML模板（与web_app.py相同但做了生产优化）
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🆓 免费AI图片生成器</title>
    <meta name="description" content="完全免费的AI图片生成器，无需API密钥，支持中英文提示词">
    <meta name="keywords" content="AI图片生成,免费,Pollinations,RoboHash,图片生成器">
    
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Microsoft YaHei', Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            color: #333;
        }

        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }

        .header {
            text-align: center;
            color: white;
            margin-bottom: 30px;
        }

        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
            text-shadow: 0 2px 4px rgba(0,0,0,0.3);
        }

        .header p {
            font-size: 1.2em;
            opacity: 0.9;
        }

        .main-card {
            background: white;
            border-radius: 20px;
            padding: 30px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            margin-bottom: 20px;
        }

        .input-section {
            margin-bottom: 20px;
        }

        .input-group {
            margin-bottom: 20px;
        }

        label {
            display: block;
            margin-bottom: 8px;
            font-weight: bold;
            color: #555;
        }

        input, textarea, select {
            width: 100%;
            padding: 12px;
            border: 2px solid #ddd;
            border-radius: 10px;
            font-size: 16px;
            transition: border-color 0.3s;
        }

        input:focus, textarea:focus, select:focus {
            outline: none;
            border-color: #667eea;
        }

        textarea {
            resize: vertical;
            min-height: 100px;
        }

        .btn {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 15px 30px;
            border-radius: 10px;
            font-size: 18px;
            cursor: pointer;
            transition: transform 0.2s;
            width: 100%;
        }

        .btn:hover {
            transform: translateY(-2px);
        }

        .btn:disabled {
            opacity: 0.6;
            cursor: not-allowed;
            transform: none;
        }

        .loading {
            text-align: center;
            display: none;
            margin: 20px 0;
        }

        .loading-spinner {
            width: 40px;
            height: 40px;
            border: 4px solid #f3f3f3;
            border-top: 4px solid #667eea;
            border-radius: 50%;
            animation: spin 1s linear infinite;
            margin: 0 auto 10px;
        }

        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }

        .result-card {
            background: #f8f9fa;
            border-radius: 15px;
            padding: 20px;
            margin-top: 20px;
            display: none;
        }

        .result-image {
            width: 100%;
            max-width: 500px;
            height: auto;
            border-radius: 10px;
            margin: 0 auto;
            display: block;
            box-shadow: 0 10px 20px rgba(0,0,0,0.1);
        }

        .result-info {
            margin-top: 15px;
            background: white;
            padding: 15px;
            border-radius: 10px;
        }

        .info-item {
            margin-bottom: 10px;
        }

        .info-label {
            font-weight: bold;
            color: #667eea;
        }

        .examples {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 10px;
            margin-top: 15px;
        }

        .example-btn {
            background: #e9ecef;
            color: #495057;
            border: 1px solid #ced4da;
            padding: 10px;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.3s;
            font-size: 14px;
        }

        .example-btn:hover {
            background: #667eea;
            color: white;
        }

        .services-info {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 15px;
            margin-top: 20px;
        }

        .service-card {
            background: #f8f9fa;
            padding: 15px;
            border-radius: 10px;
            text-align: center;
        }

        .service-icon {
            font-size: 2em;
            margin-bottom: 10px;
        }

        .footer {
            text-align: center;
            color: white;
            margin-top: 30px;
            opacity: 0.8;
        }

        .status-info {
            background: rgba(255,255,255,0.1);
            color: white;
            padding: 10px;
            border-radius: 10px;
            margin-bottom: 20px;
            text-align: center;
        }

        @media (max-width: 768px) {
            .container {
                padding: 10px;
            }
            
            .header h1 {
                font-size: 2em;
            }
            
            .main-card {
                padding: 20px;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🆓 免费AI图片生成器</h1>
            <p>完全免费 · 无需API密钥 · 智能优化 · 云端部署</p>
        </div>

        <div class="status-info">
            <span id="statusText">🚀 系统正在初始化...</span>
        </div>

        <div class="main-card">
            <div class="input-section">
                <div class="input-group">
                    <label for="prompt">🎨 图片描述 (支持中英文)</label>
                    <textarea id="prompt" placeholder="请输入你想要生成的图片描述，例如：一只可爱的小猫坐在彩虹上"></textarea>
                </div>

                <div class="input-group">
                    <label for="service">🔧 生成服务</label>
                    <select id="service">
                        <option value="">自动选择最佳服务</option>
                        <option value="pollinations">🤖 Pollinations.ai (AI生成)</option>
                        <option value="robohash">🤖 RoboHash (机器人头像)</option>
                        <option value="placeholder">📝 占位符 (离线)</option>
                    </select>
                </div>

                <button class="btn" onclick="generateImage()" id="generateBtn">
                    ✨ 生成图片
                </button>

                <div class="examples">
                    <div class="example-btn" onclick="setPrompt('一只可爱的橘色小猫')">🐱 可爱小猫</div>
                    <div class="example-btn" onclick="setPrompt('beautiful sunset landscape')">🌅 日落风景</div>
                    <div class="example-btn" onclick="setPrompt('futuristic robot character')">🤖 未来机器人</div>
                    <div class="example-btn" onclick="setPrompt('abstract colorful geometric art')">🎨 抽象艺术</div>
                </div>
            </div>

            <div class="loading" id="loading">
                <div class="loading-spinner"></div>
                <p>🎨 正在生成图片，请稍候...</p>
            </div>

            <div class="result-card" id="resultCard">
                <img id="resultImage" class="result-image" alt="Generated Image">
                <div class="result-info" id="resultInfo"></div>
            </div>
        </div>

        <div class="main-card">
            <h3>🌟 免费服务介绍</h3>
            <div class="services-info">
                <div class="service-card">
                    <div class="service-icon">🤖</div>
                    <h4>Pollinations.ai</h4>
                    <p>真正的AI图片生成<br>支持各种艺术风格<br>效果最佳</p>
                </div>
                <div class="service-card">
                    <div class="service-icon">🤖</div>
                    <h4>RoboHash</h4>
                    <p>独特机器人头像<br>基于文本生成<br>风格独特</p>
                </div>
                <div class="service-card">
                    <div class="service-icon">📝</div>
                    <h4>占位符</h4>
                    <p>离线文字图片<br>完全离线可用<br>显示提示词</p>
                </div>
            </div>
        </div>

        <div class="footer">
            <p>🎉 享受免费的AI创作体验！ | 完全开源 | 云端部署</p>
        </div>
    </div>

    <script>
        // 检查系统状态
        function checkStatus() {
            fetch('/status')
                .then(response => response.json())
                .then(data => {
                    if (data.ready) {
                        document.getElementById('statusText').innerHTML = 
                            `✅ 系统就绪 | 可用服务: ${data.services.join(', ')}`;
                        document.getElementById('statusText').style.background = 'rgba(40, 167, 69, 0.2)';
                    } else {
                        document.getElementById('statusText').innerHTML = '⚠️ 系统初始化中...';
                        setTimeout(checkStatus, 2000);
                    }
                })
                .catch(error => {
                    document.getElementById('statusText').innerHTML = '❌ 系统状态检查失败';
                    document.getElementById('statusText').style.background = 'rgba(220, 53, 69, 0.2)';
                });
        }

        function setPrompt(text) {
            document.getElementById('prompt').value = text;
        }

        async function generateImage() {
            const prompt = document.getElementById('prompt').value.trim();
            const service = document.getElementById('service').value;
            
            if (!prompt) {
                alert('请输入图片描述！');
                return;
            }

            // 显示加载状态
            document.getElementById('generateBtn').disabled = true;
            document.getElementById('loading').style.display = 'block';
            document.getElementById('resultCard').style.display = 'none';

            try {
                const response = await fetch('/generate', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        prompt: prompt,
                        service: service || null
                    })
                });

                const result = await response.json();

                if (result.success) {
                    // 显示结果
                    document.getElementById('resultImage').src = 'data:image/png;base64,' + result.image_data;
                    
                    const resultInfo = document.getElementById('resultInfo');
                    resultInfo.innerHTML = `
                        <div class="info-item">
                            <span class="info-label">原始提示词：</span>${result.original_prompt}
                        </div>
                        ${result.optimized_prompt !== result.original_prompt ? 
                            `<div class="info-item">
                                <span class="info-label">优化提示词：</span>${result.optimized_prompt}
                            </div>` : ''
                        }
                        <div class="info-item">
                            <span class="info-label">使用服务：</span>${result.service_used}
                        </div>
                        <div class="info-item">
                            <span class="info-label">生成时间：</span>${result.generation_time.toFixed(2)}秒
                        </div>
                        ${result.analysis ? 
                            `<div class="info-item">
                                <span class="info-label">智能分析：</span>
                                语言: ${result.analysis.language} | 
                                类型: ${result.analysis.content_type} | 
                                复杂度: ${result.analysis.complexity_score.toFixed(2)}
                            </div>` : ''
                        }
                    `;
                    
                    document.getElementById('resultCard').style.display = 'block';
                } else {
                    alert('生成失败：' + (result.errors ? result.errors.join(', ') : '未知错误'));
                }
            } catch (error) {
                alert('请求失败：' + error.message);
            } finally {
                // 恢复按钮状态
                document.getElementById('generateBtn').disabled = false;
                document.getElementById('loading').style.display = 'none';
            }
        }

        // 回车键快速生成
        document.getElementById('prompt').addEventListener('keydown', function(event) {
            if (event.ctrlKey && event.key === 'Enter') {
                generateImage();
            }
        });

        // 页面加载完成后检查状态
        document.addEventListener('DOMContentLoaded', function() {
            setTimeout(checkStatus, 1000);
        });
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/status')
def status():
    """系统状态检查接口"""
    global agent
    
    if agent is None:
        return jsonify({'ready': False, 'services': []})
    
    try:
        services = agent.get_available_services()
        return jsonify({'ready': True, 'services': services})
    except:
        return jsonify({'ready': False, 'services': []})

@app.route('/generate', methods=['POST'])
def generate():
    global agent
    
    if agent is None:
        return jsonify({'success': False, 'errors': ['智能体未初始化']})
    
    try:
        data = request.get_json()
        prompt = data.get('prompt', '')
        service = data.get('service', None)
        
        if not prompt:
            return jsonify({'success': False, 'errors': ['提示词不能为空']})
        
        # 生成图片
        result = agent.generate_image_free(prompt, service=service)
        
        if result['success'] and result['image']:
            # 将图片转换为base64
            buffer = BytesIO()
            result['image'].save(buffer, format='PNG')
            image_data = base64.b64encode(buffer.getvalue()).decode()
            
            response_data = {
                'success': True,
                'image_data': image_data,
                'original_prompt': result['original_prompt'],
                'optimized_prompt': result['optimized_prompt'],
                'service_used': result['service_used'],
                'generation_time': result['generation_time'],
                'analysis': result['analysis']
            }
        else:
            response_data = {
                'success': False,
                'errors': result['errors']
            }
        
        return jsonify(response_data)
        
    except Exception as e:
        logger.error(f"Generation error: {e}")
        return jsonify({'success': False, 'errors': [str(e)]})

@app.route('/health')
def health():
    """健康检查接口（云平台需要）"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

def init_agent():
    """初始化智能体"""
    global agent
    try:
        logger.info("正在初始化智能体...")
        agent = FreeImageAgent()
        logger.info("智能体初始化成功")
        logger.info(f"可用服务: {', '.join(agent.get_available_services())}")
    except Exception as e:
        logger.error(f"智能体初始化失败: {e}")
        agent = None

def main():
    """主函数"""
    logger.info("🚀 启动免费AI图片生成器 - 生产版本")
    
    # 初始化智能体
    init_agent()
    
    # 启动Flask应用
    logger.info(f"🌐 启动Web服务器 - {HOST}:{PORT}")
    app.run(host=HOST, port=PORT, debug=False, threaded=True)

if __name__ == '__main__':
    main()