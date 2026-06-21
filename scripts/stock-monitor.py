#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
股票监控脚本 - 监控涨跌幅并通知
"""

import json
import sys
from datetime import datetime

# 监控的股票列表
STOCKS = [
    {'code': '002812', 'name': '恩捷股份', 'exchange': 'SZ'},
    {'code': '002709', 'name': '天赐材料', 'exchange': 'SZ'},
    {'code': '300750', 'name': '宁德时代', 'exchange': 'SZ'},
]

# 涨跌阈值（百分比）
THRESHOLD = 3.0

def get_stock_price(stock_code, exchange='SZ'):
    """
    获取股票价格（需要接入实际的数据API）
    这里是示例，需要替换为真实的API调用
    """
    # TODO: 接入真实的股票数据API
    # 可以考虑使用：
    # - 新浪财经API
    # - 网易财经API
    # - 东方财富API
    # - 第三方金融数据服务

    # 示例：模拟数据
    return {
        'code': stock_code,
        'price': 0.00,
        'change_percent': 0.00,
        'timestamp': datetime.now().isoformat()
    }

def check_stocks():
    """
    检查所有股票的涨跌幅
    """
    alerts = []

    for stock in STOCKS:
        data = get_stock_price(stock['code'], stock['exchange'])
        change = data['change_percent']

        if abs(change) >= THRESHOLD:
            direction = '上涨' if change > 0 else '下跌'
            alert = {
                'stock': stock['name'],
                'code': stock['code'],
                'price': data['price'],
                'change_percent': f"{change:+.2f}%",
                'message': f"⚠️ {stock['name']}（{stock['code']}）{direction}{abs(change):.2f}%，当前价格：{data['price']}"
            }
            alerts.append(alert)

    return alerts

def notify_via_wecom(alerts):
    """
    通过企业微信发送通知
    """
    # TODO: 调用企业微信API发送消息
    # 需要配置企业微信的webhook或API
    pass

def notify_via_weixin(alerts):
    """
    通过微信发送通知
    """
    # TODO: 调用微信插件发送消息
    # 需要确认微信插件是否已配置成功
    pass

if __name__ == '__main__':
    alerts = check_stocks()

    if alerts:
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 发现 {len(alerts)} 个需要通知的股票：")
        for alert in alerts:
            print(f"  - {alert['message']}")

        # 发送通知
        notify_via_wecom(alerts)
        notify_via_weixin(alerts)
    else:
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 所有股票涨跌幅均在阈值内")
