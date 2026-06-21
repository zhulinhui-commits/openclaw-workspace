# Tavily Search 技能

实时网络搜索技能，基于 Tavily Search API。

## 快速开始

### 1. 命令行使用

```bash
# 基础搜索
cd /Users/shu/.openclaw/workspace
source .venv/bin/activate
python skills/tavily-search/search.py "你的查询"

# 高级选项
python skills/tavily-search/search.py "最新 AI 技术" --max-results 10 --days 7
```

### 2. API 调用（JSON 输出）

```bash
# 返回 JSON 格式结果
python skills/tavily-search/api.py "Python 最佳实践"

# 带参数的 API 调用
python skills/tavily-search/api.py "科技新闻" --max-results 5 --days 7
```

### 3. Python 集成

```python
import sys
sys.path.insert(0, '/Users/shu/.openclaw/workspace/skills/tavily-search')

from api import search

# 基础搜索
result = search("最新 AI 技术")

if result["success"]:
    print(result["answer"])  # AI 总结
    for item in result["results"]:
        print(item["title"])  # 结果标题
        print(item["url"])    # 链接
```

## 文件说明

| 文件 | 说明 |
|------|------|
| `SKILL.md` | 技能文档，详细使用说明 |
| `search.py` | 命令行搜索工具，格式化输出 |
| `api.py` | Python API 接口，返回 JSON |
| `example.py` | 使用示例脚本 |
| `README.md` | 本文件 |
| `_meta.json` | 技能元数据 |

## 搜索参数

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `query` | string | 必需 | 搜索查询 |
| `max_results` | int | 5 | 返回结果数量 |
| `include_answer` | bool | true | 是否包含 AI 总结 |
| `search_depth` | string | basic | 搜索深度：basic 或 advanced |
| `days` | int | null | 限制时间范围（过去 N 天） |
| `include_domains` | list | null | 限制搜索域名 |
| `exclude_domains` | list | null | 排除搜索域名 |

## 使用场景

- 🔍 **实时搜索**：获取最新信息、新闻
- 📚 **技术文档**：搜索编程最佳实践、API 文档
- 📰 **新闻追踪**：关注特定领域的最新动态
- 🎯 **产品调研**：对比产品、查看用户评价
- 📖 **学术研究**：搜索论文、研究报告

## API Key

已配置：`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`

## 示例输出

```
🔍 搜索: 最新 AI 技术

💡 AI 总结:
最新AI技术包括自然语言处理、计算机视觉、强化学习、合成数据和量子AI融合。这些技术推动医疗、金融等领域的创新。

📚 结果 (前 3 条):

1. 深入剖析AI最新的技术趋势，领略各行业AI发展
   📎 https://grapecity.csdn.net/6927d601791c233193d087ba.html
   📝 AI技术趋势 · 1. 自然语言处理（NLP） · 2. 计算机视觉 · 3. 强化学习...
   🎯 相关度: 1.00

2. 2025年AI最新发展：十大趋势与技术突破全解析
   📎 https://zhuanlan.zhihu.com/p/24921453527
   📝 2. **合成数据崛起**：通过算法生成虚拟数据，解决隐私与数据稀缺问题...
   🎯 相关度: 1.00
```

---

**创建时间**: 2026-03-28
**作者**: moe
