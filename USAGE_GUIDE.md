# LangExtract 使用指南

## 安装状态 ✅

LangExtract 已成功安装在您的系统中！

- **版本**: 1.0.7
- **Python 版本**: 3.11.9
- **虚拟环境**: `langextract_env`
- **安装方式**: 开发模式安装 (`pip install -e .`)

## 快速开始

### 1. 激活虚拟环境

在 Windows PowerShell 中：
```powershell
langextract_env\Scripts\activate
```

或者直接使用虚拟环境中的 Python：
```powershell
langextract_env\Scripts\python.exe your_script.py
```

### 2. 基本使用示例

```python
import langextract as lx
import textwrap

# 定义提取任务
prompt = textwrap.dedent("""
    从文本中提取角色名称和情感。
    使用精确的文本进行提取，不要改写。
""")

# 提供示例
examples = [
    lx.data.ExampleData(
        text="罗密欧深情地看着朱丽叶。",
        extractions=[
            lx.data.Extraction(
                extraction_class="角色",
                extraction_text="罗密欧",
                attributes={"情感": "深情"}
            ),
            lx.data.Extraction(
                extraction_class="角色",
                extraction_text="朱丽叶", 
                attributes={"情感": "被爱慕"}
            ),
        ]
    )
]

# 输入文本
input_text = "墨丘西奥对罗密欧的浪漫话语开怀大笑。"

# 运行提取
result = lx.extract(
    text_or_documents=input_text,
    prompt_description=prompt,
    examples=examples,
    model_id="gemini-2.5-flash"  # 需要 API 密钥
)
```

### 3. API 密钥设置（可选）

如果您想使用云模型（如 Gemini），需要设置 API 密钥：

#### 方法 1: 环境变量
```powershell
$env:LANGEXTRACT_API_KEY="your-api-key-here"
```

#### 方法 2: .env 文件（推荐）
创建 `.env` 文件：
```
LANGEXTRACT_API_KEY=your-api-key-here
```

### 4. 本地模型使用

如果您想使用本地模型（如 Ollama），无需 API 密钥：

```python
result = lx.extract(
    text_or_documents=input_text,
    prompt_description=prompt,
    examples=examples,
    model_id="gemma2:2b",  # Ollama 模型
    model_url="http://localhost:11434",
    fence_output=False,
    use_schema_constraints=False
)
```

## 目录结构

```
langextract/
├── langextract/          # 核心库代码
├── examples/             # 示例代码
├── tests/               # 测试文件
├── docs/                # 文档
├── langextract_env/     # 虚拟环境
├── README.md            # 英文说明文档
├── test_langextract.py  # 测试脚本
└── USAGE_GUIDE.md       # 本使用指南
```

## 示例文件

查看 `examples/` 目录中的示例：
- 罗密欧与朱丽叶全文提取
- 药物信息提取
- 放射学报告结构化

## 测试安装

运行测试脚本验证安装：
```powershell
langextract_env\Scripts\python.exe test_langextract.py
```

## 更多资源

- [官方 GitHub 仓库](https://github.com/google/langextract)
- [PyPI 包页面](https://pypi.org/project/langextract/)
- [详细文档](https://github.com/google/langextract/blob/main/README.md)

## 故障排除

如果遇到问题：

1. **导入错误**: 确保使用虚拟环境中的 Python
2. **API 错误**: 检查 API 密钥设置
3. **模型错误**: 确认模型 ID 正确且可用

## 许可证

LangExtract 使用 Apache 2.0 许可证。 