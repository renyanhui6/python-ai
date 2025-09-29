#!/usr/bin/env python3
"""
智能图片生成器主程序
一个根据文案生成图片的智能体，具有自动调试功能
"""

import os
import sys
import argparse
import json
import time
from typing import Optional, List, Dict, Any
import logging
from colorama import init, Fore, Style

from agent import ImageGenerationAgent
from debug_system import SmartDebugSystem

# 初始化colorama用于彩色输出
init(autoreset=True)

class ImageGeneratorCLI:
    """命令行界面"""
    
    def __init__(self):
        self.agent = None
        self.debug_system = None
        
    def setup_logging(self):
        """设置日志"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('app.log', encoding='utf-8'),
                logging.StreamHandler()
            ]
        )
    
    def print_banner(self):
        """打印启动横幅"""
        banner = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║                    智能图片生成器 v1.0                        ║
║                  根据文案智能生成高质量图片                      ║
║                                                              ║
║  功能特性:                                                    ║
║  • 支持中英文提示词                                           ║
║  • 智能提示词优化                                             ║
║  • 多后端支持 (OpenAI DALL-E, Stable Diffusion)               ║
║  • 自动调试和错误修复                                         ║
║  • 批量生成功能                                               ║
╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""
        print(banner)
    
    def print_colored(self, text: str, color=Fore.WHITE, style=Style.NORMAL):
        """打印彩色文本"""
        print(f"{style}{color}{text}{Style.RESET_ALL}")
    
    def initialize_agent(self) -> bool:
        """初始化智能体"""
        self.print_colored("正在初始化智能体...", Fore.YELLOW)
        
        try:
            self.agent = ImageGenerationAgent()
            self.debug_system = SmartDebugSystem()
            
            # 系统诊断
            self.print_colored("正在进行系统诊断...", Fore.YELLOW)
            diagnosis = self.debug_system.diagnose_and_fix()
            
            if diagnosis['overall_status'] == 'healthy':
                self.print_colored("✓ 系统状态良好", Fore.GREEN)
            else:
                self.print_colored("⚠ 发现系统问题，正在尝试修复...", Fore.YELLOW)
                
                if diagnosis['fix_report']:
                    successful_fixes = len(diagnosis['fix_report']['fixes_successful'])
                    total_fixes = len(diagnosis['fix_report']['fixes_attempted'])
                    self.print_colored(f"修复结果: {successful_fixes}/{total_fixes} 项修复成功", 
                                     Fore.CYAN)
            
            # 显示可用后端
            available_backends = self.agent.image_generator.get_available_backends()
            if available_backends:
                self.print_colored(f"✓ 可用生成后端: {', '.join(available_backends)}", Fore.GREEN)
            else:
                self.print_colored("✗ 没有可用的生成后端!", Fore.RED)
                return False
            
            self.print_colored("✓ 智能体初始化完成", Fore.GREEN)
            return True
            
        except Exception as e:
            self.print_colored(f"✗ 初始化失败: {e}", Fore.RED)
            return False
    
    def interactive_mode(self):
        """交互模式"""
        self.print_colored("\n进入交互模式 (输入 'help' 查看帮助，'quit' 退出)", Fore.CYAN)
        
        while True:
            try:
                # 获取用户输入
                prompt = input(f"\n{Fore.GREEN}请输入提示词: {Style.RESET_ALL}").strip()
                
                if not prompt:
                    continue
                
                if prompt.lower() == 'quit':
                    self.print_colored("再见!", Fore.CYAN)
                    break
                
                if prompt.lower() == 'help':
                    self.show_help()
                    continue
                
                if prompt.lower() == 'stats':
                    self.show_stats()
                    continue
                
                if prompt.lower() == 'history':
                    self.show_history()
                    continue
                
                if prompt.lower() == 'diagnose':
                    self.run_diagnosis()
                    continue
                
                # 生成图片
                self.generate_single_image(prompt)
                
            except KeyboardInterrupt:
                self.print_colored("\n\n用户中断操作", Fore.YELLOW)
                break
            except Exception as e:
                self.print_colored(f"发生错误: {e}", Fore.RED)
    
    def generate_single_image(self, prompt: str, show_analysis: bool = True):
        """生成单张图片"""
        self.print_colored(f"\n开始生成图片: {prompt}", Fore.YELLOW)
        
        # 显示提示词分析
        if show_analysis:
            suggestions = self.agent.suggest_prompt_improvements(prompt)
            analysis = suggestions['original_analysis']
            
            print(f"\n{Fore.CYAN}=== 提示词分析 ==={Style.RESET_ALL}")
            print(f"语言: {analysis['language']}")
            print(f"内容类型: {analysis['content_type']}")
            print(f"复杂度: {analysis['complexity_score']:.2f}")
            print(f"推荐后端: {analysis['suggested_backend']}")
            
            if suggestions['optimized_prompt'] != prompt:
                print(f"优化后的提示词: {suggestions['optimized_prompt']}")
                
                # 询问是否使用优化版本
                use_optimized = input(f"{Fore.YELLOW}是否使用优化版本? (y/N): {Style.RESET_ALL}").lower()
                if use_optimized == 'y':
                    prompt = suggestions['optimized_prompt']
        
        # 生成图片
        start_time = time.time()
        result = self.agent.generate_image_intelligent(prompt)
        generation_time = time.time() - start_time
        
        # 显示结果
        print(f"\n{Fore.CYAN}=== 生成结果 ==={Style.RESET_ALL}")
        
        if result['success']:
            self.print_colored("✓ 图片生成成功!", Fore.GREEN)
            print(f"生成时间: {generation_time:.2f}秒")
            print(f"使用后端: {result['backend_used']}")
            
            if result['image']:
                # 显示图片
                try:
                    result['image'].show()  # 这会在默认图片查看器中打开图片
                except:
                    self.print_colored("无法显示图片，但已保存到输出目录", Fore.YELLOW)
            
        else:
            self.print_colored("✗ 图片生成失败", Fore.RED)
            for error in result['errors']:
                self.print_colored(f"错误: {error}", Fore.RED)
            
            # 如果有调试信息，显示部分内容
            if result['debug_info']:
                self.print_colored("调试信息已记录，输入 'diagnose' 运行系统诊断", Fore.YELLOW)
    
    def batch_generate(self, prompts: List[str]):
        """批量生成"""
        self.print_colored(f"\n开始批量生成 {len(prompts)} 张图片", Fore.YELLOW)
        
        results = self.agent.batch_generate(prompts)
        
        # 统计结果
        successful = sum(1 for r in results if r['success'])
        failed = len(results) - successful
        
        print(f"\n{Fore.CYAN}=== 批量生成结果 ==={Style.RESET_ALL}")
        self.print_colored(f"成功: {successful}/{len(prompts)}", 
                         Fore.GREEN if successful > 0 else Fore.RED)
        
        if failed > 0:
            self.print_colored(f"失败: {failed}/{len(prompts)}", Fore.RED)
            
            # 显示失败的提示词
            failed_prompts = [prompts[i] for i, r in enumerate(results) if not r['success']]
            print("失败的提示词:")
            for fp in failed_prompts:
                print(f"  - {fp}")
    
    def show_help(self):
        """显示帮助信息"""
        help_text = f"""
{Fore.CYAN}=== 帮助信息 ==={Style.RESET_ALL}

