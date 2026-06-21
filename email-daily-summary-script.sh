#!/bin/bash
# iCloud 邮件每日摘要脚本
# 每天 7:00 执行，通过 OpenClaw 发送给用户

DATE=$(date +%Y-%m-%d)
TIME=$(date +%H:%M:%S)
CONFIG_FILE="$HOME/.openclaw/.email-config.sh"
SCRIPT_DIR="$HOME/.openclaw/workspace"
PYTHON_SCRIPT="$SCRIPT_DIR/get-icloud-email-summary.py"
OUTPUT_FILE="$HOME/.openclaw/email-summary.txt"
LOG_FILE="$HOME/.openclaw/email-summary.log"

{
echo "=========================================="
echo "📧 iCloud 邮件日报生成中..."
echo "日期: $DATE $TIME"
echo "=========================================="

# 加载邮箱配置
if [ -f "$CONFIG_FILE" ]; then
    source "$CONFIG_FILE"
else
    echo "❌ 配置文件不存在: $CONFIG_FILE"
    exit 1
fi

# 执行 Python 脚本获取邮件
cd "$SCRIPT_DIR"
python3 "$PYTHON_SCRIPT" > "$OUTPUT_FILE" 2>&1

if [ $? -eq 0 ]; then
    echo "✅ 邮件摘要生成成功"
    cat "$OUTPUT_FILE"

    # 读取摘要内容
    SUMMARY=$(cat "$OUTPUT_FILE")

    # 尝试发送到用户的直接聊天
    # 使用会话键 telegram:direct:7413057601
    if [ -n "$SUMMARY" ]; then
        echo ""
        echo "📤 正在发送邮件摘要到 Telegram..."

        # 尝试通过 openclaw message send 发送
        # 这需要用户有一个活跃的 Telegram 直接聊天
        if command -v openclaw >/dev/null 2>&1; then
            # 尝试发送（如果目标不可用会失败但不影响脚本）
            openclaw message send --channel telegram --target 7413057601 --message "$SUMMARY" >> "$LOG_FILE" 2>&1 || echo "⚠️ 无法发送到 Telegram（目标可能不可用）"
        else
            echo "⚠️ openclaw CLI 不可用"
        fi
    fi
else
    echo "❌ 邮件摘要生成失败"
fi

echo ""
echo "=========================================="
echo "✅ 脚本执行完成"
echo "=========================================="

} >> "$LOG_FILE" 2>&1
