#!/usr/bin/env python3
"""
转换日期格式为企微智能表格要求的格式
"""

import pandas as pd
import json
import re

# 读取 Excel 文件
excel_file = "/Users/shu/.openclaw/media/inbound/日韩组销售日志---a9aac1af-54cf-4432-befa-2543feab16d6.xlsx"
df = pd.read_excel(excel_file, sheet_name="日韩组销售跟踪表")

# 去除 NaN 值
df = df.fillna("")

# 日期转换函数
def convert_date(date_str):
    """将 '2026年1月15日 09:33' 转换为 '2026-01-15 09:33:00'"""
    if not date_str or str(date_str) == "":
        return ""
    try:
        # 匹配中文日期格式
        pattern = r'(\d{4})年(\d{1,2})月(\d{1,2})日\s*(\d{1,2}):(\d{1,2})'
        match = re.search(pattern, str(date_str))
        if match:
            year = match.group(1)
            month = match.group(2).zfill(2)
            day = match.group(3).zfill(2)
            hour = match.group(4).zfill(2)
            minute = match.group(5).zfill(2)
            return f"{year}-{month}-{day} {hour}:{minute}:00"
    except:
        pass
    return str(date_str)

# 准备导入数据
records = []

for idx, row in df.iterrows():
    record = {
        "values": {
            "序号": [{"type": "text", "text": str(row["序号"]) if row["序号"] else ""}],
            "客户意向等级": [{"text": str(row["客户意向等级"]) if row["客户意向等级"] else ""}],
            "业务类别": [{"type": "text", "text": str(row["业务类别"]) if row["业务类别"] else ""}],
            "客户名称": [{"type": "text", "text": str(row["客户名称"]) if row["客户名称"] else ""}],
            "联系日期": convert_date(row["联系日期"]),
            "记录人": [{"type": "text", "text": str(row["记录人"]) if row["记录人"] else ""}],
            "拜访情况": [{"type": "text", "text": str(row["拜访情况"]) if row["拜访情况"] else ""}],
            "销售漏斗": [{"type": "text", "text": str(row["销售漏斗"]) if row["销售漏斗"] else ""}],
            "成交金额": float(row["成交金额"]) if row["成交金额"] and row["成交金额"] != "" else 0,
            "当日存在问题及解决记录": [{"type": "text", "text": str(row["当日存在问题及解决记录"]) if row["当日存在问题及解决记录"] else ""}],
            "备注": [{"type": "text", "text": str(row["备注"]) if row["备注"] else ""}]
        }
    }
    records.append(record)

# 保存到文件
output_file = "/Users/shu/.openclaw/smartsheet-import.json"
with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"成功转换 {len(records)} 条记录")
print(f"示例日期转换:")
for i, row in df.head(3).iterrows():
    print(f"  原格式: {row['联系日期']} -> 新格式: {convert_date(row['联系日期'])}")
