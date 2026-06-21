#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成日本四大银行对比PPT"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor

# 创建PPT对象
prs = Presentation()
prs.slide_width = Inches(13.333)  # 16:9
prs.slide_height = Inches(7.5)

# 定义颜色主题
TITLE_COLOR = RGBColor(44, 62, 80)      # 深蓝灰
SUBTITLE_COLOR = RGBColor(52, 73, 94)   # 浅蓝灰
ACCENT_COLOR = RGBColor(52, 152, 219)    # 蓝色
PRO_COLOR = RGBColor(39, 174, 96)        # 绿色
CON_COLOR = RGBColor(231, 76, 60)        # 红色
TEXT_COLOR = RGBColor(44, 62, 80)        # 深灰
LIGHT_GRAY = RGBColor(236, 240, 241)     # 浅灰背景

def add_title_slide(title, subtitle):
    """添加标题页"""
    slide_layout = prs.slide_layouts[6]  # 空白布局
    slide = prs.slides.add_slide(slide_layout)

    # 标题
    title_box = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(11.333), Inches(1))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = title
    title_para.font.size = Pt(48)
    title_para.font.bold = True
    title_para.font.color.rgb = TITLE_COLOR
    title_para.alignment = PP_ALIGN.CENTER

    # 副标题
    if subtitle:
        subtitle_box = slide.shapes.add_textbox(Inches(1), Inches(3.7), Inches(11.333), Inches(0.8))
        subtitle_frame = subtitle_box.text_frame
        subtitle_para = subtitle_frame.paragraphs[0]
        subtitle_para.text = subtitle
        subtitle_para.font.size = Pt(24)
        subtitle_para.font.color.rgb = SUBTITLE_COLOR
        subtitle_para.alignment = PP_ALIGN.CENTER

def add_bank_summary_slide():
    """添加四大银行总览页"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # 标题
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.4), Inches(12.333), Inches(0.8))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "日本四大银行总览"
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = TITLE_COLOR

    # 四个银行卡片
    banks = [
        ("三菱日联 (MUFG)", "规模最大\n全球影响力强\n50个国家布局"),
        ("三井住友 (SMBC)", "用户体验最佳\n企业业务领先\n服务友好"),
        ("瑞穗 (Mizuho)", "金融科技领先\n三大商行之一\n信托业务强"),
        ("里索那 (Resona)", "APP体验最好\n快速服务\n本土优势")
    ]

    positions = [(0.5, 1.5), (3.5, 1.5), (6.5, 1.5), (9.5, 1.5)]
    for idx, (name, desc) in enumerate(banks):
        x, y = positions[idx]

        # 卡片背景
        card = slide.shapes.add_shape(
            1,  # 矩形
            Inches(x), Inches(y), Inches(2.8), Inches(4.5)
        )
        card.fill.solid()
        card.fill.fore_color.rgb = RGBColor(236, 240, 241)
        card.line.color.rgb = RGBColor(189, 195, 199)

        # 银行名称
        name_box = slide.shapes.add_textbox(Inches(x + 0.2), Inches(y + 0.3), Inches(2.4), Inches(0.6))
        name_frame = name_box.text_frame
        name_para = name_frame.paragraphs[0]
        name_para.text = name
        name_para.font.size = Pt(18)
        name_para.font.bold = True
        name_para.font.color.rgb = ACCENT_COLOR
        name_para.alignment = PP_ALIGN.CENTER

        # 描述
        desc_box = slide.shapes.add_textbox(Inches(x + 0.2), Inches(y + 1.1), Inches(2.4), Inches(3))
        desc_frame = desc_box.text_frame
        desc_frame.word_wrap = True
        desc_para = desc_frame.paragraphs[0]
        desc_para.text = desc
        desc_para.font.size = Pt(14)
        desc_para.font.color.rgb = TEXT_COLOR
        desc_para.alignment = PP_ALIGN.CENTER

def add_bank_detail_slide(bank_name, full_name, pros, cons, icon_color):
    """添加单个银行详情页"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # 标题
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.4), Inches(12.333), Inches(0.8))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = f"{bank_name} ({full_name})"
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = icon_color

    # 优点区域
    pros_title_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(6), Inches(0.5))
    pros_title_frame = pros_title_box.text_frame
    pros_title_para = pros_title_frame.paragraphs[0]
    pros_title_para.text = "✅ 优点"
    pros_title_para.font.size = Pt(24)
    pros_title_para.font.bold = True
    pros_title_para.font.color.rgb = PRO_COLOR

    pros_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.1), Inches(6), Inches(4.5))
    pros_frame = pros_box.text_frame
    pros_frame.word_wrap = True
    for i, pro in enumerate(pros):
        if i == 0:
            para = pros_frame.paragraphs[0]
        else:
            para = pros_frame.add_paragraph()
        para.text = f"• {pro}"
        para.font.size = Pt(16)
        para.font.color.rgb = TEXT_COLOR
        para.space_before = Pt(8)

    # 缺点区域
    cons_title_box = slide.shapes.add_textbox(Inches(6.8), Inches(1.5), Inches(6), Inches(0.5))
    cons_title_frame = cons_title_box.text_frame
    cons_title_para = cons_title_frame.paragraphs[0]
    cons_title_para.text = "❌ 缺点"
    cons_title_para.font.size = Pt(24)
    cons_title_para.font.bold = True
    cons_title_para.font.color.rgb = CON_COLOR

    cons_box = slide.shapes.add_textbox(Inches(6.8), Inches(2.1), Inches(6), Inches(4.5))
    cons_frame = cons_box.text_frame
    cons_frame.word_wrap = True
    for i, con in enumerate(cons):
        if i == 0:
            para = cons_frame.paragraphs[0]
        else:
            para = cons_frame.add_paragraph()
        para.text = f"• {con}"
        para.font.size = Pt(16)
        para.font.color.rgb = TEXT_COLOR
        para.space_before = Pt(8)

