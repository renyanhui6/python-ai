"""
图片生成模块 - 支持多种后端的智能图片生成器
"""

import os
import yaml
import logging
import requests
import time
from typing import Optional, Dict, Any, List
from abc import ABC, abstractmethod
from PIL import Image
from io import BytesIO

# 可选依赖
try:
    import torch
    TORCH_AVAILABLE = True
except ImportError:
    TORCH_AVAILABLE = False
    torch = None

class ImageGeneratorBase(ABC):
    """图片生成器基类"""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.logger = logging.getLogger(self.__class__.__name__)
    
    @abstractmethod
    def generate_image(self, prompt: str, **kwargs) -> Optional[Image.Image]:
        """生成图片的抽象方法"""
        pass
    
    @abstractmethod
    def is_available(self) -> bool:
        """检查生成器是否可用"""
        pass

class OpenAIImageGenerator(ImageGeneratorBase):
    """OpenAI DALL-E 图片生成器"""
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.openai_config = config.get('openai', {})
        self.api_key = self.openai_config.get('api_key')
        
        # 检查API密钥
        if not self.api_key or self.api_key == "your_openai_api_key_here":
            self.logger.warning("OpenAI API密钥未设置或使用默认值")
    
    def is_available(self) -> bool:
        """检查OpenAI API是否可用"""
        if not self.api_key or self.api_key == "your_openai_api_key_here":
            return False
        
        # 简单的API连通性测试
        try:
            headers = {"Authorization": f"Bearer {self.api_key}"}
            response = requests.get(
                "https://api.openai.com/v1/models", 
                headers=headers, 
                timeout=10
            )
            return response.status_code == 200
        except Exception as e:
            self.logger.error(f"OpenAI API连接测试失败: {e}")
            return False
    
    def generate_image(self, prompt: str, **kwargs) -> Optional[Image.Image]:
        """使用OpenAI DALL-E生成图片"""
        try:
            import openai
            
            # 设置API密钥
            openai.api_key = self.api_key
            
            # 准备请求参数
            params = {
                "prompt": prompt,
                "model": self.openai_config.get('model', 'dall-e-3'),
                "quality": self.openai_config.get('quality', 'standard'),
                "size": self.openai_config.get('size', '1024x1024'),
                "n": 1
            }
            
            # 更新参数
            params.update(kwargs)
            
            self.logger.info(f"开始使用OpenAI生成图片，提示词: {prompt}")
            
            # 调用OpenAI API
            response = openai.images.generate(**params)
            
            # 获取图片URL
            image_url = response.data[0].url
            
            # 下载图片
            img_response = requests.get(image_url, timeout=60)
            img_response.raise_for_status()
            
            # 转换为PIL Image
            image = Image.open(BytesIO(img_response.content))
            
            self.logger.info("OpenAI图片生成成功")
            return image
            
        except Exception as e:
            self.logger.error(f"OpenAI图片生成失败: {e}")
            return None

class StableDiffusionGenerator(ImageGeneratorBase):
    """Stable Diffusion 本地图片生成器"""
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.sd_config = config.get('stable_diffusion', {})
        self.pipeline = None
        self._load_model()
    
    def _load_model(self):
        """加载Stable Diffusion模型"""
        try:
            if not TORCH_AVAILABLE:
                self.logger.warning("PyTorch不可用，Stable Diffusion功能被禁用")
                self.pipeline = None
                return
                
            from diffusers import DiffusionPipeline
            
            model_id = self.sd_config.get('model_id', 'stabilityai/stable-diffusion-xl-base-1.0')
            use_gpu = self.sd_config.get('use_gpu', True) and torch.cuda.is_available()
            
            self.logger.info(f"正在加载Stable Diffusion模型: {model_id}")
            
            self.pipeline = DiffusionPipeline.from_pretrained(
                model_id,
                torch_dtype=torch.float16 if use_gpu else torch.float32,
                use_safetensors=True,
                variant="fp16" if use_gpu else None
            )
            
            if use_gpu:
                self.pipeline = self.pipeline.to("cuda")
                # 启用内存优化
                self.pipeline.enable_model_cpu_offload()
                
            self.logger.info("Stable Diffusion模型加载成功")
            
        except ImportError as e:
            self.logger.warning(f"Stable Diffusion依赖不可用: {e}")
            self.pipeline = None
        except Exception as e:
            self.logger.error(f"Stable Diffusion模型加载失败: {e}")
            self.pipeline = None
    
    def is_available(self) -> bool:
        """检查Stable Diffusion是否可用"""
        return self.pipeline is not None
    
    def generate_image(self, prompt: str, **kwargs) -> Optional[Image.Image]:
        """使用Stable Diffusion生成图片"""
        if not self.is_available():
            self.logger.error("Stable Diffusion模型不可用")
            return None
        
        try:
            # 准备生成参数
            params = {
                "prompt": prompt,
                "num_inference_steps": self.sd_config.get('num_inference_steps', 50),
                "guidance_scale": self.sd_config.get('guidance_scale', 7.5),
                "width": 1024,
                "height": 1024
            }
            
            # 更新参数
            params.update(kwargs)
            
            self.logger.info(f"开始使用Stable Diffusion生成图片，提示词: {prompt}")
            
            # 生成图片
            result = self.pipeline(**params)
            image = result.images[0]
            
            self.logger.info("Stable Diffusion图片生成成功")
            return image
            
        except Exception as e:
            self.logger.error(f"Stable Diffusion图片生成失败: {e}")
            return None

