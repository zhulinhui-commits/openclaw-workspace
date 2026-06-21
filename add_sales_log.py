#!/usr/bin/env python3
"""
快捷添加销售记录到 Excel
"""

import pandas as pd
from datetime import datetime
import re

# 文件路径
excel_file = "/Users/shu/.openclaw/media/inbound/日韩组销售日志---a9aac1af-54cf-4432-befa-2543feab16d6.xlsx"

def parse_input(text):
    """
    解析用户输入，提取字段信息

    支持格式：
    客户：KUKDONG
    等级：A
    类别：ISO-TANK
    """
    params = {}

    # 字段映射
    field_map = {
        '客户': 'customer',
        '客户名称': 'customer',
        '等级': 'level',
        '意向等级': 'level',
        '类别': 'category',
        '业务类别': 'category',
        '拜访': 'visit',
        '拜访情况': 'visit',
        '漏斗': 'funnel',
        '销售漏斗': 'funnel',
        '问题': 'issue',
        '存在问题': 'issue',
        '金额': 'amount',
        '成交金额': 'amount',
        '备注': 'notes',
        '说明': 'notes'
    }

    # 按行解析
    lines = text.replace('，', '\n').split('\n')
    for line in lines:
        line = line.strip()
        if not line or line.startswith('#'):
            continue

        # 查找冒号分隔的键值对
        if '：' in line:
            parts = line.split('：', 1)
            if len(parts) == 2:
                key = parts[0].strip()
                value = parts[1].strip()

                # 映射到标准字段名
                if key in field_map:
                    params[field_map[key]] = value

    return params

def add_record(customer, level=None, category=None, recorder=None, visit=None, funnel=None, issue=None, amount=None, notes=None):
    """添加记录到 Excel"""
    # 读取 Excel
    df = pd.read_excel(excel_file, sheet_name="日韩组销售跟踪表")

    # 生成新的序号
    if df.empty:
        new_id = 1
    else:
        new_id = int(df["序号"].max()) + 1

    # 格式化日期（今天）
    date_str = datetime.now().strftime("%Y年%m月%d日 %H:%M")

    # 处理金额
    if amount:
        try:
            amount = float(amount)
        except:
            amount = ""
    else:
        amount = ""

    # 创建新记录
    new_row = {
        "序号": new_id,
        "客户意向等级": level or "",
        "业务类别": category or "",
        "客户名称": customer or "",
        "联系日期": date_str,
        "记录人": recorder or "朱林辉",
        "拜访情况": visit or "",
        "销售漏斗": funnel or "",
        "成交金额": amount,
        "当日存在问题及解决记录": issue or "",
        "备注": notes or "",
        "结束时间": "",
        "公式": customer or ""
    }

    # 添加到 DataFrame
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)

    # 保存到 Excel
    with pd.ExcelWriter(excel_file, mode='a', if_sheet_exists='replace', engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name="日韩组销售跟踪表", index=False)

    print(f"✅ 已添加记录 #{new_id}")
    print(f"   客户：{customer}")
    print(f"   等级：{level}")
    print(f"   类别：{category}")
    print(f"   拜访：{visit}")
    print(f"   漏斗：{funnel}")
    if issue:
        print(f"   问题：{issue}")
    if notes:
        print(f"   备注：{notes}")
    return True

if __name__ == "__main__":
    import sys

    # 读取输入
    if len(sys.argv) > 1:
        input_text = ' '.join(sys.argv[1:])
    else:
        input_text = ""

    params = parse_input(input_text)

    if params.get('customer'):
        add_record(
            customer=params['customer'],
            level=params.get('level'),
            category=params.get('category'),
            recorder=params.get('recorder'),
            visit=params.get('visit'),
            funnel=params.get('funnel'),
            issue=params.get('issue'),
            amount=params.get('amount'),
            notes=params.get('notes')
        )
    else:
        print("❌ 未找到客户信息")
        print("\n使用格式:")
        print("客户：KUKDONG")
        print("等级：A")
        print("类别：ISO-TANK")
        print("拜访：方案确认")
        print("漏斗：商务谈判")
        print("问题：付款条件待确认")
        print("备注：客户意向100台")
