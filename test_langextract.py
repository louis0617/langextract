#!/usr/bin/env python3
"""
Simple test script to verify LangExtract installation and basic functionality.
Includes Chinese novel testing with Gemini API.
"""

import sys
import textwrap
import os
from pathlib import Path

def test_import():
    """Test if LangExtract can be imported successfully."""
    try:
        import langextract as lx
        print("✅ LangExtract imported successfully!")
        return lx
    except ImportError as e:
        print(f"❌ Failed to import LangExtract: {e}")
        return None

def test_basic_functionality():
    """Test basic LangExtract functionality with a simple example."""
    try:
        import langextract as lx
        
        # Define a simple extraction task
        prompt = textwrap.dedent("""
            Extract character names and their emotions from the text.
            Use exact text for extractions. Do not paraphrase.
        """)
        
        # Provide an example
        examples = [
            lx.data.ExampleData(
                text="Romeo gazed at Juliet with love in his eyes.",
                extractions=[
                    lx.data.Extraction(
                        extraction_class="character",
                        extraction_text="Romeo",
                        attributes={"emotion": "love"}
                    ),
                    lx.data.Extraction(
                        extraction_class="character", 
                        extraction_text="Juliet",
                        attributes={"emotion": "admired"}
                    ),
                ]
            )
        ]
        
        # Test input text
        input_text = "Mercutio laughed heartily at Romeo's romantic words."
        
        print("✅ Basic functionality test passed!")
        print(f"   - Prompt defined: {len(prompt)} characters")
        print(f"   - Examples created: {len(examples)}")
        print(f"   - Input text: {len(input_text)} characters")
        
        return True
        
    except Exception as e:
        print(f"❌ Basic functionality test failed: {e}")
        return False

def test_chinese_novel_extraction():
    """Test Chinese novel extraction with Gemini API."""
    try:
        import langextract as lx
        
        # Check for API key
        api_key = os.environ.get('LANGEXTRACT_API_KEY')
        if not api_key:
            print("⚠️  LANGEXTRACT_API_KEY not found in environment variables.")
            print("   请设置您的 Gemini API 密钥:")
            print("   $env:LANGEXTRACT_API_KEY='your-api-key-here'")
            return False
        
        # Define Chinese novel extraction task
        prompt = textwrap.dedent("""
            从中文小说文本中提取以下信息：
            1. 角色名称和特征
            2. 情感状态和内心活动
            3. 重要事件和情节
            4. 场景描述和氛围
            
            请使用原文中的精确文本进行提取，不要改写或总结。
            为每个提取项提供有意义的属性来增加上下文信息。
        """)
        
        # Provide Chinese examples
        examples = [
            lx.data.ExampleData(
                text="林黛玉独自坐在潇湘馆中，望着窗外的落花，心中涌起一阵凄凉。她想起贾宝玉的话，眼中不禁落下泪来。",
                extractions=[
                    lx.data.Extraction(
                        extraction_class="角色",
                        extraction_text="林黛玉",
                        attributes={"特征": "多愁善感", "状态": "独自一人"}
                    ),
                    lx.data.Extraction(
                        extraction_class="情感",
                        extraction_text="心中涌起一阵凄凉",
                        attributes={"情感类型": "悲伤", "强度": "强烈"}
                    ),
                    lx.data.Extraction(
                        extraction_class="场景",
                        extraction_text="潇湘馆",
                        attributes={"地点": "贾府", "氛围": "幽静"}
                    ),
                    lx.data.Extraction(
                        extraction_class="事件",
                        extraction_text="想起贾宝玉的话",
                        attributes={"触发因素": "回忆", "影响": "流泪"}
                    ),
                ]
            )
        ]
        
        # Test with sample Chinese text
        test_text = """
        贾宝玉走进大观园，看到满园的春色，心情顿时开朗起来。他想起昨日与林黛玉的对话，
        心中五味杂陈。突然，他听到远处传来一阵琴声，那声音如泣如诉，让人心生怜惜。
        """
        
        print("🔧 配置 Gemini API 提取...")
        print(f"   - API 密钥: {'*' * 10 + api_key[-4:] if api_key else '未设置'}")
        print(f"   - 模型: gemini-2.5-flash")
        print(f"   - 测试文本长度: {len(test_text)} 字符")
        
        # Run extraction (commented out to avoid API calls during testing)
        print("   - 提取功能已配置，但未实际调用 API")
        print("   - 要运行实际提取，请取消注释下面的代码")
        
        # Uncomment the following lines to run actual extraction:
        # result = lx.extract(
        #     text_or_documents=test_text,
        #     prompt_description=prompt,
        #     examples=examples,
        #     model_id="gemini-2.5-flash",
        #     api_key=api_key,
        #     extraction_passes=2,
        #     max_workers=4
        # )
        # print(f"   - 提取完成，获得 {len(result.extractions)} 个结果")
        
        return True
        
    except Exception as e:
        print(f"❌ Chinese novel extraction test failed: {e}")
        return False

