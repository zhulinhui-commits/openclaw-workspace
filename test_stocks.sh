#!/bin/bash

cd /Users/shu/.openclaw/workspace

# 获取股票数据函数
get_stock() {
    local code=$1
    local name=$2
    local url="http://hq.sinajs.cn/list=${code}"

    echo "正在获取 $name ($code)..." >&2

    # 使用curl获取数据，设置超时
    local data=$(curl -s --max-time 5 "$url" 2>/dev/null)

    echo "原始数据: $data" >&2

    # 提取数据
    if echo "$data" | grep -q '="'; then
        local content=$(echo "$data" | sed -n 's/.*="\([^"]*\)".*/\1/p')
        echo "提取内容: $content" >&2

        local price=$(echo "$content" | cut -d',' -f2)
        local change_percent=$(echo "$content" | cut -d',' -f4)

        echo "价格: $price, 涨跌幅: $change_percent" >&2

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

# 测试获取股票数据
echo "开始测试股票数据获取..."
get_stock "sz002812" "恩捷股份"
echo ""
get_stock "sz002709" "天赐材料"
echo ""
get_stock "sz300750" "宁德时代"
echo ""
get_stock "sh603110" "东方材料"