可用命令:
  • 直接输入提示词 - 生成单张图片
  • help - 显示此帮助信息
  • stats - 显示生成统计信息
  • history - 显示最近的生成历史
  • diagnose - 运行系统诊断
  • quit - 退出程序

提示词技巧:
  • 使用具体的描述而非抽象概念
  • 指定艺术风格 (如: digital art, oil painting)
  • 添加质量关键词 (如: high quality, detailed)
  • 描述光照条件 (如: soft lighting, dramatic lighting)
  
示例提示词:
  • "一只可爱的小猫坐在彩虹上"
  • "futuristic cityscape at sunset, digital art, high quality"
  • "abstract geometric pattern, vibrant colors, modern art"
"""
        print(help_text)
    
    def show_stats(self):
        """显示统计信息"""
        stats = self.agent.get_generation_stats()
        
        print(f"\n{Fore.CYAN}=== 生成统计 ==={Style.RESET_ALL}")
        print(f"总生成次数: {stats['total_generations']}")
        print(f"成功次数: {stats['successful_generations']}")
        print(f"失败次数: {stats['failed_generations']}")
        
        if stats['total_generations'] > 0:
            success_rate = (stats['successful_generations'] / stats['total_generations']) * 100
            print(f"成功率: {success_rate:.1f}%")
            print(f"平均生成时间: {stats['avg_generation_time']:.2f}秒")
        
        if stats['backend_usage']:
            print("\n后端使用情况:")
            for backend, count in stats['backend_usage'].items():
                print(f"  {backend}: {count}次")
    
    def show_history(self):
        """显示历史记录"""
        history = self.agent.get_generation_history()
        
        if not history:
            self.print_colored("暂无生成历史", Fore.YELLOW)
            return
        
        print(f"\n{Fore.CYAN}=== 最近生成历史 ==={Style.RESET_ALL}")
        for i, record in enumerate(history, 1):
            timestamp = record['timestamp'][:19].replace('T', ' ')  # 简化时间戳
            prompt = record['prompt']
            success = "✓" if record['result']['success'] else "✗"
            color = Fore.GREEN if record['result']['success'] else Fore.RED
            
            print(f"{color}{i}. {success} {timestamp} - {prompt[:50]}{'...' if len(prompt) > 50 else ''}{Style.RESET_ALL}")
    
    def run_diagnosis(self):
        """运行系统诊断"""
        self.print_colored("\n运行系统诊断中...", Fore.YELLOW)
        
        diagnosis = self.debug_system.diagnose_and_fix()
        
        print(f"\n{Fore.CYAN}=== 系统诊断结果 ==={Style.RESET_ALL}")
        
        overall_status = diagnosis['overall_status']
        if overall_status == 'healthy':
            self.print_colored("✓ 系统状态良好", Fore.GREEN)
        else:
            self.print_colored("⚠ 系统存在问题", Fore.YELLOW)
            
            # 显示问题详情
            for check_name, check_result in diagnosis['health_report']['checks'].items():
                if not check_result.get('status', False):
                    message = check_result.get('message', 'unknown_error')
                    self.print_colored(f"  问题: {check_name} - {message}", Fore.RED)
        
        # 显示修复结果
        if diagnosis['fix_report']:
            fix_report = diagnosis['fix_report']
            attempted = len(fix_report['fixes_attempted'])
            successful = len(fix_report['fixes_successful'])
            failed = len(fix_report['fixes_failed'])
            
            if attempted > 0:
                print(f"\n修复尝试: {attempted}")
                if successful > 0:
                    self.print_colored(f"修复成功: {successful}", Fore.GREEN)
                if failed > 0:
                    self.print_colored(f"修复失败: {failed}", Fore.RED)
    
    def run_cli(self, args):
        """运行CLI程序"""
        self.setup_logging()
        self.print_banner()
        
        # 初始化智能体
        if not self.initialize_agent():
            self.print_colored("初始化失败，程序退出", Fore.RED)
            return 1
        
        try:
            if args.prompt:
                # 单次生成模式
                self.generate_single_image(args.prompt, show_analysis=not args.no_analysis)
            
            elif args.batch:
                # 批量生成模式
                if os.path.exists(args.batch):
                    with open(args.batch, 'r', encoding='utf-8') as f:
                        prompts = [line.strip() for line in f if line.strip()]
                    self.batch_generate(prompts)
                else:
                    self.print_colored(f"批量文件不存在: {args.batch}", Fore.RED)
                    return 1
            
            elif args.stats:
                # 显示统计信息
                self.show_stats()
            
            elif args.history:
                # 显示历史记录
                self.show_history()
            
            elif args.diagnose:
                # 运行诊断
                self.run_diagnosis()
            
            else:
                # 交互模式
                self.interactive_mode()
        
        except Exception as e:
            self.print_colored(f"运行时错误: {e}", Fore.RED)
            logging.exception("运行时错误")
            return 1
        
        return 0

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='智能图片生成器')
    
    parser.add_argument('--prompt', '-p', type=str, help='直接生成图片的提示词')
    parser.add_argument('--batch', '-b', type=str, help='批量生成，指定包含提示词的文件路径')
    parser.add_argument('--no-analysis', action='store_true', help='跳过提示词分析')
    parser.add_argument('--stats', action='store_true', help='显示生成统计信息')
    parser.add_argument('--history', action='store_true', help='显示生成历史')
    parser.add_argument('--diagnose', action='store_true', help='运行系统诊断')
    parser.add_argument('--config', type=str, default='config.yaml', help='配置文件路径')
    
    args = parser.parse_args()
    
    cli = ImageGeneratorCLI()
    return cli.run_cli(args)

if __name__ == "__main__":
    sys.exit(main())