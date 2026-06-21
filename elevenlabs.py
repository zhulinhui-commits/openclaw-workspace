#!/usr/bin/env python3
"""
ElevenLabs 语音生成工具
"""
import requests
import os
import sys

API_KEY = "sk_fbdab5d4b6070f1267a59748589c9f3a6d5d5dc33950bc00"

def get_voices():
    """获取可用语音列表"""
    url = "https://api.elevenlabs.io/v1/voices"
    headers = {"xi-api-key": API_KEY}

    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json().get("voices", [])
    return []

def text_to_speech(text, voice_id="21m00Tcm4TlvDq8ikWAM", output_file="/tmp/speech.mp3"):
    """将文字转换为语音"""
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"

    headers = {
        "xi-api-key": API_KEY,
        "Content-Type": "application/json"
    }

    data = {
        "text": text,
        "model_id": "eleven_multilingual_v2",
        "voice_settings": {
            "stability": 0.5,
            "similarity_boost": 0.5
        }
    }

    try:
        response = requests.post(url, json=data, headers=headers)

        if response.status_code == 200:
            with open(output_file, 'wb') as f:
                f.write(response.content)
            return output_file, True
        else:
            return f"错误: {response.text}", False

    except Exception as e:
        return str(e), False

def main():
    if len(sys.argv) < 2:
        print("用法: python elevenlabs.py <文字> [输出文件]")
        print("\n示例:")
        print("  python elevenlabs.py '你好' /tmp/hello.mp3")
        print("  python elevenlabs.py 'This is a test'")
        sys.exit(1)

    text = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else "/tmp/speech.mp3"

    print(f"🎤 正在生成语音...")
    print(f"   文字: {text}")
    print(f"   输出: {output_file}\n")

    result, success = text_to_speech(text, output_file=output_file)

    if success:
        print(f"✅ 语音已生成: {result}")
        print(f"   文件大小: {os.path.getsize(result)} bytes")
    else:
        print(f"❌ 生成失败: {result}")

if __name__ == "__main__":
    main()