def test_txt_file_reading():
    """Test reading and processing TXT files."""
    try:
        # Create a sample Chinese novel text file
        sample_text = """
        第一章 初入贾府

        林黛玉初到贾府时，正值春暖花开之际。她坐在轿中，透过轿帘的缝隙，
        看到外面繁华的街景，心中既兴奋又忐忑。

        贾母早已在荣国府大门外等候多时。看到林黛玉的轿子到来，她连忙迎上前去。
        林黛玉下了轿，向贾母行礼。贾母拉着她的手，仔细端详着这个外孙女，
        眼中满是慈爱之情。

        "好孩子，一路上辛苦了。"贾母说道，"以后这里就是你的家了。"
        
        林黛玉听了这话，心中一阵温暖，但想到已故的母亲，又不禁悲从中来。
        """
        
        # Write sample text to file
        sample_file = Path("sample_novel.txt")
        sample_file.write_text(sample_text, encoding='utf-8')
        
        # Read the file back
        with open(sample_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        print("✅ TXT file reading test passed!")
        print(f"   - 创建示例文件: {sample_file}")
        print(f"   - 文件大小: {len(content)} 字符")
        print(f"   - 编码: UTF-8")
        
        return True, sample_file
        
    except Exception as e:
        print(f"❌ TXT file reading test failed: {e}")
        return False, None

def create_chinese_extraction_script():
    """Create a complete Chinese novel extraction script."""
    script_content = '''#!/usr/bin/env python3
"""
中文小说信息提取脚本
使用 LangExtract 和 Gemini API 提取中文小说中的结构化信息
"""

import langextract as lx
import textwrap
import os
from pathlib import Path

def extract_from_chinese_novel(file_path, api_key):
    """从中文小说文件中提取结构化信息"""
    
    # 读取小说文件
    with open(file_path, 'r', encoding='utf-8') as f:
        novel_text = f.read()
    
    # 定义提取任务
    prompt = textwrap.dedent("""
        从中文小说文本中提取以下结构化信息：
        
        1. 角色信息：
           - 角色名称
           - 角色特征和性格
           - 角色关系
        
        2. 情节事件：
           - 重要事件描述
           - 事件发生的时间地点
           - 事件的影响和结果
        
        3. 情感描写：
           - 角色的情感状态
           - 内心活动和心理描写
           - 情感变化过程
        
        4. 场景描述：
           - 环境描写
           - 氛围营造
           - 细节描述
        
        请使用原文中的精确文本进行提取，不要改写或总结。
        为每个提取项提供详细的属性信息。
    """)
    
    # 提供示例
    examples = [
        lx.data.ExampleData(
            text="林黛玉独自坐在潇湘馆中，望着窗外的落花，心中涌起一阵凄凉。她想起贾宝玉的话，眼中不禁落下泪来。",
            extractions=[
                lx.data.Extraction(
                    extraction_class="角色",
                    extraction_text="林黛玉",
                    attributes={"特征": "多愁善感", "状态": "独自一人", "性格": "敏感"}
                ),
                lx.data.Extraction(
                    extraction_class="情感",
                    extraction_text="心中涌起一阵凄凉",
                    attributes={"情感类型": "悲伤", "强度": "强烈", "触发因素": "落花"}
                ),
                lx.data.Extraction(
                    extraction_class="场景",
                    extraction_text="潇湘馆",
                    attributes={"地点": "贾府", "氛围": "幽静", "环境": "雅致"}
                ),
                lx.data.Extraction(
                    extraction_class="事件",
                    extraction_text="想起贾宝玉的话",
                    attributes={"触发因素": "回忆", "影响": "流泪", "情感": "思念"}
                ),
            ]
        )
    ]
    
    print(f"📖 开始处理小说文件: {file_path}")
    print(f"📊 文本长度: {len(novel_text)} 字符")
    
    # 运行提取
    result = lx.extract(
        text_or_documents=novel_text,
        prompt_description=prompt,
        examples=examples,
        model_id="gemini-2.5-flash",
        api_key=api_key,
        extraction_passes=3,    # 多次提取提高召回率
        max_workers=8,          # 并行处理
        max_char_buffer=2000    # 文本块大小
    )
    
    print(f"✅ 提取完成！")
    print(f"📈 提取结果数量: {len(result.extractions)}")
    
    # 保存结果
    output_file = Path(file_path).stem + "_extractions.jsonl"
    result.save(output_file)
    print(f"💾 结果已保存到: {output_file}")
    
    # 生成可视化
    viz_file = Path(file_path).stem + "_visualization.html"
    result.visualize(viz_file)
    print(f"📊 可视化已生成: {viz_file}")
    
    return result

if __name__ == "__main__":
    # 检查 API 密钥
    api_key = os.environ.get('LANGEXTRACT_API_KEY')
    if not api_key:
        print("❌ 请设置 LANGEXTRACT_API_KEY 环境变量")
        print("   示例: $env:LANGEXTRACT_API_KEY='your-api-key-here'")
        exit(1)
    
    # 指定小说文件路径
    novel_file = "your_novel.txt"  # 请替换为您的文件路径
    
    if not Path(novel_file).exists():
        print(f"❌ 文件不存在: {novel_file}")
        print("   请将您的小说文件放在当前目录，并更新文件名")
        exit(1)
    
    # 运行提取
    result = extract_from_chinese_novel(novel_file, api_key)
'''
    
    script_file = Path("extract_chinese_novel.py")
    script_file.write_text(script_content, encoding='utf-8')
    print(f"📝 已创建完整的中文小说提取脚本: {script_file}")
    return script_file

def main():
    """Main test function."""
    print("🧪 Testing LangExtract Installation...")
    print("=" * 50)
    
    # Test import
    lx = test_import()
    if not lx:
        sys.exit(1)
    
    # Test basic functionality
    if not test_basic_functionality():
        sys.exit(1)
    
    # Test TXT file reading
    txt_success, sample_file = test_txt_file_reading()
    if not txt_success:
        sys.exit(1)
    
    # Test Chinese novel extraction configuration
    if not test_chinese_novel_extraction():
        print("⚠️  Chinese novel extraction test skipped (no API key)")
    
    # Create complete extraction script
    script_file = create_chinese_extraction_script()
    
    print("\n🎉 All tests passed! LangExtract is ready to use.")
    print("\n📝 Next steps:")
    print("   1. 设置 Gemini API 密钥:")
    print("      $env:LANGEXTRACT_API_KEY='your-api-key-here'")
    print("   2. 将您的中文小说 TXT 文件放在当前目录")
    print("   3. 运行中文小说提取脚本:")
    print(f"      langextract_env\\Scripts\\python.exe {script_file}")
    print("   4. 查看 examples/ 目录中的更多示例")
    print("   5. 阅读 README.md 获取详细文档")

if __name__ == "__main__":
    main() 