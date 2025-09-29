"""
智能体调试系统 - 自动诊断和修复问题
"""

import os
import yaml
import logging
import traceback
import time
import json
from typing import Dict, List, Any, Optional, Callable
from datetime import datetime
import requests
from PIL import Image

class DebugRecorder:
    """调试记录器"""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config.get('debug', {})
        self.debug_dir = './debug_logs'
        os.makedirs(self.debug_dir, exist_ok=True)
        
        self.logger = logging.getLogger(self.__class__.__name__)
        self.session_id = f"debug_{int(time.time())}"
        self.debug_log = []
        
    def record_event(self, event_type: str, details: Dict[str, Any]):
        """记录调试事件"""
        event = {
            'timestamp': datetime.now().isoformat(),
            'session_id': self.session_id,
            'event_type': event_type,
            'details': details
        }
        
        self.debug_log.append(event)
        
        if self.config.get('save_debug_info', True):
            self._save_debug_log(event)
    
    def _save_debug_log(self, event: Dict[str, Any]):
        """保存调试日志"""
        try:
            log_file = os.path.join(self.debug_dir, f"{self.session_id}.json")
            
            # 读取现有日志
            existing_logs = []
            if os.path.exists(log_file):
                with open(log_file, 'r', encoding='utf-8') as f:
                    existing_logs = json.load(f)
            
            # 添加新事件
            existing_logs.append(event)
            
            # 保存更新的日志
            with open(log_file, 'w', encoding='utf-8') as f:
                json.dump(existing_logs, f, ensure_ascii=False, indent=2)
                
        except Exception as e:
            self.logger.error(f"保存调试日志失败: {e}")

