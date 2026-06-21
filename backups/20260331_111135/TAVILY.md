# Tavily Search 使用说明

## 安装位置
- **虚拟环境:** `/Users/shu/.openclaw/workspace/.venv`
- **API Key:** 已配置在 `.env` 文件中

## 快速使用

### 1. 激活环境并加载 API Key
```bash
cd /Users/shu/.openclaw/workspace
source .venv/bin/activate
export $(cat .env | xargs)
```

### 2. 运行测试脚本
```bash
python tavily_test.py
```

### 3. 在 Python 中使用
```python
from tavily import TavilyClient

client = TavilyClient(api_key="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")

# 基础搜索
result = client.search("你的查询")

# 高级搜索选项
result = client.search(
    query="你的查询",
    search_depth="advanced",  # basic 或 advanced
    max_results=10,
    include_answer=True,
    include_raw_content=False,
    include_images=False
)

# 获取结果
for item in result['results']:
    print(item['title'])
    print(item['url'])
    print(item['content'])
```

## 主要特性
- ✅ 实时网络搜索
- ✅ 智能答案总结
- ✅ 支持多语言（包括中文）
- ✅ 深度搜索模式
- ✅ 自定义结果数量

## API Key
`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`

---
*最后更新: 2026-03-28*
