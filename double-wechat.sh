#!/bin/bash
# 双开微信脚本（使用独立副本，避免安全提示）

# 打开微信 1
open /Applications/WeChat.app

# 等待 1 秒后打开微信 2
sleep 1
open ~/Applications/WeChat2.app

echo "✅ 已双开微信（WeChat + WeChat2）"
