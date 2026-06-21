#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
股票监控脚本 - 涨跌幅超过3%时通知
"""

import json
import os
import subprocess
from datetime import datetime

# 配置
STOCKS = [
    {'code': '002812', 'name': '恩捷股份', 'exchange': 'SHE'},
    {'code': '002709', 'name': '天赐材料', 'exchange': 'SHE'},
    {'code': '300750', 'name': '宁德时代', 'exchange': 'SHE'},
]

THRESHOLD = 3.0
DATA_DIR = '/Users/shu/.openclaw/workspace/data'
PREV_FILE = os.path.join(DATA_DIR, 'stock_prices.json')
ALERT_FILE = os.path.join(DATA_DIR, 'stock_alerts.log')
LAST_ALERT_FILE = os.path.join(DATA_DIR, 'stock_last_alert.json')

# 通知配置
WECOM_USER_ID = "13866766138"
WEIXIN_ACCOUNT_ID = "202b52e3768a-im-bot"

# QVeris API 配置
QVERIS_API_KEY = "sk-B-kNn9G2Wmd-RKZ-gtq-YwNRXovtX-c5iUVFDXRu-L8"
QVERIS_TOOL = "/Users/shu/.openclaw/skills/qveris-official/scripts/qveris_tool.mjs"
DISCOVERY_ID = "107045e0-5134-4780-93a3-49ae8f03544d"

# 确保目录存在
os.makedirs(DATA_DIR, exist_ok=True)

def load_previous_prices():
    """加载之前的股票价格"""
    try:
        with open(PREV_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return {}

def save_previous_prices(prices):
    """保存当前股票价格"""
    with open(PREV_FILE, 'w', encoding='utf-8') as f:
        json.dump(prices, f, ensure_ascii=False, indent=2)

def load_last_alerts():
    """加载上次发送提醒的时间"""
    try:
        with open(LAST_ALERT_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return {}

def save_last_alert(alerts):
    """保存最后提醒时间"""
    with open(LAST_ALERT_FILE, 'w', encoding='utf-8') as f:
        json.dump(alerts, f, ensure_ascii=False, indent=2)

def get_stock_price(stock_code, exchange='SHE'):
    """通过 QVeris 获取股票价格"""
    try:
        ticker = f"{stock_code}.{exchange}"
        cmd = [
            'node', QVERIS_TOOL, 'call',
            'eodhd.live_prices.retrieve.v1.178541d4',
            '--discovery-id', DISCOVERY_ID,
            '--params', json.dumps({'ticker': ticker}),
            '--json'
        ]
        
        env = os.environ.copy()
        env['QVERIS_API_KEY'] = QVERIS_API_KEY
        
        result = subprocess.run(
            cmd, 
            capture_output=True, 
            text=True, 
            env=env,
            timeout=30
        )
        
        if result.returncode != 0:
            print(f"  - {stock_code}: API调用失败 - {result.stderr}")
            return None
        
        data = json.loads(result.stdout)
        
        # QVeris API 返回格式：{"result": {"status_code": 200, "data": "..."}}
        if 'result' in data:
            actual_data = data['result']
        else:
            actual_data = data
        
        if actual_data.get('status_code') == 200 and actual_data.get('data'):
            # 解析CSV格式数据
            csv_data = actual_data['data'].strip()
            lines = csv_data.split('\n')
            
            if len(lines) > 1:
                values = lines[1].split(',')
                # CSV格式：code,timestamp,gmtoffset,open,high,low,close,volume,previousClose,change,change_p
                return {
                    'code': stock_code,
                    'ticker': ticker,
                    'price': float(values[6]),  # close (索引6)
                    'change': float(values[9]),  # change (索引9)
                    'change_percent': float(values[10]),  # change_p (索引10)
                    'volume': int(values[7]),  # volume (索引7)
                    'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
        
        return None
        
    except Exception as e:
        print(f"  - {stock_code}: 错误 - {str(e)}")
        return None

def check_alert_cooldown(stock_code):
    """检查是否在冷却期内（避免频繁发送提醒）"""
    last_alerts = load_last_alerts()
    if stock_code in last_alerts:
        last_time = datetime.fromisoformat(last_alerts[stock_code])
        now = datetime.now()
        diff = (now - last_time).total_seconds() / 60
        return diff < 30  # 30分钟冷却期
    return False

def log_alert(message):
    """记录提醒日志"""
    with open(ALERT_FILE, 'a', encoding='utf-8') as f:
        f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {message}\n")

def notify_via_wecom(message):
    """通过企业微信发送通知"""
    try:
        cmd = [
            'openclaw', 'message', 'send',
            '--channel', 'wecom',
            '--target', WECOM_USER_ID,
            '--message', message
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            log_alert(f"[企业微信] {message}")
            print(f"[企业微信] {message}")
            return True
        else:
            log_alert(f"[企业微信失败] {result.stderr}")
            return False
    except Exception as e:
        log_alert(f"[企业微信异常] {str(e)}")
        return False

def notify_via_weixin(message):
    """通过微信发送通知"""
    try:
        cmd = [
            'openclaw', 'message', 'send',
            '--channel', 'openclaw-weixin',
            '--target', WEIXIN_ACCOUNT_ID,
            '--message', message
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            log_alert(f"[微信] {message}")
            print(f"[微信] {message}")
            return True
        else:
            log_alert(f"[微信失败] {result.stderr}")
            return False
    except Exception as e:
        log_alert(f"[微信异常] {str(e)}")
        return False

def main():
    """主函数"""
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 开始检查股票...")

    alerts = []
    prev_prices = load_previous_prices()
    last_alerts = load_last_alerts()

    for stock in STOCKS:
        code = stock['code']
        name = stock['name']
        exchange = stock['exchange']

        # 获取实时股票数据
        data = get_stock_price(code, exchange)

        if not data:
            print(f"  - {name} ({code}): 数据获取失败")
            continue

        # 显示当前价格
        print(f"  - {name} ({code}): {data['price']:.2f} ({data['change_percent']:+.2f}%)")

        # 检查涨跌幅
        if abs(data['change_percent']) >= THRESHOLD:
            # 检查冷却期
            if check_alert_cooldown(code):
                print(f"  - {name} ({code}): 涨跌幅{data['change_percent']:+.2f}%，但在冷却期内，不重复发送")
                continue

            direction = '📈 上涨' if data['change_percent'] > 0 else '📉 下跌'
            message = f"{direction}！{name}（{code}）当前涨跌幅 {data['change_percent']:+.2f}%，价格 {data['price']:.2f}"

            alerts.append(message)
            log_alert(message)

            # 更新最后提醒时间
            last_alerts[code] = datetime.now().isoformat()

        # 保存当前价格
        prev_prices[code] = {
            'price': data['price'],
            'change': data['change'],
            'change_percent': data['change_percent'],
            'volume': data['volume'],
            'update_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }

    # 保存数据
    save_previous_prices(prev_prices)
    save_last_alert(last_alerts)

    # 发送提醒
    if alerts:
        print(f"\n⚠️ 发现 {len(alerts)} 个需要通知的股票：")
        for alert in alerts:
            print(f"  - {alert}")
            notify_via_wecom(alert)
            notify_via_weixin(alert)
    else:
        print("✓ 所有股票涨跌幅均在阈值内")

    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 检查完成\n")

if __name__ == '__main__':
    main()
