#!/usr/bin/env python3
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
        extraction_passes=1,    # 减少到1次传递，避免卡住
        max_workers=2,          # 减少并行处理，避免API限制
        max_char_buffer=1000    # 减少文本块大小
    )
    
    print(f"✅ 提取完成！")
    print(f"📈 提取结果数量: {len(result.extractions)}")
    
    # 保存结果
    output_file = Path(file_path).stem + "_extractions.jsonl"
    try:
        import json
        with open(output_file, "w", encoding="utf-8") as f:
            for extraction in result.extractions:
                output_data = {
                    "extraction_class": extraction.extraction_class,
                    "extraction_text": extraction.extraction_text,
                    "attributes": extraction.attributes
                }
                f.write(json.dumps(output_data, ensure_ascii=False) + "\n")
        print(f"💾 结果已保存到: {output_file}")
    except Exception as save_error:
        print(f"⚠️  保存失败: {save_error}")
    
    # 生成可视化
    viz_file = Path(file_path).stem + "_visualization.html"
    try:
        result.visualize(viz_file)
        print(f"📊 可视化已生成: {viz_file}")
    except Exception as viz_error:
        print(f"⚠️  可视化生成失败: {viz_error}")
    
    return result

if __name__ == "__main__":
    # 检查 API 密钥
    api_key = os.environ.get('LANGEXTRACT_API_KEY')
    if not api_key:
        print("❌ 请设置 LANGEXTRACT_API_KEY 环境变量")
        print("   示例: $env:LANGEXTRACT_API_KEY='your-api-key-here'")
        exit(1)
    
    # 指定小说文件路径
    novel_file = "sample_novel.txt"  # 请将 "your_novel.txt" 替换为您的实际文件名，例如 "红楼梦.txt"
    
    if not Path(novel_file).exists():
        print(f"❌ 文件不存在: {novel_file}")
        print("   请将您的小说文件放在当前目录，并更新文件名")
        exit(1)
    
    # 运行提取
    result = extract_from_chinese_novel(novel_file, api_key)