class HealthChecker:
    """系统健康检查器"""
    
    def __init__(self, debug_recorder: DebugRecorder):
        self.debug_recorder = debug_recorder
        self.logger = logging.getLogger(self.__class__.__name__)
    
    def check_system_health(self) -> Dict[str, Any]:
        """全面的系统健康检查"""
        health_report = {
            'timestamp': datetime.now().isoformat(),
            'overall_status': 'healthy',
            'checks': {}
        }
        
        # 网络连接检查
        health_report['checks']['network'] = self._check_network()
        
        # OpenAI API检查
        health_report['checks']['openai_api'] = self._check_openai_api()
        
        # 系统资源检查
        health_report['checks']['system_resources'] = self._check_system_resources()
        
        # 依赖包检查
        health_report['checks']['dependencies'] = self._check_dependencies()
        
        # 配置文件检查
        health_report['checks']['config'] = self._check_config()
        
        # 确定整体状态
        failed_checks = [name for name, result in health_report['checks'].items() 
                        if not result.get('status', False)]
        
        if failed_checks:
            health_report['overall_status'] = 'unhealthy'
            health_report['failed_checks'] = failed_checks
        
        # 记录健康检查结果
        self.debug_recorder.record_event('health_check', health_report)
        
        return health_report
    
    def _check_network(self) -> Dict[str, Any]:
        """检查网络连接"""
        try:
            response = requests.get('https://httpbin.org/get', timeout=10)
            return {
                'status': response.status_code == 200,
                'message': 'network_ok' if response.status_code == 200 else 'network_error',
                'details': {'status_code': response.status_code}
            }
        except Exception as e:
            return {
                'status': False,
                'message': 'network_failed',
                'details': {'error': str(e)}
            }
    
    def _check_openai_api(self) -> Dict[str, Any]:
        """检查OpenAI API连接"""
        try:
            # 从配置文件读取API密钥
            with open('config.yaml', 'r', encoding='utf-8') as f:
                config = yaml.safe_load(f)
            
            api_key = config.get('openai', {}).get('api_key', '')
            
            if not api_key or api_key == "your_openai_api_key_here":
                return {
                    'status': False,
                    'message': 'api_key_not_configured',
                    'details': {'error': 'OpenAI API密钥未配置'}
                }
            
            headers = {"Authorization": f"Bearer {api_key}"}
            response = requests.get("https://api.openai.com/v1/models", headers=headers, timeout=10)
            
            return {
                'status': response.status_code == 200,
                'message': 'api_ok' if response.status_code == 200 else 'api_error',
                'details': {'status_code': response.status_code}
            }
            
        except Exception as e:
            return {
                'status': False,
                'message': 'api_check_failed',
                'details': {'error': str(e)}
            }
    
    def _check_system_resources(self) -> Dict[str, Any]:
        """检查系统资源"""
        try:
            import psutil
            
            # 内存使用情况
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            # GPU检查（如果可用）
            gpu_available = False
            gpu_memory = None
            
            try:
                import torch
                if torch.cuda.is_available():
                    gpu_available = True
                    gpu_memory = torch.cuda.get_device_properties(0).total_memory / 1024**3  # GB
            except:
                pass
            
            return {
                'status': True,
                'message': 'resources_ok',
                'details': {
                    'memory_percent': memory.percent,
                    'disk_percent': disk.percent,
                    'gpu_available': gpu_available,
                    'gpu_memory_gb': gpu_memory
                }
            }
            
        except ImportError:
            return {
                'status': True,
                'message': 'psutil_not_available',
                'details': {'error': 'psutil未安装，无法检查系统资源'}
            }
        except Exception as e:
            return {
                'status': False,
                'message': 'resource_check_failed',
                'details': {'error': str(e)}
            }
    
    def _check_dependencies(self) -> Dict[str, Any]:
        """检查依赖包"""
        required_packages = [
            'requests', 'openai', 'pillow', 'torch', 'transformers', 
            'diffusers', 'pyyaml', 'tqdm', 'numpy', 'matplotlib'
        ]
        
        missing_packages = []
        available_packages = []
        
        for package in required_packages:
            try:
                __import__(package)
                available_packages.append(package)
            except ImportError:
                missing_packages.append(package)
        
        return {
            'status': len(missing_packages) == 0,
            'message': 'dependencies_ok' if len(missing_packages) == 0 else 'missing_dependencies',
            'details': {
                'available': available_packages,
                'missing': missing_packages
            }
        }
    
    def _check_config(self) -> Dict[str, Any]:
        """检查配置文件"""
        try:
            if not os.path.exists('config.yaml'):
                return {
                    'status': False,
                    'message': 'config_file_missing',
                    'details': {'error': '配置文件config.yaml不存在'}
                }
            
            with open('config.yaml', 'r', encoding='utf-8') as f:
                config = yaml.safe_load(f)
            
            # 检查必要的配置项
            required_sections = ['openai', 'stable_diffusion', 'default', 'debug']
            missing_sections = [section for section in required_sections if section not in config]
            
            return {
                'status': len(missing_sections) == 0,
                'message': 'config_ok' if len(missing_sections) == 0 else 'config_incomplete',
                'details': {
                    'missing_sections': missing_sections,
                    'available_sections': list(config.keys())
                }
            }
            
        except Exception as e:
            return {
                'status': False,
                'message': 'config_check_failed',
                'details': {'error': str(e)}
            }

