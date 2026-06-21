#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import sys
from datetime import datetime

def send_to_wecom(message):
    """输出消息，将被发送到企业微信"""
    print(message)
    sys.stdout.flush()

def get_stock_tencent(stock_code, name):
    """
    使用腾讯财经API获取股票数据
    stock_code: 例如 'sz002812' 或 'sh603110'
    name: 股票名称
    """
    try:
        url = f"http://qt.gtimg.cn/q={stock_code}"
        response = requests.get(url, timeout=5)

        if response.status_code != 200:
            return None

        content = response.text
        # 提取数据部分
        if '="' not in content:
            return None

        # 格式：v_sz002812="51~恩捷股份~002812~69.09~74.20~73.00~...~-5.11~-6.89~74.19~69.00~69"
        data_str = content.split('="')[1].split('";')[0]
        fields = data_str.split('~')

        if len(fields) < 10:
            return None

        # 解析字段
        name_from_api = fields[1]  # 名称
        code_from_api = fields[2]  # 代码
        price = fields[3]  # 当前价
        prev_close = fields[4]  # 昨收
        open_price = fields[5]  # 开盘
        # ... 其他字段
        # 字段31: 涨跌额
        # 字段32: 涨跌幅%
        change_amount = fields[31]
        change_percent = fields[32]

        if not price or price == '':
            return None

        return {
            'name': name,
            'code': code_from_api,
            'price': price,
            'change_percent': change_percent,
            'change_amount': change_amount
        }

    except Exception as e:
        print(f"获取 {stock_code} 数据失败: {e}", file=sys.stderr)
        return None

def is_trading_time():
    """检查是否是交易时间和交易日"""
    now = datetime.now()
    weekday = now.weekday()  # 0-6，0是周一，6是周日

    # 周末不监控
    if weekday >= 5:
        return False

    hour = now.hour
    minute = now.minute

    # 只在交易时间内运行：9:30-15:00
    if hour < 9 or hour >= 15:
        return False

    # 交易时间内触发即可执行，cron 会控制频率
    return True

def main():
    if not is_trading_time():
        # 非交易时间，静默退出
        return

    # 股票列表（深圳：sz，上海：sh）
    stocks = [
        ('sz002812', '恩捷股份'),
        ('sz002709', '天赐材料'),
        ('sz300750', '宁德时代'),
        ('sh603110', '东方材料')
    ]

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    time_short = datetime.now().strftime("%H:%M")

    report = f"📊 股价监控推送 - {current_time}\n\n"

    for stock_code, name in stocks:
        data = get_stock_tencent(stock_code, name)

        if not data:
            report += f"📉 {name}（{stock_code[2:]}）数据获取失败\n"
            continue

        price = data['price']
        change_percent_str = data['change_percent']

        try:
            change_percent = float(change_percent_str)
        except ValueError:
            report += f"📉 {name}（{data['code']}）当前无交易数据\n"
            continue

        # 判断涨跌并显示对应emoji
        if change_percent > 0.00:
            emoji = "📈"
            trend = "上涨"
        elif change_percent < 0.00:
            emoji = "📉"
            trend = "下跌"
        else:
            emoji = "➡️"
            trend = "持平"

        report += f"{emoji} {name}（{data['code']}）当前{trend} {change_percent:.2f}%，价格 {price}\n"

    report += f"\n📡 更新时间：{time_short}"

    # 发送消息
    send_to_wecom(report)

if __name__ == "__main__":
    main()
