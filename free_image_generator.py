"""
免费图片生成器 - 使用免费API和轻量级解决方案
"""

import os
import yaml
import logging
import requests
import time
import json
from typing import Optional, Dict, Any, List
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
import hashlib
import urllib.parse

class FreeImageGenerator:
    """免费图片生成器 - 集成多个免费服务"""
    
    def __init__(self, config_path: str = "config.yaml"):
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                self.config = yaml.safe_load(f)
        except:
            self.config = {}
        
        self.logger = logging.getLogger(self.__class__.__name__)
        self.output_dir = self.config.get('default', {}).get('output_dir', './generated_images')
        os.makedirs(self.output_dir, exist_ok=True)
        
        # 免费服务列表
        self.free_services = {
            'pollinations': self._generate_with_pollinations,
            'placeholder': self._generate_placeholder_image,
            'picsum': self._generate_with_picsum,
            'robohash': self._generate_with_robohash,
        }
        
        self.logger.info("免费图片生成器初始化完成")
    
    def _generate_with_pollinations(self, prompt: str, **kwargs) -> Optional[Image.Image]:
        """使用 Pollinations.ai 免费服务"""
        try:
            # Pollinations.ai 提供免费的AI图片生成
            base_url = "https://image.pollinations.ai/prompt"
            
            # 编码提示词
            encoded_prompt = urllib.parse.quote(prompt)
            
            # 构建URL
            width = kwargs.get('width', 1024)
            height = kwargs.get('height', 1024)
            url = f"{base_url}/{encoded_prompt}?width={width}&height={height}&nologo=true"
            
            self.logger.info(f"正在使用 Pollinations.ai 生成图片: {prompt}")
            
            # 发送请求
            response = requests.get(url, timeout=60)
            response.raise_for_status()
            
            # 转换为PIL图片
            image = Image.open(BytesIO(response.content))
            
            self.logger.info("Pollinations.ai 图片生成成功")
            return image
            
        except Exception as e:
            self.logger.error(f"Pollinations.ai 生成失败: {e}")
            return None
    
    def _generate_placeholder_image(self, prompt: str, **kwargs) -> Optional[Image.Image]:
        """生成占位符图片，包含提示词文本"""
        try:
            width = kwargs.get('width', 1024)
            height = kwargs.get('height', 1024)
            
            # 创建空白图片
            image = Image.new('RGB', (width, height), color='lightblue')
            draw = ImageDraw.Draw(image)
            
            # 尝试使用系统字体
            try:
                # Windows字体
                font_paths = [
                    'C:/Windows/Fonts/msyh.ttc',  # 微软雅黑
                    'C:/Windows/Fonts/arial.ttf',  # Arial
                    'C:/Windows/Fonts/simhei.ttf',  # 黑体
                ]
                
                font = None
                for font_path in font_paths:
                    if os.path.exists(font_path):
                        try:
                            font = ImageFont.truetype(font_path, 40)
                            break
                        except:
                            continue
                
                if font is None:
                    font = ImageFont.load_default()
                    
            except Exception:
                font = ImageFont.load_default()
            
            # 绘制文本
            text = f"AI图片生成\n\n提示词:\n{prompt}\n\n使用免费服务生成"
            
            # 计算文本位置
            text_bbox = draw.textbbox((0, 0), text, font=font)
            text_width = text_bbox[2] - text_bbox[0]
            text_height = text_bbox[3] - text_bbox[1]
            
            x = (width - text_width) // 2
            y = (height - text_height) // 2
            
            # 绘制文本背景
            padding = 20
            draw.rectangle(
                [x - padding, y - padding, x + text_width + padding, y + text_height + padding],
                fill='white',
                outline='gray',
                width=2
            )
            
            # 绘制文本
            draw.multiline_text((x, y), text, font=font, fill='black', align='center')
            
            self.logger.info("占位符图片生成成功")
            return image
            
        except Exception as e:
            self.logger.error(f"占位符图片生成失败: {e}")
            return None
    
    def _generate_with_picsum(self, prompt: str, **kwargs) -> Optional[Image.Image]:
        """使用 Lorem Picsum 生成随机图片"""
        try:
            width = kwargs.get('width', 1024)
            height = kwargs.get('height', 1024)
            
            # 基于提示词生成种子
            seed = abs(hash(prompt)) % 1000
            
            url = f"https://picsum.photos/{width}/{height}?random={seed}"
            
            self.logger.info(f"正在使用 Lorem Picsum 生成图片")
            
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            
            image = Image.open(BytesIO(response.content))
            
            # 在图片上添加提示词水印
            draw = ImageDraw.Draw(image)
            
            try:
                font = ImageFont.load_default()
                text = f"提示词: {prompt}"
                
                # 在底部添加半透明背景
                text_bbox = draw.textbbox((0, 0), text, font=font)
                text_width = text_bbox[2] - text_bbox[0]
                text_height = text_bbox[3] - text_bbox[1]
                
                # 创建半透明覆盖层
                overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
                overlay_draw = ImageDraw.Draw(overlay)
                
                # 绘制半透明背景
                bg_height = text_height + 20
                overlay_draw.rectangle(
                    [0, height - bg_height, width, height],
                    fill=(0, 0, 0, 128)
                )
                
                # 合并图片
                image = Image.alpha_composite(image.convert('RGBA'), overlay).convert('RGB')
                draw = ImageDraw.Draw(image)
                
                # 绘制文本
                draw.text(
                    (10, height - bg_height + 10),
                    text,
                    font=font,
                    fill='white'
                )
                
            except Exception as e:
                self.logger.warning(f"添加水印失败: {e}")
            
            self.logger.info("Lorem Picsum 图片生成成功")
            return image
            
        except Exception as e:
            self.logger.error(f"Lorem Picsum 生成失败: {e}")
            return None
    
    def _generate_with_robohash(self, prompt: str, **kwargs) -> Optional[Image.Image]:
        """使用 RoboHash 生成机器人/怪物头像"""
        try:
            # RoboHash 基于文本生成独特的图片
            text_hash = hashlib.md5(prompt.encode()).hexdigest()
            
            width = kwargs.get('width', 1024)
            height = kwargs.get('height', 1024)
            
            # 选择不同的风格
            sets = ['set1', 'set2', 'set3', 'set4']  # 不同的机器人风格
            selected_set = sets[abs(hash(prompt)) % len(sets)]
            
            url = f"https://robohash.org/{text_hash}.png?size={width}x{height}&set={selected_set}"
            
            self.logger.info(f"正在使用 RoboHash 生成图片")
            
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            
            image = Image.open(BytesIO(response.content))
            
            self.logger.info("RoboHash 图片生成成功")
            return image
            
        except Exception as e:
            self.logger.error(f"RoboHash 生成失败: {e}")
            return None
    
    def get_available_services(self) -> List[str]:
        """获取可用的免费服务列表"""
        available = []
        
        # 测试网络连接
        test_urls = {
            'pollinations': 'https://image.pollinations.ai/prompt/test',
            'picsum': 'https://picsum.photos/200/200',
            'robohash': 'https://robohash.org/test.png',
        }
        
        for service, url in test_urls.items():
            try:
                response = requests.head(url, timeout=5)
                if response.status_code == 200:
                    available.append(service)
            except:
                pass
        
        # 占位符服务总是可用
        available.append('placeholder')
        
        return available
    
    def generate_image(self, prompt: str, service: str = None, save_image: bool = True, **kwargs) -> Optional[Image.Image]:
        """生成免费图片"""
        # 选择服务
        available_services = self.get_available_services()
        
        if service and service in available_services:
            selected_service = service
        elif available_services:
            # 优先使用 Pollinations.ai（真正的AI生成）
            if 'pollinations' in available_services:
                selected_service = 'pollinations'
            else:
                selected_service = available_services[0]
        else:
            selected_service = 'placeholder'
        
        self.logger.info(f"使用服务: {selected_service}")
        
        # 生成图片
        if selected_service in self.free_services:
            image = self.free_services[selected_service](prompt, **kwargs)
        else:
            image = self._generate_placeholder_image(prompt, **kwargs)
        
        # 保存图片
        if image and save_image:
            timestamp = int(time.time())
            filename = f"free_{selected_service}_{timestamp}.png"
            filepath = os.path.join(self.output_dir, filename)
            image.save(filepath)
            self.logger.info(f"图片已保存到: {filepath}")
        
        return image

