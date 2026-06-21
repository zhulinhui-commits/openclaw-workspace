#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
股票监控脚本 - 使用 Tushare 获取实时数据
"""

import json
import os
import subprocess
import sys
from datetime import datetime

# 添加 skill 脚本路径到 Python path
SKILL_PATH = '/Users/shu/.openclaw/workspace/skills/tushare'
if SKILL_PATH not in sys.path:
    sys.path.insert(0, SKILL_PATH)

# 配置
STOCKS = [
    {'code': '002812', 'name': '恩捷股份'},
    {'code': '002709', 'name': '天赐材料'},
    {'code': '300750', 'name': '宁德时代'},
    {'code': '603110', 'name': '东方材料'},
]

THRESHOLD = 3.0
DATA_DIR = '/Users/shu/.openclaw/workspace/data'
PREV_FILE = os.path.join(DATA_DIR, 'stock_prices.json')
ALERT_FILE = os.path.join(DATA_DIR, 'stock_alerts.log')
LAST_ALERT_FILE = os.path.join(DATA_DIR, 'stock_last_alert.json')

# 通知配置
WECOM_USER_ID = "13866766138"
WEIXIN_USER_ID = "o9cq806Pr0DaZQ7Kh_hIhw9SdOPM@im.wechat"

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

def get_stock_price_tushare(stock_code):
    """
    通过 Tushare 获取股票实时价格
    """
    try:
        script_path = '/Users/shu/.openclaw/workspace/skills/tushare/scripts/market.py'
        
        env = os.environ.copy()
        env['TUSHARE_TOKEN'] = '32839ffda55b1dc66290eee2409022ac74f8fcb05368e944e81f0d83'
        
        result = subprocess.run(
            ['python3', script_path, 'realtime', stock_code],
            capture_output=True,
            text=True,
            env=env,
            timeout=30
        )
        
        if result.returncode != 0:
            return None
        
        data = json.loads(result.stdout)
        
        if data and 'price' in data:
            pre_close = float(data.get('pre_close', 0))
            current = float(data.get('price', 0))
            change = current - pre_close
            change_percent = (change / pre_close * 100) if pre_close > 0 else 0
            
            return {
                'code': stock_code,
                'name': data.get('name', ''),
                'price': current,
                'pre_close': pre_close,
                'change': change,
                'change_percent': change_percent,
                'volume': int(data.get('volume', 0)),
                'high': float(data.get('high', 0)),
                'low': float(data.get('low', 0)),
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
        diff = (now - last_time).total_seconds() / 60  # 转换为分钟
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
            '--target', WEIXIN_USER_ID,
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

        # 获取实时股票数据
        data = get_stock_price_tushare(code)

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
            'pre_close': data['pre_close'],
            'change': data['change'],
            'change_percent': data['change_percent'],
            'volume': data['volume'],
            'high': data['high'],
            'low': data['low'],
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
