#!/usr/bin/env python3
"""
测试修复后的免费图片生成器
"""

from free_image_generator import FreeImageAgent

def test_fixed_version():
    """测试修复后的版本"""
    print("🔧 测试修复后的免费图片生成器...")
    
    try:
        # 初始化智能体
        agent = FreeImageAgent()
        print(f"✅ 智能体初始化成功")
        print(f"✅ 可用服务: {', '.join(agent.get_available_services())}")
        
        # 测试不同的调用方式
        test_cases = [
            {
                'name': '基础调用',
                'args': {'prompt': '一只可爱的小猫'},
                'kwargs': {}
            },
            {
                'name': '指定服务',
                'args': {'prompt': 'cute robot'},
                'kwargs': {'service': 'pollinations'}
            },
            {
                'name': '带额外参数',
                'args': {'prompt': 'beautiful landscape'},
                'kwargs': {'service': 'pollinations', 'width': 512, 'height': 512}
            }
        ]
        
        for i, test_case in enumerate(test_cases, 1):
            print(f"\n🧪 测试 {i}: {test_case['name']}")
            
            try:
                # 合并参数
                all_kwargs = {**test_case['args'], **test_case['kwargs']}
                
                # 生成图片（但不保存，只测试调用）
                result = agent.generate_image_free(**all_kwargs)
                
                if result['success']:
                    print(f"   ✅ 成功 - 使用服务: {result['service_used']}")
                    print(f"   ⏱️ 用时: {result['generation_time']:.2f}秒")
                else:
                    print(f"   ❌ 失败 - 错误: {', '.join(result['errors'])}")
                    
            except Exception as e:
                print(f"   💥 异常: {e}")
        
        # 显示统计
        stats = agent.get_stats()
        print(f"\n📊 测试统计:")
        print(f"   总数: {stats['total_generations']}")
        print(f"   成功: {stats['successful_generations']}")
        print(f"   失败: {stats['failed_generations']}")
        
        if stats['service_usage']:
            print(f"   服务使用: {stats['service_usage']}")
        
        print(f"\n🎉 修复测试完成!")
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_fixed_version()