class AutoFixSystem:
    """自动修复系统"""
    
    def __init__(self, debug_recorder: DebugRecorder):
        self.debug_recorder = debug_recorder
        self.logger = logging.getLogger(self.__class__.__name__)
        
        # 修复策略映射
        self.fix_strategies = {
            'network_failed': self._fix_network_issues,
            'api_key_not_configured': self._fix_api_key_issues,
            'missing_dependencies': self._fix_dependency_issues,
            'config_file_missing': self._fix_config_issues,
            'gpu_memory_error': self._fix_gpu_memory_issues
        }
    
    def auto_fix_issues(self, health_report: Dict[str, Any]) -> Dict[str, Any]:
        """根据健康检查报告自动修复问题"""
        fix_report = {
            'timestamp': datetime.now().isoformat(),
            'fixes_attempted': [],
            'fixes_successful': [],
            'fixes_failed': []
        }
        
        if health_report['overall_status'] == 'healthy':
            self.logger.info("系统健康，无需修复")
            return fix_report
        
        # 对每个失败的检查项尝试修复
        for check_name, check_result in health_report['checks'].items():
            if not check_result.get('status', False):
                message = check_result.get('message', '')
                
                if message in self.fix_strategies:
                    fix_report['fixes_attempted'].append(check_name)
                    
                    try:
                        success = self.fix_strategies[message](check_result)
                        
                        if success:
                            fix_report['fixes_successful'].append(check_name)
                            self.logger.info(f"成功修复问题: {check_name}")
                        else:
                            fix_report['fixes_failed'].append(check_name)
                            self.logger.warning(f"修复失败: {check_name}")
                            
                    except Exception as e:
                        fix_report['fixes_failed'].append(check_name)
                        self.logger.error(f"修复过程中出错 {check_name}: {e}")
        
        # 记录修复报告
        self.debug_recorder.record_event('auto_fix', fix_report)
        
        return fix_report
    
    def _fix_network_issues(self, check_result: Dict[str, Any]) -> bool:
        """修复网络问题"""
        self.logger.info("尝试修复网络问题...")
        
        # 基本的网络连接建议
        suggestions = [
            "请检查网络连接",
            "尝试使用不同的DNS服务器",
            "检查防火墙设置",
            "如果使用代理，请确保代理设置正确"
        ]
        
        for suggestion in suggestions:
            self.logger.info(f"建议: {suggestion}")
        
        return False  # 网络问题通常需要手动干预
    
    def _fix_api_key_issues(self, check_result: Dict[str, Any]) -> bool:
        """修复API密钥问题"""
        self.logger.info("检测到API密钥问题，提供配置指导...")
        
        instructions = [
            "1. 访问 https://platform.openai.com/api-keys 获取API密钥",
            "2. 在config.yaml文件中设置openai.api_key",
            "3. 确保API密钥有足够的配额",
            "4. 重新启动程序以加载新配置"
        ]
        
        for instruction in instructions:
            self.logger.info(instruction)
        
        return False  # API密钥需要用户手动配置
    
    def _fix_dependency_issues(self, check_result: Dict[str, Any]) -> bool:
        """修复依赖包问题"""
        missing_packages = check_result.get('details', {}).get('missing', [])
        
        if not missing_packages:
            return True
        
        self.logger.info(f"尝试自动安装缺失的依赖包: {missing_packages}")
        
        try:
            import subprocess
            import sys
            
            for package in missing_packages:
                self.logger.info(f"安装包: {package}")
                subprocess.check_call([sys.executable, '-m', 'pip', 'install', package])
            
            self.logger.info("依赖包安装完成")
            return True
            
        except Exception as e:
            self.logger.error(f"自动安装依赖包失败: {e}")
            self.logger.info("请手动运行: pip install -r requirements.txt")
            return False
    
    def _fix_config_issues(self, check_result: Dict[str, Any]) -> bool:
        """修复配置文件问题"""
        if not os.path.exists('config.yaml'):
            self.logger.info("创建默认配置文件...")
            
            default_config = {
                'openai': {
                    'api_key': 'your_openai_api_key_here',
                    'model': 'dall-e-3',
                    'quality': 'standard',
                    'size': '1024x1024'
                },
                'stable_diffusion': {
                    'model_id': 'stabilityai/stable-diffusion-xl-base-1.0',
                    'use_gpu': True,
                    'num_inference_steps': 50,
                    'guidance_scale': 7.5
                },
                'default': {
                    'backend': 'openai',
                    'output_dir': './generated_images',
                    'max_retries': 3,
                    'timeout': 300
                },
                'debug': {
                    'enable_logging': True,
                    'log_level': 'INFO',
                    'save_debug_info': True,
                    'auto_retry': True
                }
            }
            
            try:
                with open('config.yaml', 'w', encoding='utf-8') as f:
                    yaml.dump(default_config, f, default_flow_style=False, allow_unicode=True)
                
                self.logger.info("默认配置文件已创建")
                return True
                
            except Exception as e:
                self.logger.error(f"创建配置文件失败: {e}")
                return False
        
        return True
    
    def _fix_gpu_memory_issues(self, check_result: Dict[str, Any]) -> bool:
        """修复GPU内存问题"""
        self.logger.info("尝试修复GPU内存问题...")
        
        try:
            import torch
            
            # 清理GPU缓存
            if torch.cuda.is_available():
                torch.cuda.empty_cache()
                self.logger.info("已清理GPU缓存")
                return True
            
        except Exception as e:
            self.logger.error(f"GPU内存清理失败: {e}")
        
        return False

