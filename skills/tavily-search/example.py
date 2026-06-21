#!/usr/bin/env python3
"""
Tavily Search 使用示例 - 在 OpenClaw 中调用
"""
import json
import sys

# 添加技能路径到 sys.path
sys.path.insert(0, '/Users/shu/.openclaw/workspace/skills/tavily-search')

from api import search

def example_basic_search():
    """基础搜索示例"""
    print("=" * 60)
    print("示例 1: 基础搜索")
    print("=" * 60)

    result = search("最新 AI 技术趋势", max_results=3)

    if result["success"]:
        print(f"\n查询: {result['query']}")
        print(f"\nAI 总结:\n{result['answer']}\n")

        print("搜索结果:")
        for i, item in enumerate(result["results"], 1):
            print(f"{i}. {item['title']}")
            print(f"   {item['url']}")
            print(f"   {item['content'][:100]}...")
            print()

    print()

def example_news_search():
    """新闻搜索示例"""
    print("=" * 60)
    print("示例 2: 新闻搜索（限制时间范围）")
    print("=" * 60)

    result = search("科技新闻", days=7, max_results=5)

    if result["success"]:
        print(f"\n查询: {result['query']} (最近 7 天)")
        print(f"找到 {result['total']} 条结果\n")

        for i, item in enumerate(result["results"], 1):
            print(f"{i}. {item['title']}")
            print(f"   相关度: {item['score']:.2f}")

    print()

def example_deep_search():
    """深度搜索示例"""
    print("=" * 60)
    print("示例 3: 深度搜索（技术文档）")
    print("=" * 60)

    result = search(
        "Python async await 最佳实践",
        search_depth="advanced",
        max_results=5,
        include_answer=True
    )

    if result["success"]:
        print(f"\n查询: {result['query']}")
        print(f"AI 总结:\n{result['answer']}\n")

        print("推荐资源:")
        for i, item in enumerate(result["results"][:3], 1):
            print(f"{i}. {item['title']}")
            print(f"   {item['url']}")

    print()

def example_domain_filter():
    """域名过滤示例"""
    print("=" * 60)
    print("示例 4: 限制搜索域名")
    print("=" * 60)

    result = search(
        "机器学习",
        include_domains=["arxiv.org", "wikipedia.org"],
        max_results=3
    )

    if result["success"]:
        print(f"\n查询: {result['query']}")
        print(f"来源限制: arxiv.org, wikipedia.org\n")

        for i, item in enumerate(result["results"], 1):
            print(f"{i}. {item['title']}")

    print()

def main():
    """运行所有示例"""
    example_basic_search()
    example_news_search()
    example_deep_search()
    example_domain_filter()

    print("=" * 60)
    print("✅ 所有示例运行完成！")
    print("=" * 60)

if __name__ == "__main__":
    main()
