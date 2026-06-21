#!/usr/bin/env python3
"""
汇率监控脚本
监控汇率：USD/JPY, USD/CNY, JPY/CNY, KRW/CNY
发送通知到企业微信和微信
"""

import requests
import json
from datetime import datetime

# 使用免费的汇率API
API_URL = "https://api.exchangerate-api.com/v4/latest/"

def get_exchange_rate(base_currency, target_currency):
    """获取汇率"""
    try:
        response = requests.get(f"{API_URL}{base_currency}", timeout=10)
        response.raise_for_status()
        data = response.json()
        rate = data['rates'].get(target_currency)

        if rate is None:
            return None, f"无法获取 {base_currency}/{target_currency} 汇率"

        return rate, None
    except Exception as e:
        return None, str(e)

# 通知配置
WECOM_USER_ID = "13866766138"
WEIXIN_USER_ID = "o9cq806Pr0DaZQ7Kh_hIhw9SdOPM@im.wechat"

def send_to_wecom(title, content):
    """发送到企业微信"""
    try:
        import subprocess
        message = f"{title}\n\n{content}"
        cmd = [
            'openclaw', 'message', 'send',
            '--channel', 'wecom',
            '--target', WECOM_USER_ID,
            '--message', message
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            print("[企业微信] 汇率报告已发送")
            return True
        else:
            print(f"[企业微信失败] {result.stderr}")
            return False
    except Exception as e:
        print(f"[企业微信异常] {str(e)}")
        return False

def send_to_wechat(title, content):
    """发送到微信"""
    try:
        import subprocess
        message = f"{title}\n\n{content}"
        cmd = [
            'openclaw', 'message', 'send',
            '--channel', 'openclaw-weixin',
            '--target', WEIXIN_USER_ID,
            '--message', message
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)

        if result.returncode == 0:
            print("[微信] 汇率报告已发送")
            return True
        else:
            print(f"[微信失败] {result.stderr}")
            return False
    except Exception as e:
        print(f"[微信异常] {str(e)}")
        return False

def format_exchange_rate(base, target, rate, emoji="💱"):
    """格式化汇率信息"""
    return f"{emoji} {base}/{target}: {rate:.4f}"

def main():
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    print(f"[{timestamp}] 开始监控汇率...")

    # 获取汇率
    pairs = [
        ("USD", "JPY", "💵"),
        ("USD", "CNY", "💴"),
        ("JPY", "CNY", "🔴"),
        ("KRW", "CNY", "🇰🇷")
    ]

    rates = []
    errors = []

    for base, target, emoji in pairs:
        rate, error = get_exchange_rate(base, target)
        if error:
            errors.append(f"❌ {base}/{target}: {error}")
        else:
            rates.append(format_exchange_rate(base, target, rate, emoji))

    # 格式化输出
    title = "💱 汇率监控报告"

    if rates:
        content = "\n".join(rates)
    else:
        content = "未能获取任何汇率数据"

    if errors:
        content += f"\n\n⚠️ 错误:\n" + "\n".join(errors)

    content += f"\n\n📡 更新时间：{datetime.now().strftime('%H:%M')}"

    # 打印到控制台
    print(f"\n{'='*50}")
    print(title)
    print(content)
    print(f"{'='*50}\n")

    # 发送通知
    try:
        send_to_wecom(title, content)
        print("[企业微信] 汇率报告已发送")
    except Exception as e:
        print(f"[企业微信] 发送失败: {e}")

    try:
        send_to_wechat(title, content)
        print("[微信] 汇率报告已发送")
    except Exception as e:
        print(f"[微信] 发送失败: {e}")

    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 监控完成")

if __name__ == "__main__":
    main()
