#!/usr/bin/env python3
"""
测试用户自定义语音
"""
import requests

API_KEY = "sk_fbdab5d4b6070f1267a59748589c9f3a6d5d5dc33950bc00"

def get_voices():
    """获取语音列表"""
    url = "https://api.elevenlabs.io/v1/voices"
    headers = {"xi-api-key": API_KEY}

    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json().get("voices", [])
    return []

print("🔍 检查用户自定义语音...\n")

voices = get_voices()

# 分类显示
library_voices = []
custom_voices = []

for voice in voices:
    if voice.get("category") == "generated" or voice.get("category") == "cloned":
        custom_voices.append(voice)
    else:
        library_voices.append(voice)

print(f"📚 库语音: {len(library_voices)} 个")
print(f"🎤 自定义语音: {len(custom_voices)} 个\n")

if custom_voices:
    print("✅ 可用的自定义语音:")
    for i, voice in enumerate(custom_voices, 1):
        name = voice.get("name", "未知")
        voice_id = voice.get("voice_id", "")
        print(f"{i}. {name} (ID: {voice_id})")
else:
    print("❌ 没有自定义语音")
    print("\n💡 解决方案:")
    print("1. 访问 https://elevenlabs.io")
    print("2. 创建或克隆一个语音")
    print("3. 或升级到付费计划以使用库语音")
