#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import sys
from datetime import datetime

def get_stock_tencent(stock_code, name):
    """使用腾讯财经API获取股票数据"""
    try:
        url = f"http://qt.gtimg.cn/q={stock_code}"
        response = requests.get(url, timeout=5)

        if response.status_code != 200:
            return None

        content = response.text
        if '="' not in content:
            return None

        data_str = content.split('="')[1].split('";')[0]
        fields = data_str.split('~')

        if len(fields) < 10:
            return None

        name_from_api = fields[1]
        code_from_api = fields[2]
        price = fields[3]
        change_percent = fields[-2]

        if not price or price == '':
            return None

        return {
            'name': name,
            'code': code_from_api,
            'price': price,
            'change_percent': change_percent
        }

    except Exception as e:
        print(f"获取 {stock_code} 失败: {e}", file=sys.stderr)
        return None

# 测试
stocks = [
    ('sz002812', '恩捷股份'),
    ('sz002709', '天赐材料'),
    ('sz300750', '宁德时代'),
    ('sh603110', '东方材料')
]

print("开始获取股票数据...")

for stock_code, name in stocks:
    data = get_stock_tencent(stock_code, name)

    if not data:
        print(f"📉 {name} 数据获取失败")
        continue

    price = data['price']
    change_percent_str = data['change_percent']

    try:
        change_percent = float(change_percent_str)
    except ValueError:
        print(f"📉 {name}（{data['code']}）无交易数据")
        continue

    if change_percent > 0.00:
        emoji = "📈"
        trend = "上涨"
    elif change_percent < 0.00:
        emoji = "📉"
        trend = "下跌"
    else:
        emoji = "➡️"
        trend = "持平"

    print(f"{emoji} {name}（{data['code']}）当前{trend} {change_percent:.2f}%，价格 {price}")

time_short = datetime.now().strftime("%H:%M")
print(f"\n📡 更新时间：{time_short}")
