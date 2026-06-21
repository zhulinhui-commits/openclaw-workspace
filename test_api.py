#!/usr/bin/env python3

import requests
import sys

# 测试不同的股票API

print("测试1: 新浪财经")
try:
    r = requests.get("http://hq.sinajs.cn/list=sz002812", timeout=3)
    print(f"状态码: {r.status_code}")
    print(f"编码: {r.encoding}")
    print(f"内容: {r.text[:200]}")
except Exception as e:
    print(f"失败: {e}")

print("\n测试2: 东方财富")
try:
    r = requests.get("http://push2.eastmoney.com/api/qt/stock/get?secid=0.002812&fields=f43,f44,f45,f46,f47,f48,f49,f50,f51,f52,f57,f58,f60,f107,f116,f117,f127,f152,f161,f162,f168,f169,f170,f171", timeout=3)
    print(f"状态码: {r.status_code}")
    print(f"内容: {r.text[:200]}")
except Exception as e:
    print(f"失败: {e}")

print("\n测试3: 腾讯财经")
try:
    r = requests.get("http://qt.gtimg.cn/q=sz002812", timeout=3)
    print(f"状态码: {r.status_code}")
    print(f"编码: {r.encoding}")
    print(f"内容: {r.text[:200]}")
except Exception as e:
    print(f"失败: {e}")
