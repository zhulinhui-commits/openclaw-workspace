#!/bin/bash

# 股票监控脚本 - 简化版
# 监控4支股票：恩捷股份(002812)、天赐材料(002709)、宁德时代(300750)、东方材料(603110)
# 推送时间：每个小时的半点（10:30, 11:30, 13:30, 14:30）
# 工作日：周一至周五

cd /Users/shu/.openclaw/workspace

# 获取当前时间信息
HOUR=$(date +%H)
MINUTE=$(date +%M)
WEEKDAY=$(date +%u)  # 1-7，1是周一，7是周日

# 检查是否是工作日（周一到周五）
if [ $WEEKDAY -gt 5 ]; then
    exit 0
fi

# 检查是否在交易时间内（9:30-15:00）
if [ $HOUR -lt 9 ] || [ $HOUR -ge 15 ]; then
    exit 0
fi

# 检查是否是半点（30分）
if [ "$MINUTE" != "30" ]; then
    exit 0
fi

# 获取股票数据函数
get_stock() {
    local code=$1
    local name=$2
    local url="http://hq.sinajs.cn/list=${code}"

    # 使用curl获取数据，设置超时
    local data=$(curl -s --max-time 5 "$url" 2>/dev/null)

    # 提取数据
    if echo "$data" | grep -q '="'; then
        local content=$(echo "$data" | sed -n 's/.*="\([^"]*\)".*/\1/p')
        local price=$(echo "$content" | cut -d',' -f2)
        local change_percent=$(echo "$content" | cut -d',' -f4)

        if [ -n "$price" ] && [ "$price" != "0.000" ]; then
            # 判断涨跌
            local change_float=$(echo "$change_percent" | awk '{printf "%f", $0}')
            local emoji="➡️"
            local trend="持平"

            if (( $(echo "$change_float > 0.00" | bc -l) )); then
                emoji="📈"
                trend="上涨"
            elif (( $(echo "$change_float < 0.00" | bc -l) )); then
                emoji="📉"
                trend="下跌"
            fi

            echo "${emoji} ${name}（${code:2}）当前${trend} ${change_percent}%，价格 ${price}"
        else
            echo "📉 ${name}（${code:2}）当前无交易数据"
        fi
    else
        echo "📉 ${name}（${code:2}）数据获取失败"
    fi
}

# 构建报告
CURRENT_TIME=$(date "+%Y-%m-%d %H:%M:%S")
TIME_SHORT=$(date +%H:%M)

REPORT="📊 股价监控推送 - ${CURRENT_TIME}\n\n"
REPORT+="$(get_stock "sz002812" "恩捷股份")\n"
REPORT+="$(get_stock "sz002709" "天赐材料")\n"
REPORT+="$(get_stock "sz300750" "宁德时代")\n"
REPORT+="$(get_stock "sh603110" "东方材料")\n"
REPORT+="\n📡 更新时间：${TIME_SHORT}"

# 输出报告（将被发送到企业微信）
echo -e "$REPORT"
