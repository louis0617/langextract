#!/usr/bin/env python3
"""
简单的中文小说提取测试脚本
用于测试 API 连接和基本功能
"""

import langextract as lx
import textwrap
import os
from pathlib import Path

def test_simple_extraction():
    """测试简单的文本提取"""
    
    # 检查 API 密钥
    api_key = os.environ.get('LANGEXTRACT_API_KEY')
    if not api_key:
        print("❌ 请设置 LANGEXTRACT_API_KEY 环境变量")
        print("   示例: $env:LANGEXTRACT_API_KEY='your-api-key-here'")
        return False
    
    # 使用简单的测试文本
    test_text = """
    林黛玉独自坐在潇湘馆中，望着窗外的落花，心中涌起一阵凄凉。
    她想起贾宝玉的话，眼中不禁落下泪来。突然，她听到远处传来一阵琴声，
    那声音如泣如诉，让人心生怜惜。
    """
    
    # 简化的提取任务
    prompt = textwrap.dedent("""
        从中文文本中提取角色名称和情感状态。
        使用精确的文本进行提取。
    """)
    
    # 简单的示例
    examples = [
        lx.data.ExampleData(
            text="贾宝玉看到林黛玉流泪，心中十分难过。",
            extractions=[
                lx.data.Extraction(
                    extraction_class="角色",
                    extraction_text="贾宝玉",
                    attributes={"情感": "难过"}
                ),
                lx.data.Extraction(
                    extraction_class="角色",
                    extraction_text="林黛玉",
                    attributes={"情感": "流泪"}
                ),
            ]
        )
    ]
    
    print("🧪 开始简单提取测试...")
    print(f"📝 测试文本长度: {len(test_text)} 字符")
    print(f"🔑 API 密钥: {'*' * 10 + api_key[-4:]}")
    
    try:
        # 运行提取
        result = lx.extract(
            text_or_documents=test_text,
            prompt_description=prompt,
            examples=examples,
            model_id="gemini-2.5-flash",
            api_key=api_key,
            extraction_passes=1,    # 只进行1次传递
            max_workers=1,          # 单线程处理
            max_char_buffer=500     # 小文本块
        )
        
        print(f"✅ 提取完成！")
        print(f"📈 提取结果数量: {len(result.extractions)}")
        
        # 显示结果
        for i, extraction in enumerate(result.extractions, 1):
            print(f"\n结果 {i}:")
            print(f"  类别: {extraction.extraction_class}")
            print(f"  文本: {extraction.extraction_text}")
            print(f"  属性: {extraction.attributes}")
        
        # 保存结果 - 修复保存方法
        try:
            # 将结果转换为可保存的格式
            import json
            output_data = []
            for extraction in result.extractions:
                output_data.append({
                    "extraction_class": extraction.extraction_class,
                    "extraction_text": extraction.extraction_text,
                    "attributes": extraction.attributes
                })
            
            with open("test_extractions.jsonl", "w", encoding="utf-8") as f:
                for item in output_data:
                    f.write(json.dumps(item, ensure_ascii=False) + "\n")
            
            print(f"\n💾 结果已保存到: test_extractions.jsonl")
        except Exception as save_error:
            print(f"⚠️  保存失败: {save_error}")
        
        return True
        
    except Exception as e:
        print(f"❌ 提取失败: {e}")
        print(f"错误类型: {type(e).__name__}")
        return False

if __name__ == "__main__":
    print("🚀 简单中文小说提取测试")
    print("=" * 40)
    
    success = test_simple_extraction()
    
    if success:
        print("\n🎉 测试成功！现在可以运行完整版本了。")
    else:
        print("\n⚠️  测试失败，请检查 API 密钥和网络连接。") 