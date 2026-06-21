#!/usr/bin/env python3
"""
Tavily Search API - OpenClaw 集成接口
返回 JSON 格式的搜索结果，方便程序化调用
"""
import sys
import json
from tavily import TavilyClient

API_KEY = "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"

def search(query, **kwargs):
    """执行搜索，返回结果字典"""
    client = TavilyClient(api_key=API_KEY)

    # 默认参数
    params = {
        "query": query,
        "max_results": kwargs.get("max_results", 5),
        "include_answer": kwargs.get("include_answer", True),
        "search_depth": kwargs.get("search_depth", "basic"),
    }

    # 可选参数
    if kwargs.get("days"):
        params["days"] = kwargs["days"]
    if kwargs.get("include_raw_content"):
        params["include_raw_content"] = kwargs["include_raw_content"]
    if kwargs.get("include_images"):
        params["include_images"] = kwargs["include_images"]
    if kwargs.get("include_domains"):
        params["include_domains"] = kwargs["include_domains"]
    if kwargs.get("exclude_domains"):
        params["exclude_domains"] = kwargs["exclude_domains"]

    try:
        result = client.search(**params)
        return {
            "success": True,
            "query": query,
            "answer": result.get("answer", ""),
            "results": [
                {
                    "title": item.get("title", ""),
                    "url": item.get("url", ""),
                    "content": item.get("content", "")[:500],
                    "score": item.get("score", 0)
                }
                for item in result.get("results", [])
            ],
            "total": len(result.get("results", []))
        }
    except Exception as e:
        return {
            "success": False,
            "query": query,
            "error": str(e)
        }

def main():
    """命令行入口，返回 JSON"""
    if len(sys.argv) < 2:
        json.dump({"success": False, "error": "Missing query"}, sys.stdout)
        sys.exit(1)

    query = sys.argv[1]

    # 解析参数
    kwargs = {}
    for i in range(2, len(sys.argv), 2):
        if i + 1 < len(sys.argv):
            key = sys.argv[i].lstrip('-')
            value = sys.argv[i + 1]

            # 转换类型
            if key in ["max_results", "days"]:
                value = int(value)
            elif key in ["include_answer", "include_raw_content", "include_images"]:
                value = value.lower() in ["true", "1", "yes"]

            kwargs[key] = value

    result = search(query, **kwargs)
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
