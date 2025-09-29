"""
智能体核心模块 - 处理文案生成图片的智能决策
"""

import re
import yaml
import logging
import time
import json
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime
from PIL import Image

from image_generator import ImageGeneratorManager
from debug_system import SmartDebugSystem

class PromptProcessor:
    """提示词处理器"""
    
    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)
        
        # 预定义的提示词优化规则
        self.enhancement_rules = {
            'style_keywords': [
                'digital art', 'concept art', 'illustration', 'painting',
                'photorealistic', 'artistic', 'beautiful', 'detailed'
            ],
            'quality_keywords': [
                'high quality', 'ultra detailed', '4k', 'masterpiece',
                'professional', 'sharp focus', 'vibrant colors'
            ],
            'lighting_keywords': [
                'dramatic lighting', 'soft lighting', 'natural lighting',
                'golden hour', 'cinematic lighting'
            ]
        }
        
        # 中文到英文的常用翻译映射
        self.translation_map = {
            '小猫': 'cute kitten',
            '小狗': 'cute puppy',
            '风景': 'landscape',
            '城市': 'cityscape',
            '夜晚': 'night time',
            '白天': 'daytime',
            '彩虹': 'rainbow',
            '花朵': 'flowers',
            '森林': 'forest',
            '海洋': 'ocean',
            '山脉': 'mountains',
            '星空': 'starry sky',
            '日落': 'sunset',
            '日出': 'sunrise',
            '可爱': 'cute',
            '美丽': 'beautiful',
            '神秘': 'mysterious',
            '梦幻': 'dreamy',
            '科幻': 'sci-fi',
            '未来': 'futuristic'
        }
    
    def analyze_prompt(self, prompt: str) -> Dict[str, Any]:
        """分析提示词内容"""
        analysis = {
            'original_prompt': prompt,
            'language': self._detect_language(prompt),
            'content_type': self._detect_content_type(prompt),
            'style_hints': self._extract_style_hints(prompt),
            'complexity_score': self._calculate_complexity(prompt),
            'suggested_backend': None,
            'optimization_needed': False
        }
        
        # 根据分析结果推荐后端
        analysis['suggested_backend'] = self._recommend_backend(analysis)
        
        # 检查是否需要优化
        analysis['optimization_needed'] = self._needs_optimization(analysis)
        
        return analysis
    
    def _detect_language(self, prompt: str) -> str:
        """检测提示词语言"""
        # 简单的中文检测
        chinese_char_count = len(re.findall(r'[\u4e00-\u9fff]', prompt))
        english_char_count = len(re.findall(r'[a-zA-Z]', prompt))
        
        if chinese_char_count > english_char_count:
            return 'chinese'
        elif english_char_count > 0:
            return 'english'
        else:
            return 'unknown'
    
    def _detect_content_type(self, prompt: str) -> str:
        """检测内容类型"""
        content_keywords = {
            'portrait': ['人', '脸', '头像', 'person', 'face', 'portrait', 'people'],
            'landscape': ['风景', '山', '海', 'landscape', 'mountain', 'sea', 'forest'],
            'animal': ['猫', '狗', '动物', 'cat', 'dog', 'animal', 'pet'],
            'abstract': ['抽象', '概念', 'abstract', 'concept'],
            'fantasy': ['魔幻', '奇幻', '神话', 'fantasy', 'magic', 'mythical'],
            'sci-fi': ['科幻', '未来', '机器人', 'sci-fi', 'futuristic', 'robot', 'space']
        }
        
        prompt_lower = prompt.lower()
        
        for content_type, keywords in content_keywords.items():
            for keyword in keywords:
                if keyword in prompt_lower:
                    return content_type
        
        return 'general'
    
    def _extract_style_hints(self, prompt: str) -> List[str]:
        """提取风格提示"""
        style_keywords = [
            'realistic', 'cartoon', 'anime', 'oil painting', 'watercolor',
            'digital art', 'sketch', 'photography', '写实', '卡通', '动漫',
            '油画', '水彩', '数字艺术', '素描', '摄影'
        ]
        
        found_styles = []
        prompt_lower = prompt.lower()
        
        for style in style_keywords:
            if style in prompt_lower:
                found_styles.append(style)
        
        return found_styles
    
    def _calculate_complexity(self, prompt: str) -> float:
        """计算提示词复杂度 (0-1)"""
        factors = {
            'length': min(len(prompt) / 100, 1.0) * 0.3,
            'word_count': min(len(prompt.split()) / 20, 1.0) * 0.3,
            'detail_words': 0,
            'style_words': 0
        }
        
        # 检查细节描述词
        detail_words = ['detailed', 'intricate', 'elaborate', '详细', '精细', '复杂']
        factors['detail_words'] = sum(1 for word in detail_words if word in prompt.lower()) / 10
        
        # 检查风格词
        style_words = ['style', 'art', 'painting', '风格', '艺术', '绘画']
        factors['style_words'] = sum(1 for word in style_words if word in prompt.lower()) / 10
        
        return min(sum(factors.values()), 1.0)
    
    def _recommend_backend(self, analysis: Dict[str, Any]) -> str:
        """根据分析推荐生成后端"""
        # 基于复杂度和内容类型推荐
        complexity = analysis['complexity_score']
        content_type = analysis['content_type']
        
        # 高复杂度或特定类型推荐Stable Diffusion
        if complexity > 0.7 or content_type in ['fantasy', 'sci-fi', 'abstract']:
            return 'stable_diffusion'
        
        # 默认推荐OpenAI (更稳定和快速)
        return 'openai'
    
    def _needs_optimization(self, analysis: Dict[str, Any]) -> bool:
        """判断是否需要优化提示词"""
        # 中文提示词通常需要优化
        if analysis['language'] == 'chinese':
            return True
        
        # 过短的提示词需要优化
        if len(analysis['original_prompt'].split()) < 3:
            return True
        
        # 缺少风格提示的需要优化
        if not analysis['style_hints']:
            return True
        
        return False
    
    def optimize_prompt(self, prompt: str, analysis: Optional[Dict[str, Any]] = None) -> str:
        """优化提示词"""
        if analysis is None:
            analysis = self.analyze_prompt(prompt)
        
        optimized_prompt = prompt
        
        # 中文翻译处理
        if analysis['language'] == 'chinese':
            optimized_prompt = self._translate_chinese_elements(optimized_prompt)
        
        # 添加质量关键词
        if not any(keyword in optimized_prompt.lower() for keyword in self.enhancement_rules['quality_keywords']):
            optimized_prompt += ", high quality, detailed"
        
        # 根据内容类型添加特定关键词
        content_type = analysis['content_type']
        if content_type == 'portrait' and 'portrait' not in optimized_prompt.lower():
            optimized_prompt += ", portrait style"
        elif content_type == 'landscape' and 'landscape' not in optimized_prompt.lower():
            optimized_prompt += ", landscape photography"
        
        # 添加风格关键词
        if not analysis['style_hints']:
            optimized_prompt += ", digital art"
        
        self.logger.info(f"提示词优化: '{prompt}' -> '{optimized_prompt}'")
        
        return optimized_prompt
    
    def _translate_chinese_elements(self, prompt: str) -> str:
        """翻译中文元素"""
        translated_prompt = prompt
        
        # 使用预定义映射进行翻译
        for chinese, english in self.translation_map.items():
            if chinese in translated_prompt:
                translated_prompt = translated_prompt.replace(chinese, english)
        
        return translated_prompt

