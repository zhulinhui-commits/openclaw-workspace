#!/usr/bin/env python3
"""
Tavily Search 快速搜索脚本
"""
import sys
import os
from tavily import TavilyClient

# API Key
API_KEY = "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"

def search(query, max_results=5, include_answer=True, days=None):
    """执行搜索并格式化输出"""
    client = TavilyClient(api_key=API_KEY)

    # 搜索参数
    search_params = {
        "query": query,
        "max_results": max_results,
        "include_answer": include_answer,
        "search_depth": "basic"
    }

    if days:
        search_params["days"] = days

    try:
        result = client.search(**search_params)

        # 打印查询
        print(f"\n🔍 搜索: {query}\n")

        # 打印 AI 答案（如果有）
        if result.get("answer"):
            print(f"💡 AI 总结:\n{result['answer']}\n")

        # 打印结果
        print(f"📚 结果 (前 {len(result.get('results', []))} 条):\n")

        for i, item in enumerate(result.get('results', []), 1):
            print(f"{i}. {item.get('title', '无标题')}")
            print(f"   📎 {item.get('url', '无链接')}")

            # 打印内容摘要
            content = item.get('content', '')
            if content:
                # 限制摘要长度
                preview = content[:150] + "..." if len(content) > 150 else content
                print(f"   📝 {preview}")

            # 打印分数（如果有的话）
            score = item.get('score')
            if score:
                print(f"   🎯 相关度: {score:.2f}")

            print()

        return result

    except Exception as e:
        print(f"❌ 搜索失败: {e}")
        return None

def main():
    """命令行入口"""
    if len(sys.argv) < 2:
        print("用法: python search.py <查询内容> [--max-results N] [--days N]")
        print("示例:")
        print("  python search.py 最新 AI 技术")
        print("  python search.py Python 异步编程 --max-results 10")
        print("  python search.py 科技新闻 --days 7")
        sys.exit(1)

    # 解析参数
    query_parts = []
    max_results = 5
    days = None

    i = 1
    while i < len(sys.argv):
        arg = sys.argv[i]

        if arg == "--max-results" and i + 1 < len(sys.argv):
            max_results = int(sys.argv[i + 1])
            i += 2
        elif arg == "--days" and i + 1 < len(sys.argv):
            days = int(sys.argv[i + 1])
            i += 2
        else:
            query_parts.append(arg)
            i += 1

    query = " ".join(query_parts)

    # 执行搜索
    search(query, max_results=max_results, days=days)

if __name__ == "__main__":
    main()