def add_comparison_slide():
    """添加对比总结页"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # 标题
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.333), Inches(0.8))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "快速对比总结"
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = TITLE_COLOR

    # 表格数据
    headers = ["银行", "最大优势", "最大劣势", "适合人群"]
    data = [
        ["MUFG", "全球网络、规模最大", "机构庞大、决策慢", "跨国企业、全球业务需求者"],
        ["SMBC", "用户体验好、企业业务强", "个人业务较少", "日本企业员工、重视服务体验者"],
        ["Mizuho", "金融科技领先、信托强", "国际业务相对弱", "注重科技创新、信托需求者"],
        ["Resona", "APP最好、服务快速", "语言支持有限、规模小", "在日长期居住、偏好数字化服务者"]
    ]

    # 添加表格
    table = slide.shapes.add_table(5, 4, Inches(0.8), Inches(1.3), Inches(11.7), Inches(5.5)).table

    # 设置表头
    for i, header in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = header
        cell.text_frame.paragraphs[0].font.bold = True
        cell.text_frame.paragraphs[0].font.size = Pt(16)
        cell.text_frame.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        cell.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        cell.fill.solid()
        cell.fill.fore_color.rgb = ACCENT_COLOR

    # 设置数据行
    for row_idx, row_data in enumerate(data):
        for col_idx, cell_data in enumerate(row_data):
            cell = table.rows[row_idx + 1].cells[col_idx]
            cell.text = cell_data
            cell.text_frame.paragraphs[0].font.size = Pt(12)
            cell.text_frame.paragraphs[0].font.color.rgb = TEXT_COLOR
            cell.text_frame.word_wrap = True
            if col_idx == 0:  # 银名列
                cell.text_frame.paragraphs[0].font.bold = True
                cell.text_frame.paragraphs[0].font.color.rgb = ACCENT_COLOR

# 创建PPT
add_title_slide("日本四大银行对比", "MUFG · SMBC · Mizuho · Resona")
add_bank_summary_slide()

# 三菱日联 (MUFG)
add_bank_detail_slide(
    "三菱日联",
    "MUFG",
    [
        "规模最大：日本最大的金融机构",
        "全球网络：50个国家布局",
        "综合服务：银行、信托、证券",
        "资产雄厚：资金实力强",
        "创新能力强"
    ],
    [
        "竞争压力大",
        "机构庞大，决策流程较长",
        "个人业务相对较弱"
    ],
    RGBColor(52, 152, 219)
)

# 三井住友 (SMBC)
add_bank_detail_slide(
    "三井住友",
    "SMBC",
    [
        "用户体验好：服务友好、流程简单",
        "企业业务优势突出",
        "金融创新能力强",
        "职业发展机会多",
        "财务表现稳定"
    ],
    [
        "个人客户服务较少",
        "法人业务历史较弱",
        "规模相对较小"
    ],
    RGBColor(46, 204, 113)
)

# 瑞穗 (Mizuho)
add_bank_detail_slide(
    "瑞穗",
    "Mizuho",
    [
        "日本三大商行之一",
        "金融科技领先",
        "综合金融服务广泛",
        "历史地位突出",
        "信托业务强"
    ],
    [
        "国内业务占比高",
        "盈利能力一般",
        "不良贷款问题"
    ],
    RGBColor(155, 89, 182)
)

# 里索那 (Resona)
add_bank_detail_slide(
    "里索那",
    "Resona",
    [
        "移动应用体验最好",
        "快速服务：当场发卡",
        "便捷支付功能齐全",
        "本土优势明显"
    ],
    [
        "规模相对较小",
        "语言支持有限",
        "国际业务弱",
        "历史财务问题"
    ],
    RGBColor(230, 126, 34)
)

add_comparison_slide()

# 保存PPT
prs.save('日本四大银行对比.pptx')
print("PPT已生成：日本四大银行对比.pptx")