class ImageGenerationAgent:
    """图片生成智能体"""
    
    def __init__(self, config_path: str = "config.yaml"):
        # 加载配置
        with open(config_path, 'r', encoding='utf-8') as f:
            self.config = yaml.safe_load(f)
        
        # 初始化组件
        self.prompt_processor = PromptProcessor()
        self.image_generator = ImageGeneratorManager(config_path)
        self.debug_system = SmartDebugSystem(config_path)
        
        self.logger = logging.getLogger(self.__class__.__name__)
        
        # 生成历史记录
        self.generation_history = []
        
        # 性能统计
        self.stats = {
            'total_generations': 0,
            'successful_generations': 0,
            'failed_generations': 0,
            'avg_generation_time': 0,
            'backend_usage': {}
        }
    
    def generate_image_intelligent(self, prompt: str, **kwargs) -> Dict[str, Any]:
        """智能图片生成"""
        start_time = time.time()
        
        result = {
            'success': False,
            'image': None,
            'original_prompt': prompt,
            'optimized_prompt': None,
            'backend_used': None,
            'generation_time': 0,
            'analysis': None,
            'debug_info': {},
            'errors': []
        }
        
        try:
            self.logger.info(f"开始智能图片生成: {prompt}")
            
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
            
            # 3. 选择合适的生成后端
            suggested_backend = analysis['suggested_backend']
            available_backends = self.image_generator.get_available_backends()
            
            if suggested_backend not in available_backends:
                if available_backends:
                    backend = available_backends[0]
                    self.logger.warning(f"推荐的后端 {suggested_backend} 不可用，使用 {backend}")
                else:
                    raise Exception("没有可用的图片生成后端")
            else:
                backend = suggested_backend
            
            result['backend_used'] = backend
            
            # 4. 生成图片
            self.logger.info(f"使用后端 {backend} 生成图片")
            image = self.image_generator.generate_with_retry(
                optimized_prompt, 
                backend=backend,
                **kwargs
            )
            
            if image:
                result['success'] = True
                result['image'] = image
                self.stats['successful_generations'] += 1
                self.logger.info("图片生成成功")
            else:
                result['errors'].append("图片生成失败")
                self.stats['failed_generations'] += 1
                self.logger.error("图片生成失败")
            
        except Exception as e:
            error_msg = f"生成过程中出错: {str(e)}"
            result['errors'].append(error_msg)
            self.stats['failed_generations'] += 1
            self.logger.error(error_msg)
            
            # 记录详细错误信息用于调试
            import traceback
            result['debug_info']['exception'] = traceback.format_exc()
        
        # 更新统计信息
        generation_time = time.time() - start_time
        result['generation_time'] = generation_time
        
        self.stats['total_generations'] += 1
        if self.stats['total_generations'] > 0:
            self.stats['avg_generation_time'] = (
                (self.stats['avg_generation_time'] * (self.stats['total_generations'] - 1) + generation_time) 
                / self.stats['total_generations']
            )
        
        # 记录后端使用统计
        backend_used = result['backend_used']
        if backend_used:
            self.stats['backend_usage'][backend_used] = self.stats['backend_usage'].get(backend_used, 0) + 1
        
        # 保存到历史记录
        self.generation_history.append({
            'timestamp': datetime.now().isoformat(),
            'prompt': prompt,
            'result': result
        })
        
        return result
    
    def batch_generate(self, prompts: List[str], **kwargs) -> List[Dict[str, Any]]:
        """批量生成图片"""
        self.logger.info(f"开始批量生成 {len(prompts)} 张图片")
        
        results = []
        for i, prompt in enumerate(prompts):
            self.logger.info(f"生成进度: {i+1}/{len(prompts)}")
            result = self.generate_image_intelligent(prompt, **kwargs)
            results.append(result)
            
            # 添加延迟避免API限制
            if i < len(prompts) - 1:
                time.sleep(1)
        
        self.logger.info("批量生成完成")
        return results
    
    def get_generation_stats(self) -> Dict[str, Any]:
        """获取生成统计信息"""
        return self.stats.copy()
    
    def get_generation_history(self, limit: int = 10) -> List[Dict[str, Any]]:
        """获取生成历史"""
        return self.generation_history[-limit:]
    
    def clear_history(self):
        """清空生成历史"""
        self.generation_history = []
        self.logger.info("生成历史已清空")
    
    def export_history(self, filepath: str = None) -> str:
        """导出生成历史"""
        if filepath is None:
            timestamp = int(time.time())
            filepath = f"generation_history_{timestamp}.json"
        
        export_data = {
            'export_time': datetime.now().isoformat(),
            'stats': self.stats,
            'history': self.generation_history
        }
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, ensure_ascii=False, indent=2, default=str)
        
        self.logger.info(f"生成历史已导出到: {filepath}")
        return filepath
    
    def diagnose_system(self) -> Dict[str, Any]:
        """诊断系统状态"""
        self.logger.info("开始系统诊断...")
        return self.debug_system.diagnose_and_fix()
    
    def suggest_prompt_improvements(self, prompt: str) -> Dict[str, Any]:
        """建议提示词改进"""
        analysis = self.prompt_processor.analyze_prompt(prompt)
        optimized = self.prompt_processor.optimize_prompt(prompt, analysis)
        
        suggestions = {
            'original_analysis': analysis,
            'optimized_prompt': optimized,
            'improvements': [],
            'tips': []
        }
        
        # 生成改进建议
        if analysis['language'] == 'chinese':
            suggestions['improvements'].append("建议使用英文描述以获得更好的生成效果")
        
        if analysis['complexity_score'] < 0.3:
            suggestions['improvements'].append("可以添加更多细节描述")
        
        if not analysis['style_hints']:
            suggestions['improvements'].append("建议指定艺术风格")
        
        # 生成使用技巧
        suggestions['tips'] = [
            "使用具体的形容词而不是抽象概念",
            "指定光照条件可以改善图片质量",
            "添加'high quality, detailed'等关键词",
            "避免使用否定词，改用正面描述"
        ]
        
        return suggestions

if __name__ == "__main__":
    # 测试智能体
    agent = ImageGenerationAgent()
    
    print("智能体初始化完成")
    print(f"可用后端: {agent.image_generator.get_available_backends()}")
    
    # 系统诊断
    print("\n开始系统诊断...")
    diagnosis = agent.diagnose_system()
    print(f"系统状态: {diagnosis['overall_status']}")
    
    # 测试提示词分析
    test_prompts = [
        "一只可爱的小猫",
        "A beautiful sunset over the ocean",
        "科幻风格的未来城市",
        "cat"
    ]
    
    print("\n提示词分析测试:")
    for prompt in test_prompts:
        print(f"\n原始提示词: {prompt}")
        suggestions = agent.suggest_prompt_improvements(prompt)
        print(f"优化后: {suggestions['optimized_prompt']}")
        print(f"建议: {suggestions['improvements']}")
    
    print("\n智能体测试完成!")