#!/usr/bin/env python3
"""
Tavily Search 测试脚本
"""
import os
from tavily import TavilyClient

# 从环境变量加载 API key
api_key = os.environ.get("TAVILY_API_KEY")
if not api_key:
    print("❌ 错误: 未设置 TAVILY_API_KEY 环境变量")
    print("   请先运行: source .venv/bin/activate && export $(cat .env | xargs)")
    exit(1)

# 创建客户端
client = TavilyClient(api_key=api_key)

# 测试搜索
query = "最新 AI 技术发展"
print(f"🔍 搜索: {query}\n")

try:
    result = client.search(query, max_results=5)

    print("📊 搜索结果:")
    print(f"   状态: {'✅ 成功' if result.get('has_answer') else '❌ 失败'}")
    print(f"   找到 {len(result.get('results', []))} 条结果\n")

    for i, item in enumerate(result.get('results', []), 1):
        print(f"{i}. {item.get('title', '无标题')}")
        print(f"   {item.get('url', '无链接')}")
        print(f"   {item.get('content', '无内容')[:100]}...")
        print()

    print("✅ Tavily Search 配置成功！")

except Exception as e:
    print(f"❌ 错误: {e}")
    exit(1)