class SmartDebugSystem:
    """智能调试系统主类"""
    
    def __init__(self, config_path: str = "config.yaml"):
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                self.config = yaml.safe_load(f)
        except:
            # 如果配置文件不存在，使用默认配置
            self.config = {'debug': {'enable_logging': True}}
        
        self.debug_recorder = DebugRecorder(self.config)
        self.health_checker = HealthChecker(self.debug_recorder)
        self.auto_fix_system = AutoFixSystem(self.debug_recorder)
        
        self.logger = logging.getLogger(self.__class__.__name__)
    
    def diagnose_and_fix(self) -> Dict[str, Any]:
        """诊断系统问题并尝试自动修复"""
        self.logger.info("开始系统诊断...")
        
        # 健康检查
        health_report = self.health_checker.check_system_health()
        
        # 自动修复
        fix_report = None
        if health_report['overall_status'] != 'healthy':
            self.logger.info("发现问题，尝试自动修复...")
            fix_report = self.auto_fix_system.auto_fix_issues(health_report)
            
            # 再次健康检查
            self.logger.info("修复完成，重新检查系统状态...")
            health_report = self.health_checker.check_system_health()
        
        result = {
            'health_report': health_report,
            'fix_report': fix_report,
            'overall_status': health_report['overall_status']
        }
        
        return result
    
    def monitor_function(self, func: Callable, *args, **kwargs) -> Any:
        """监控函数执行，记录调试信息"""
        start_time = time.time()
        
        try:
            # 记录函数开始执行
            self.debug_recorder.record_event('function_start', {
                'function_name': func.__name__,
                'args': str(args)[:200],  # 限制长度
                'kwargs': str(kwargs)[:200]
            })
            
            # 执行函数
            result = func(*args, **kwargs)
            
            # 记录成功执行
            execution_time = time.time() - start_time
            self.debug_recorder.record_event('function_success', {
                'function_name': func.__name__,
                'execution_time': execution_time,
                'result_type': type(result).__name__
            })
            
            return result
            
        except Exception as e:
            # 记录执行错误
            execution_time = time.time() - start_time
            self.debug_recorder.record_event('function_error', {
                'function_name': func.__name__,
                'execution_time': execution_time,
                'error': str(e),
                'traceback': traceback.format_exc()
            })
            
            raise e

if __name__ == "__main__":
    # 测试调试系统
    debug_system = SmartDebugSystem()
    
    print("开始系统诊断和修复...")
    result = debug_system.diagnose_and_fix()
    
    print(f"\n系统状态: {result['overall_status']}")
    
    if result['health_report']['overall_status'] != 'healthy':
        print("发现的问题:")
        for check_name, check_result in result['health_report']['checks'].items():
            if not check_result.get('status', False):
                print(f"- {check_name}: {check_result.get('message', 'unknown_error')}")
    
    if result['fix_report']:
        print(f"\n修复尝试: {len(result['fix_report']['fixes_attempted'])}")
        print(f"修复成功: {len(result['fix_report']['fixes_successful'])}")
        print(f"修复失败: {len(result['fix_report']['fixes_failed'])}")
    
    print("\n调试系统测试完成!")