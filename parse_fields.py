#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests

url = "http://qt.gtimg.cn/q=sz002812"
response = requests.get(url, timeout=5)
content = response.text

print(f"原始数据: {content}")

if '="' in content:
    data_str = content.split('="')[1].split('";')[0]
    fields = data_str.split('~')

    print(f"\n字段数量: {len(fields)}")
    print(f"\n所有字段:")
    for i, field in enumerate(fields):
        print(f"  {i:2d}: {field}")

    print(f"\n关键字段:")
    print(f"  名称: {fields[1]}")
    print(f"  代码: {fields[2]}")
    print(f"  当前价: {fields[3]}")
    print(f"  昨收: {fields[4]}")
    print(f"  开盘: {fields[5]}")
    print(f"  成交量: {fields[6]}")
    print(f"  成交额: {fields[7]}")
    print(f"  字段8: {fields[8]}")
    print(f"  字段9: {fields[9]}")
    print(f"  字段10: {fields[10]}")
    print(f"  买一: {fields[11]}")
    print(f"  卖一: {fields[12]}")
    print(f"  买二: {fields[13]}")
    print(f"  卖二: {fields[14]}")
    print(f"  ...")
    print(f"  倒数第3: {fields[-3]}")
    print(f"  倒数第2: {fields[-2]}")
    print(f"  倒数第1: {fields[-1]}")