class FreeImageAgent:
    """免费图片生成智能体"""
    
    def __init__(self):
        from agent import PromptProcessor
        
        self.prompt_processor = PromptProcessor()
        self.image_generator = FreeImageGenerator()
        self.logger = logging.getLogger(self.__class__.__name__)
        
        # 生成历史记录
        self.generation_history = []
        
        # 性能统计
        self.stats = {
            'total_generations': 0,
            'successful_generations': 0,
            'failed_generations': 0,
            'service_usage': {}
        }
    
    def generate_image_free(self, prompt: str, service: str = None, **kwargs) -> Dict[str, Any]:
        """免费智能图片生成"""
        start_time = time.time()
        
        result = {
            'success': False,
            'image': None,
            'original_prompt': prompt,
            'optimized_prompt': None,
            'service_used': None,
            'generation_time': 0,
            'analysis': None,
            'errors': []
        }
        
        try:
            self.logger.info(f"开始免费智能图片生成: {prompt}")
            
            # 1. 分析提示词
            analysis = self.prompt_processor.analyze_prompt(prompt)
            result['analysis'] = analysis
            
            # 2. 优化提示词
            if analysis['optimization_needed']:
                optimized_prompt = self.prompt_processor.optimize_prompt(prompt, analysis)
                result['optimized_prompt'] = optimized_prompt
            else:
                optimized_prompt = prompt
                result['optimized_prompt'] = prompt
            
            # 3. 获取可用服务
            available_services = self.image_generator.get_available_services()
            
            if not available_services:
                raise Exception("没有可用的免费图片生成服务")
            
            # 4. 选择最佳服务
            if service and service in available_services:
                preferred_service = service
            else:
                preferred_service = self._choose_best_service(analysis, available_services)
            result['service_used'] = preferred_service
            
            # 5. 生成图片
            self.logger.info(f"使用免费服务 {preferred_service} 生成图片")
            # 移除kwargs中的service参数以避免冲突
            generation_kwargs = {k: v for k, v in kwargs.items() if k != 'service'}
            image = self.image_generator.generate_image(
                optimized_prompt, 
                service=preferred_service,
                **generation_kwargs
            )
            
            if image:
                result['success'] = True
                result['image'] = image
                self.stats['successful_generations'] += 1
                self.logger.info("免费图片生成成功")
            else:
                result['errors'].append("图片生成失败")
                self.stats['failed_generations'] += 1
                self.logger.error("免费图片生成失败")
            
        except Exception as e:
            error_msg = f"生成过程中出错: {str(e)}"
            result['errors'].append(error_msg)
            self.stats['failed_generations'] += 1
            self.logger.error(error_msg)
        
        # 更新统计信息
        generation_time = time.time() - start_time
        result['generation_time'] = generation_time
        
        self.stats['total_generations'] += 1
        
        # 记录服务使用统计
        service_used = result['service_used']
        if service_used:
            self.stats['service_usage'][service_used] = self.stats['service_usage'].get(service_used, 0) + 1
        
        # 保存到历史记录
        self.generation_history.append({
            'timestamp': time.time(),
            'prompt': prompt,
            'result': result
        })
        
        return result
    
    def _choose_best_service(self, analysis: Dict[str, Any], available_services: List[str]) -> str:
        """根据分析结果选择最佳服务"""
        # 内容类型偏好
        service_preferences = {
            'portrait': ['robohash', 'pollinations'],
            'landscape': ['picsum', 'pollinations'],
            'animal': ['pollinations', 'placeholder'],
            'abstract': ['pollinations', 'placeholder'],
            'fantasy': ['pollinations', 'robohash'],
            'sci-fi': ['pollinations', 'robohash']
        }
        
        content_type = analysis.get('content_type', 'general')
        preferred_services = service_preferences.get(content_type, ['pollinations'])
        
        # 选择第一个可用的首选服务
        for service in preferred_services:
            if service in available_services:
                return service
        
        # 如果没有首选服务，优先使用真正的AI服务
        if 'pollinations' in available_services:
            return 'pollinations'
        
        # 否则使用第一个可用服务
        return available_services[0] if available_services else 'placeholder'
    
    def get_available_services(self) -> List[str]:
        """获取可用的免费服务"""
        return self.image_generator.get_available_services()
    
    def get_stats(self) -> Dict[str, Any]:
        """获取统计信息"""
        return self.stats.copy()

if __name__ == "__main__":
    # 测试免费图片生成器
    agent = FreeImageAgent()
    
    print("🆓 免费图片生成器测试")
    print(f"可用服务: {agent.get_available_services()}")
    
    # 测试生成
    test_prompts = [
        "一只可爱的小猫",
        "beautiful sunset landscape",
        "futuristic robot"
    ]
    
    for prompt in test_prompts:
        print(f"\n生成图片: {prompt}")
        result = agent.generate_image_free(prompt)
        
        if result['success']:
            print(f"✅ 生成成功! 使用服务: {result['service_used']}")
            print(f"优化后的提示词: {result['optimized_prompt']}")
        else:
            print(f"❌ 生成失败: {result['errors']}")
    
    # 显示统计
    stats = agent.get_stats()
    print(f"\n📊 统计信息:")
    print(f"总数: {stats['total_generations']}, 成功: {stats['successful_generations']}")
    print(f"服务使用: {stats['service_usage']}")