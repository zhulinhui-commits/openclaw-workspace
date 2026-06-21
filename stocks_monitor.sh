#!/bin/bash

# 股票监控脚本
# 监控4支股票：恩捷股份(002812)、天赐材料(002709)、宁德时代(300750)、东方材料(603110)
# 推送时间：每个小时的半点（10:30, 11:30, 13:30, 14:30）
# 工作日：周一至周五

cd /Users/shu/.openclaw/workspace

# 检查是否是工作日（周一到周五）
DAY_OF_WEEK=$(date +%u)
if [ $DAY_OF_WEEK -gt 5 ]; then
    echo "周末，跳过股票监控"
    exit 0
fi

# 检查当前时间是否在交易时间内
CURRENT_HOUR=$(date +%H)
if [ $CURRENT_HOUR -lt 10 ] || [ $CURRENT_HOUR -ge 15 ]; then
    echo "非交易时间，跳过股票监控"
    exit 0
fi

# 当前时间
CURRENT_TIME=$(date "+%Y-%m-%d %H:%M:%S")

# 获取股票数据（使用东方财富API）
echo "📊 股价监控推送 - $CURRENT_TIME" > /tmp/stock_report.txt
echo "" >> /tmp/stock_report.txt

# 股票列表（深圳：sz，上海：sh）
stocks=("sz002812:恩捷股份" "sz002709:天赐材料" "sz300750:宁德时代" "sh603110:东方材料")

for stock in "${stocks[@]}"; do
    IFS=':' read -r full_code name <<< "$stock"

    # 获取股票数据（使用新浪财经API）
    # 返回格式：股票代码,名称,当前价,涨跌额,涨跌幅,最低,最高,开盘,昨收
    data=$(curl -s "http://hq.sinajs.cn/list=$full_code" 2>/dev/null)

    if [ -z "$data" ]; then
        echo "📉 $name（$full_code）数据获取失败" >> /tmp/stock_report.txt
        continue
    fi

    # 提取数据
    stock_data=$(echo "$data" | grep -oP '(?<=").*?(?=")' | tail -1)

    if [ -z "$stock_data" ]; then
        echo "📉 $name（$full_code）当前无交易数据" >> /tmp/stock_report.txt
        continue
    fi

    # 解析CSV数据
    IFS=',' read -r code_name price change change_percent low high open prev_close <<< "$stock_data"

    if [ -z "$price" ] || [ "$price" = "0.000" ]; then
        echo "📉 $name（$full_code）当前无交易数据" >> /tmp/stock_report.txt
        continue
    fi

    # 判断涨跌并显示对应emoji
    if (( $(echo "$change_percent > 0.00" | bc -l) )); then
        emoji="📈"
        trend="上涨"
    elif (( $(echo "$change_percent < 0.00" | bc -l) )); then
        emoji="📉"
        trend="下跌"
    else
        emoji="➡️"
        trend="持平"
    fi

    echo "$emoji $name（${full_code:2}）当前${trend} ${change_percent}%，价格 $price" >> /tmp/stock_report.txt
done

echo "" >> /tmp/stock_report.txt
echo "📡 更新时间：$(date +%H:%M)" >> /tmp/stock_report.txt

# 输出报告
cat /tmp/stock_report.txt
