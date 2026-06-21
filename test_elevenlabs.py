#!/usr/bin/env python3
"""
测试 ElevenLabs API 连接
"""
import requests

API_KEY = "sk_fbdab5d4b6070f1267a59748589c9f3a6d5d5dc33950bc00"

# 测试获取语音列表
url = "https://api.elevenlabs.io/v1/voices"
headers = {
    "xi-api-key": API_KEY,
    "Content-Type": "application/json"
}

print("🔍 测试 ElevenLabs API 连接...\n")

try:
    response = requests.get(url, headers=headers, timeout=10)

    print(f"状态码: {response.status_code}\n")

    if response.status_code == 200:
        data = response.json()
        voices = data.get("voices", [])

        print(f"✅ 连接成功！找到 {len(voices)} 个语音\n")

        # 显示前 5 个语音
        print("可用的语音:")
        for i, voice in enumerate(voices[:5], 1):
            name = voice.get("name", "未知")
            labels = voice.get("labels", {})
            gender = labels.get("gender", "未知")
            accent = labels.get("accent", "未知")

            print(f"{i}. {name} ({gender}, {accent})")

        if len(voices) > 5:
            print(f"\n...还有 {len(voices) - 5} 个语音")

    else:
        print(f"❌ 请求失败: {response.text}")

except requests.exceptions.Timeout:
    print("❌ 连接超时")
except Exception as e:
    print(f"❌ 错误: {e}")
