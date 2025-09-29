#!/usr/bin/env python3
"""
免费图片生成器主程序
使用完全免费的服务，无需付费API
"""

import os
import sys
import argparse
import time
from typing import List, Dict, Any
import logging
from colorama import init, Fore, Style

from free_image_generator import FreeImageAgent

# 初始化colorama用于彩色输出
init(autoreset=True)

class FreeImageGeneratorCLI:
    """免费版命令行界面"""
    
    def __init__(self):
        self.agent = None
        
    def setup_logging(self):
        """设置日志"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.StreamHandler()
            ]
        )
    
    def print_banner(self):
        """打印启动横幅"""
        banner = f"""
{Fore.GREEN}╔══════════════════════════════════════════════════════════════╗
║                🆓 免费智能图片生成器 v1.0                    ║
║                  完全免费 · 无需API密钥 · 即用即得               ║
║                                                              ║
║  🎯 特色功能:                                                ║
║  • 🌐 多个免费在线服务                                        ║
║  • 🧠 智能提示词分析优化                                       ║
║  • 🎨 多种生成风格选择                                         ║
║  • 📊 详细统计和历史记录                                       ║
║  • 🚀 即开即用，无需配置                                       ║
╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""
        print(banner)
    
    def print_colored(self, text: str, color=Fore.WHITE, style=Style.NORMAL):
        """打印彩色文本"""
        print(f"{style}{color}{text}{Style.RESET_ALL}")
    
    def initialize_agent(self) -> bool:
        """初始化智能体"""
        self.print_colored("正在初始化免费智能体...", Fore.YELLOW)
        
        try:
            self.agent = FreeImageAgent()
            
            # 检查可用服务
            available_services = self.agent.get_available_services()
            if available_services:
                self.print_colored(f"✓ 可用免费服务: {', '.join(available_services)}", Fore.GREEN)
                
                # 显示服务说明
                service_descriptions = {
                    'pollinations': '🤖 Pollinations.ai - 真正的AI图片生成',
                    'picsum': '📸 Lorem Picsum - 精美摄影图片',
                    'robohash': '🤖 RoboHash - 独特机器人头像',
                    'placeholder': '📝 占位符 - 带文字的图片'
                }
                
                print(f"\n{Fore.CYAN}服务详情:{Style.RESET_ALL}")
                for service in available_services:
                    if service in service_descriptions:
                        print(f"  {service_descriptions[service]}")
            else:
                self.print_colored("⚠ 暂无可用服务，将使用离线模式", Fore.YELLOW)
            
            self.print_colored("✓ 免费智能体初始化完成", Fore.GREEN)
            return True
            
        except Exception as e:
            self.print_colored(f"✗ 初始化失败: {e}", Fore.RED)
            return False
    
    def interactive_mode(self):
        """交互模式"""
        self.print_colored("\n🎮 进入交互模式 (输入 'help' 查看帮助，'quit' 退出)", Fore.CYAN)
        
        while True:
            try:
                # 获取用户输入
                prompt = input(f"\n{Fore.GREEN}请输入提示词: {Style.RESET_ALL}").strip()
                
                if not prompt:
                    continue
                
                if prompt.lower() == 'quit':
                    self.print_colored("再见! 感谢使用免费图片生成器! 🎨", Fore.CYAN)
                    break
                
                if prompt.lower() == 'help':
                    self.show_help()
                    continue
                
                if prompt.lower() == 'stats':
                    self.show_stats()
                    continue
                
                if prompt.lower() == 'services':
                    self.show_services()
                    continue
                
                # 生成图片
                self.generate_single_image(prompt)
                
            except KeyboardInterrupt:
                self.print_colored("\n\n👋 用户中断操作", Fore.YELLOW)
                break
            except Exception as e:
                self.print_colored(f"发生错误: {e}", Fore.RED)
    
    def generate_single_image(self, prompt: str, show_analysis: bool = True):
        """生成单张免费图片"""
        self.print_colored(f"\n🎨 开始生成免费图片: {prompt}", Fore.YELLOW)
        
        # 生成图片
        start_time = time.time()
        result = self.agent.generate_image_free(prompt)
        generation_time = time.time() - start_time
        
        # 显示结果
        print(f"\n{Fore.CYAN}=== 生成结果 ==={Style.RESET_ALL}")
        
        if result['success']:
            self.print_colored("✅ 图片生成成功!", Fore.GREEN)
            print(f"⏱️ 生成时间: {generation_time:.2f}秒")
            print(f"🔧 使用服务: {result['service_used']}")
            
            if show_analysis and result['analysis']:
                analysis = result['analysis']
                print(f"\n{Fore.CYAN}📊 智能分析:{Style.RESET_ALL}")
                print(f"  语言: {analysis['language']}")
                print(f"  内容类型: {analysis['content_type']}")
                print(f"  复杂度: {analysis['complexity_score']:.2f}")
            
            if result['optimized_prompt'] != prompt:
                print(f"✨ 优化提示词: {result['optimized_prompt']}")
            
            if result['image']:
                try:
                    result['image'].show()  # 在默认图片查看器中打开
                    self.print_colored("🖼️ 图片已在默认查看器中打开", Fore.GREEN)
                except:
                    self.print_colored("📁 图片已保存到输出目录", Fore.GREEN)
            
        else:
            self.print_colored("❌ 图片生成失败", Fore.RED)
            for error in result['errors']:
                self.print_colored(f"  错误: {error}", Fore.RED)
    
    def batch_generate(self, prompts: List[str]):
        """批量生成免费图片"""
        self.print_colored(f"\n🎯 开始批量生成 {len(prompts)} 张免费图片", Fore.YELLOW)
        
        results = []
        for i, prompt in enumerate(prompts):
            print(f"\n📊 进度: {i+1}/{len(prompts)} - {prompt}")
            result = self.agent.generate_image_free(prompt)
            results.append(result)
            
            if result['success']:
                self.print_colored(f"✅ 成功", Fore.GREEN)
            else:
                self.print_colored(f"❌ 失败", Fore.RED)
            
            # 添加延迟避免请求限制
            if i < len(prompts) - 1:
                time.sleep(1)
        
        # 统计结果
        successful = sum(1 for r in results if r['success'])
        failed = len(results) - successful
        
        print(f"\n{Fore.CYAN}=== 批量生成结果 ==={Style.RESET_ALL}")
        self.print_colored(f"✅ 成功: {successful}/{len(prompts)}", Fore.GREEN)
        
        if failed > 0:
            self.print_colored(f"❌ 失败: {failed}/{len(prompts)}", Fore.RED)
    
    def show_help(self):
        """显示帮助信息"""
        help_text = f"""
{Fore.CYAN}=== 🆓 免费图片生成器帮助 ==={Style.RESET_ALL}

💬 可用命令:
  • 直接输入提示词 - 生成免费图片
  • help - 显示此帮助信息
  • stats - 显示生成统计信息
  • services - 显示可用的免费服务
  • quit - 退出程序

🎯 免费服务说明:
  • 🤖 Pollinations.ai - 真正的AI图片生成，效果最好
  • 📸 Lorem Picsum - 高质量摄影图片，适合风景类
  • 🤖 RoboHash - 独特机器人/头像，适合角色类
  • 📝 占位符 - 离线生成，包含提示词文字

✨ 使用技巧:
  • 使用具体描述词而非抽象概念
  • 英文提示词效果通常更好
  • 系统会自动优化中文提示词
  • 不同服务适合不同类型的图片
  
📝 示例提示词:
  • "一只可爱的橘色小猫"
  • "beautiful mountain landscape at sunset"
  • "futuristic robot with glowing eyes"
  • "colorful abstract geometric pattern"
"""
        print(help_text)
    
    def show_stats(self):
        """显示统计信息"""
        stats = self.agent.get_stats()
        
        print(f"\n{Fore.CYAN}=== 📊 生成统计 ==={Style.RESET_ALL}")
        print(f"📈 总生成次数: {stats['total_generations']}")
        print(f"✅ 成功次数: {stats['successful_generations']}")
        print(f"❌ 失败次数: {stats['failed_generations']}")
        
        if stats['total_generations'] > 0:
            success_rate = (stats['successful_generations'] / stats['total_generations']) * 100
            print(f"📊 成功率: {success_rate:.1f}%")
        
        if stats['service_usage']:
            print(f"\n🔧 服务使用情况:")
            for service, count in stats['service_usage'].items():
                print(f"  {service}: {count}次")
    
    def show_services(self):
        """显示可用服务"""
        available_services = self.agent.get_available_services()
        
        print(f"\n{Fore.CYAN}=== 🌐 可用免费服务 ==={Style.RESET_ALL}")
        
        service_details = {
            'pollinations': {
                'name': '🤖 Pollinations.ai',
                'description': '真正的AI图片生成，支持各种风格',
                'pros': '效果最好，风格多样',
                'suitable': '所有类型图片'
            },
            'picsum': {
                'name': '📸 Lorem Picsum',
                'description': '高质量摄影图片库',
                'pros': '图片质量高，加载快速',
                'suitable': '风景、摄影类图片'
            },
            'robohash': {
                'name': '🤖 RoboHash',
                'description': '基于文本生成独特机器人头像',
                'pros': '独特性强，风格一致',
                'suitable': '头像、机器人、角色类'
            },
            'placeholder': {
                'name': '📝 占位符生成',
                'description': '离线生成带文字的占位图片',
                'pros': '完全离线，显示提示词',
                'suitable': '测试、展示用途'
            }
        }
        
        for service in available_services:
            if service in service_details:
                details = service_details[service]
                status = "🟢 在线" if service != 'placeholder' else "🔵 离线"
                
                print(f"\n{details['name']} {status}")
                print(f"  📄 描述: {details['description']}")
                print(f"  ✨ 优势: {details['pros']}")
                print(f"  🎯 适用: {details['suitable']}")
    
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
                        prompts = [line.strip() for line in f if line.strip() and not line.strip().startswith('#')]
                    self.batch_generate(prompts)
                else:
                    self.print_colored(f"批量文件不存在: {args.batch}", Fore.RED)
                    return 1
            
            elif args.stats:
                # 显示统计信息
                self.show_stats()
            
            elif args.services:
                # 显示服务信息
                self.show_services()
            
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
    parser = argparse.ArgumentParser(description='免费智能图片生成器')
    
    parser.add_argument('--prompt', '-p', type=str, help='直接生成图片的提示词')
    parser.add_argument('--batch', '-b', type=str, help='批量生成，指定包含提示词的文件路径')
    parser.add_argument('--no-analysis', action='store_true', help='跳过提示词分析显示')
    parser.add_argument('--stats', action='store_true', help='显示生成统计信息')
    parser.add_argument('--services', action='store_true', help='显示可用的免费服务')
    
    args = parser.parse_args()
    
    cli = FreeImageGeneratorCLI()
    return cli.run_cli(args)

if __name__ == "__main__":
    sys.exit(main())