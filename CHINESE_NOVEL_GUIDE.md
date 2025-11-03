# 中文小说信息提取指南

## 🎯 功能概述

本配置可以帮助您使用 LangExtract 和 Gemini API 从中文小说 TXT 文件中提取结构化信息，包括：

- **角色信息**: 角色名称、特征、性格、关系
- **情节事件**: 重要事件、时间地点、影响结果
- **情感描写**: 情感状态、内心活动、情感变化
- **场景描述**: 环境描写、氛围营造、细节描述

## 📁 文件说明

### 主要文件
- `test_langextract.py` - 测试脚本（已配置中文小说提取功能）
- `extract_chinese_novel.py` - 完整的中文小说提取脚本
- `sample_novel.txt` - 示例中文小说文件
- `CHINESE_NOVEL_GUIDE.md` - 本使用指南

## 🚀 快速开始

### 1. 设置 Gemini API 密钥

在 PowerShell 中设置环境变量：
```powershell
$env:LANGEXTRACT_API_KEY="your-gemini-api-key-here"
```

**获取 API 密钥**：
- 访问 [Google AI Studio](https://aistudio.google.com/app/apikey)
- 创建新的 API 密钥
- 复制密钥并设置到环境变量

### 2. 准备您的小说文件

将您的中文小说 TXT 文件放在当前目录，确保：
- 文件编码为 UTF-8
- 文件格式为 .txt
- 文件名不包含特殊字符

### 3. 运行提取

#### 方法一：使用完整提取脚本
```powershell
# 编辑 extract_chinese_novel.py 文件，将 "your_novel.txt" 改为您的文件名
# 然后运行：
langextract_env\Scripts\python.exe extract_chinese_novel.py
```

#### 方法二：使用测试脚本（小规模测试）
```powershell
langextract_env\Scripts\python.exe test_langextract.py
```

## 📊 输出结果

提取完成后，您将获得：

1. **JSONL 文件**: `your_novel_extractions.jsonl`
   - 包含所有提取的结构化数据
   - 每行一个提取项，包含文本位置和属性

2. **HTML 可视化文件**: `your_novel_visualization.html`
   - 交互式可视化界面
   - 可以按类别筛选和搜索
   - 显示提取项在原文中的位置

## ⚙️ 配置参数

### 提取参数
- `extraction_passes=3`: 多次提取提高召回率
- `max_workers=8`: 并行处理线程数
- `max_char_buffer=2000`: 文本块大小

### 模型配置
- `model_id="gemini-2.5-flash"`: 使用 Gemini 2.5 Flash 模型
- 支持长文档处理
- 优化的中文理解能力

## 🎨 自定义提取

### 修改提取类别
在 `extract_chinese_novel.py` 中修改 `prompt` 变量：

```python
prompt = textwrap.dedent("""
    从中文小说文本中提取以下结构化信息：
    
    1. 您想要的类别1：
       - 子类别1
       - 子类别2
    
    2. 您想要的类别2：
       - 子类别1
       - 子类别2
    
    请使用原文中的精确文本进行提取，不要改写或总结。
    为每个提取项提供详细的属性信息。
""")
```

### 修改示例
更新 `examples` 列表中的示例文本和提取项，以更好地指导模型理解您的需求。

## 🔧 故障排除

### 常见问题

1. **API 密钥错误**
   ```
   ❌ 请设置 LANGEXTRACT_API_KEY 环境变量
   ```
   **解决方案**: 检查 API 密钥是否正确设置

2. **文件不存在**
   ```
   ❌ 文件不存在: your_novel.txt
   ```
   **解决方案**: 确保文件路径正确，文件名匹配

3. **编码错误**
   ```
   UnicodeDecodeError: 'utf-8' codec can't decode byte
   ```
   **解决方案**: 确保 TXT 文件使用 UTF-8 编码

4. **API 限制**
   ```
   Rate limit exceeded
   ```
   **解决方案**: 减少 `max_workers` 参数，或等待一段时间后重试

### 性能优化

- **大文件处理**: 对于超长文件，可以分段处理
- **内存优化**: 调整 `max_char_buffer` 参数
- **速度优化**: 根据网络情况调整 `max_workers` 参数

## 📈 示例输出

提取结果示例：
```json
{
  "extraction_class": "角色",
  "extraction_text": "林黛玉",
  "attributes": {
    "特征": "多愁善感",
    "状态": "独自一人",
    "性格": "敏感"
  },
  "source_text": "林黛玉独自坐在潇湘馆中...",
  "start_char": 0,
  "end_char": 3
}
```

## 🎯 使用建议

1. **从小文件开始**: 先用短文本测试配置
2. **逐步优化**: 根据结果调整提示词和示例
3. **保存结果**: 提取结果可以用于后续分析
4. **可视化查看**: 使用 HTML 文件交互式查看结果

## 📞 技术支持

- 查看 `README.md` 获取详细文档
- 访问 [LangExtract GitHub](https://github.com/google/langextract) 获取最新信息
- 检查 `examples/` 目录中的更多示例

---

**祝您提取愉快！** 🎉 