class ImageGeneratorManager:
    """图片生成器管理器"""
    
    def __init__(self, config_path: str = "config.yaml"):
        # 加载配置
        with open(config_path, 'r', encoding='utf-8') as f:
            self.config = yaml.safe_load(f)
        
        # 设置日志
        self._setup_logging()
        
        # 初始化生成器
        self.generators = {
            'openai': OpenAIImageGenerator(self.config),
            'stable_diffusion': StableDiffusionGenerator(self.config)
        }
        
        # 默认后端
        self.default_backend = self.config.get('default', {}).get('backend', 'openai')
        self.output_dir = self.config.get('default', {}).get('output_dir', './generated_images')
        
        # 创建输出目录
        os.makedirs(self.output_dir, exist_ok=True)
        
        self.logger = logging.getLogger(self.__class__.__name__)
        
        # 检查可用的生成器
        self._check_available_generators()
    
    def _setup_logging(self):
        """设置日志系统"""
        debug_config = self.config.get('debug', {})
        if debug_config.get('enable_logging', True):
            level = getattr(logging, debug_config.get('log_level', 'INFO'))
            logging.basicConfig(
                level=level,
                format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                handlers=[
                    logging.StreamHandler(),
                    logging.FileHandler('image_generator.log', encoding='utf-8')
                ]
            )
    
    def _check_available_generators(self):
        """检查可用的生成器"""
        self.available_generators = []
        for name, generator in self.generators.items():
            if generator.is_available():
                self.available_generators.append(name)
                self.logger.info(f"生成器 '{name}' 可用")
            else:
                self.logger.warning(f"生成器 '{name}' 不可用")
    
    def get_available_backends(self) -> List[str]:
        """获取可用的后端列表"""
        return self.available_generators.copy()
    
    def generate_image(self, prompt: str, backend: Optional[str] = None, save_image: bool = True, **kwargs) -> Optional[Image.Image]:
        """生成图片"""
        # 选择后端
        if backend is None:
            backend = self.default_backend
        
        if backend not in self.available_generators:
            # 尝试使用任何可用的后端
            if not self.available_generators:
                self.logger.error("没有可用的图片生成后端")
                return None
            backend = self.available_generators[0]
            self.logger.warning(f"指定的后端不可用，使用 '{backend}' 代替")
        
        # 生成图片
        generator = self.generators[backend]
        image = generator.generate_image(prompt, **kwargs)
        
        # 保存图片
        if image and save_image:
            timestamp = int(time.time())
            filename = f"{backend}_{timestamp}.png"
            filepath = os.path.join(self.output_dir, filename)
            image.save(filepath)
            self.logger.info(f"图片已保存到: {filepath}")
        
        return image
    
    def generate_with_retry(self, prompt: str, max_retries: Optional[int] = None, **kwargs) -> Optional[Image.Image]:
        """带重试的图片生成"""
        if max_retries is None:
            max_retries = self.config.get('default', {}).get('max_retries', 3)
        
        for attempt in range(max_retries):
            try:
                image = self.generate_image(prompt, **kwargs)
                if image is not None:
                    return image
                
                self.logger.warning(f"第 {attempt + 1} 次尝试失败，继续重试...")
                
            except Exception as e:
                self.logger.error(f"第 {attempt + 1} 次尝试出错: {e}")
            
            if attempt < max_retries - 1:
                time.sleep(2 ** attempt)  # 指数退避
        
        self.logger.error(f"经过 {max_retries} 次尝试后仍然失败")
        return None

if __name__ == "__main__":
    # 测试代码
    manager = ImageGeneratorManager()
    print(f"可用的生成器: {manager.get_available_backends()}")
    
    # 生成测试图片
    test_prompt = "一只可爱的小猫坐在彩虹上"
    image = manager.generate_with_retry(test_prompt)
    
    if image:
        print("图片生成成功!")
    else:
        print("图片生成失败!")