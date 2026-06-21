---
name: tavily-search
description: 使用 Tavily Search 进行实时网络搜索。当用户需要搜索最新信息、新闻、技术文档或任何网络内容时使用此技能。支持中英文搜索，可返回智能总结和原始结果。
---

# Tavily Search

## Overview

使用 Tavily Search API 进行实时网络搜索，获取最新信息并进行智能总结。

## Environment Setup

```bash
# 激活虚拟环境并加载 API Key
cd /Users/shu/.openclaw/workspace
source .venv/bin/activate
export $(cat .env | xargs)
```

## API Key

已配置在 `.env` 文件中：
```
TAVILY_API_KEY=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
```

## Basic Usage

### Python 命令行搜索

```python
from tavily import TavilyClient
import json

client = TavilyClient(api_key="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")

# 基础搜索
result = client.search("你的查询")
print(json.dumps(result, indent=2, ensure_ascii=False))

# 获取答案和来源
answer = result.get('answer', '')
sources = result.get('results', [])

print(f"答案: {answer}\n")
for i, source in enumerate(sources[:3], 1):
    print(f"{i}. {source['title']}")
    print(f"   {source['url']}")
```

### 命令行快速搜索

创建 `/Users/shu/.openclaw/workspace/skills/tavily-search/search.py`:

```python
#!/usr/bin/env python3
import sys
from tavily import TavilyClient

query = ' '.join(sys.argv[1:])
if not query:
    print("用法: python search.py <查询内容>")
    sys.exit(1)

client = TavilyClient(api_key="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")
result = client.search(query, max_results=5, include_answer=True)

if result.get('answer'):
    print(f"💡 {result['answer']}\n")

print("📚 来源:")
for i, item in enumerate(result['results'], 1):
    print(f"{i}. {item['title']}")
    print(f"   {item['url']}")
    if item.get('content'):
        print(f"   {item['content'][:100]}...")
    print()
```

使用：
```bash
python /Users/shu/.openclaw/workspace/skills/tavily-search/search.py "最新 AI 技术"
```

## Advanced Search Options

```python
result = client.search(
    query="你的查询",
    search_depth="advanced",      # basic 或 advanced（更深入搜索）
    max_results=10,                # 返回结果数量
    include_answer=True,          # 包含 AI 总结的答案
    include_raw_content=False,    # 是否返回完整网页内容
    include_images=False,         # 是否搜索图片
    include_domains=None,         # 限制搜索域名: ["wikipedia.org"]
    exclude_domains=None,         # 排除域名
    days=7                        # 限制时间范围（过去 N 天）
)
```

## Search Scenarios

### 1. 技术文档搜索
```python
# 搜索 Python 异步编程
result = client.search(
    "Python async await 最佳实践",
    search_depth="advanced",
    max_results=5,
    include_answer=True
)
```

### 2. 新闻搜索
```python
# 搜索最新科技新闻
result = client.search(
    "人工智能最新突破 2025",
    days=7,
    max_results=10,
    include_answer=True
)
```

### 3. 学术/研究搜索
```python
# 限制到特定来源
result = client.search(
    "机器学习论文 2025",
    include_domains=["arxiv.org", "scholar.google.com"],
    search_depth="advanced"
)
```

### 4. 产品信息搜索
```python
# 搜索产品对比
result = client.search(
    "MacBook Pro M4 vs M3 对比",
    max_results=5,
    include_answer=True
)
```

## Output Format

建议格式化输出：

```
🔍 搜索: [查询内容]

💡 AI 总结:
[智能答案，如果存在]

📚 结果 (前 5 条):

1. [标题]
   📎 [URL]
   📝 [摘要内容...]

2. [标题]
   📎 [URL]
   📝 [摘要内容...]

...
```

## Best Practices

- **使用 include_answer=True** 获取 AI 总结，节省用户时间
- **中文搜索**: Tavily 支持中文，查询时直接使用中文
- **时效性搜索**: 使用 `days` 参数限制时间范围
- **深度搜索**: 技术问题使用 `search_depth="advanced"`
- **结果数量**: 默认返回 5-10 条结果，避免信息过载

## Error Handling

```python
try:
    result = client.search(query)
except Exception as e:
    print(f"搜索失败: {e}")
    # 可以尝试备用搜索方法或提示用户
```

## Testing

运行测试脚本验证配置：
```bash
python /Users/shu/.openclaw/workspace/tavily_test.py
```

---

*API Key: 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*
