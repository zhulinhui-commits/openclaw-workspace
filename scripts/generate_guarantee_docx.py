#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成三方担保协议Word文档
"""

from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

def create_guarantee_agreement():
    doc = Document()

    # 设置默认字体（中文使用宋体）
    doc.styles['Normal'].font.name = '宋体'
    doc.styles['Normal']._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    doc.styles['Normal'].font.size = Pt(12)

    # 标题
    title = doc.add_heading('三方担保协议', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # 三方信息
    p = doc.add_paragraph()
    p.add_run('甲方（债权人）：').bold = True
    p.add_run('君正')

    p = doc.add_paragraph()
    p.add_run('乙方（债务人）：').bold = True
    p.add_run('GEO')

    p = doc.add_paragraph()
    p.add_run('丙方（担保人）：').bold = True
    p.add_run('天星科技')

    doc.add_paragraph()  # 空行

    # 前言
    doc.add_paragraph(
        '为确保甲方与乙方于 ____ 年 __ 月 __ 日签订的《ISO tank租赁合同》'
        '（以下称主合同，合同编号：_________）内各项条款的全面履行，'
        '丙方应乙方的要求，自愿为乙方担保与甲方所发生的债权债务的一切法律责任。'
        '经三方友好协商，就上述担保相关事宜达成一致意见，并签署本担保协议。'
    )

    # 一、担保条件
    doc.add_heading('一、担保条件', level=1)

    doc.add_paragraph('1. 担保责任：丙方（担保人）为确保乙方（债务人）正当履行与甲方（债权人）'
                     '在ISO tank租赁合同项下的所有义务，丙方自愿以其所有权并有处分权的全部财产'
                     '担保给甲方（债权人），作为乙方（债务人）履行主合同项下所有租赁费用的担保。')

    doc.add_paragraph('2. 担保性质：丙方（担保人）保证：所担保的自有财产满足担保条件，并同意受本'
                     '担保协议约束，且已知道所承担的担保为连带责任担保，包括但不限于其它潜在的担保风险。')

    doc.add_paragraph('3. 担保范围：为主合同项下乙方（债务人）应履行与甲方之间发生的所有债务及甲方'
                     '（债权人）实现债权的所有费用（包括诉讼费和律师费），包括但不限于：')

    p = doc.add_paragraph('  - 租赁费本金', style='List Bullet')
    p = doc.add_paragraph('  - 逾期付款利息及违约金', style='List Bullet')
    p = doc.add_paragraph('  - ISO tank的损坏赔偿费用', style='List Bullet')
    p = doc.add_paragraph('  - 因无法履行合同而产生的其他费用', style='List Bullet')

    doc.add_paragraph('4. 追偿顺序：若乙方（债务人）未按照主合同约定履行其租赁及付款义务时，'
                     '甲方（债权人）应优先向乙方（债务人）追偿损失。当乙方（债务人）无法履行或拒绝'
                     '履行其义务时，甲方（债权人）有权直接要求丙方（担保人）承担担保责任。')

    # 二、担保人义务
    doc.add_heading('二、担保人义务', level=1)

    doc.add_paragraph('1. 资料真实性：丙方（担保人）承诺在担保期间向甲方提供的担保资料、文件及其它'
                     '相关凭证等均真实、完整、有效，包括签字、盖章均合法有效。否则，甲方有权单方面'
                     '解除合同，因此给甲方造成一切损失，均由丙方承担全部责任。')

    doc.add_paragraph('2. 担保能力变更通知：担保人在担保期间发生的任何形式的产权变更、经营方式改变、'
                     '经营业绩下滑以及担保能力下降等任何情况导致担保能力不足的，均应及时通知甲方。'
                     '否则，一经发现，甲方有权单方面解除合同，因此给甲方造成的一切潜在损失由乙方和'
                     '丙方承担全部赔偿责任，且甲方有权保留对乙方和丙方追究相关法律责任的权力，且'
                     '丙方不因上述任何变动而免除其担保责任。')

    doc.add_paragraph('3. 担保物瑕疵告知：丙方（担保人）因隐瞒担保物存在共有、争议、被查封、已担保或'
                     '者已出租、转让等情况，而给甲方（债权人）造成损失的，应当向甲方（债权人）承担'
                     '全部赔偿责任。')

    doc.add_paragraph('4. 信用担保资料提供：在乙方（债务人）正常履行主合同项下各项义务（包括但不限'
                     '于按时支付租赁费用、妥善保管和使用ISO tank等）的情况下，丙方（担保人）每年仅需'
                     '向甲方（债权人）提供一次信用担保所需的资料（包括但不限于财务报表、征信报告等），'
                     '具体提供时间和内容由甲方提前书面通知。乙方正常履约的认定标准以主合同约定及甲方'
                     '书面确认为准。')

    # 三、担保期限
    doc.add_heading('三、担保期限', level=1)

    doc.add_paragraph(
        '本担保协议的担保期限与主合同《ISO tank租赁合同》的租赁期限一致，'
        '即自 ____ 年 __ 月 __ 日起至 ____ 年 __ 月 __ 日止（共计7年）。'
        '若乙方在租赁期内出现违约行为，本担保责任直至乙方完全清偿全部债务之日止。'
    )

    # 四、担保协议争议解决方式
    doc.add_heading('四、担保协议争议解决方式', level=1)

    doc.add_paragraph(
        '本协议在履行过程中发生的争议，由当事人协商解决；协商不成的，'
        '依法向甲方所在地申请仲裁，且为终裁。'
    )

    # 五、生效、变更、解除、终止
    doc.add_heading('五、生效、变更、解除、终止', level=1)

    doc.add_paragraph('1. 在签订本协议前，协议各方已完全理解并接受本协议的内容，'
                     '在本协议项下全部意思表示均真实有效。协议自各方当事人签字（盖章）后即生效。')

    doc.add_paragraph('2. 本协议随甲方（债权人）与乙方（债务人）原签订的合同终止日期，'
                     '结合乙方结算全部租赁费用及其他应付费用完毕后，本协议即终止。')

    doc.add_paragraph('3. 若因甲方（债权人）的原因主动放弃或单方解除与乙方（债务人）的主合同，'
                     '自甲方作出相关决定之日起，丙方（担保人）的担保责任自动解除，丙方不再承担任何'
                     '担保责任。甲方应在作出上述决定之日起7个工作日内书面通知丙方。')

    doc.add_paragraph('4. 本协议如需要变更或解除，应由协议各方共同协商达成书面协议后，方可执行。')

    # 六、保密条款
    doc.add_heading('六、保密条款', level=1)

    doc.add_paragraph('1. 除非根据法律法规要求、司法机关或行政主管机关的命令或裁决，或者经其他各方'
                     '事先书面同意，任何一方不得向任何第三方披露本协议及主合同的任何内容，包括但不'
                     '限于协议的存在、条款、各方的权利义务等。')

    doc.add_paragraph('2. 本保密义务自本协议签署之日起生效，不因本协议的终止、解除或无效而免除。'
                     '保密义务在本协议终止或解除后仍然有效，持续有效。')

    doc.add_paragraph('3. 违反保密义务的一方，应向因此遭受损失的其他方承担全部赔偿责任，包括但不限'
                     '于直接损失、间接损失以及为追究违约责任而支付的合理费用（如律师费、诉讼费等）。')

    # 七、其它事项
    doc.add_heading('七、其它事项', level=1)

    doc.add_paragraph('1. 本担保协议一式叁份，甲乙丙三方各执一份，具有同等法律效力。')

    doc.add_paragraph('2. 本担保协议不因上述主合同无效而无效，即使主合同因某种原因无法履行或无效，'
                     '均不影响本担保协议的法律效力，且不影响丙方为乙方对甲方承担的全部担保责任。')

    doc.add_page_break()  # 分页

    # 签字部分
    # 甲方
    p = doc.add_paragraph()
    p.add_run('甲方（债权人）：').bold = True
    p.add_run('君正')

    p = doc.add_paragraph()
    p.add_run('法人代表：' + '_' * 20)

    p = doc.add_paragraph()
    p.add_run('授权代表：' + '_' * 20)

    p = doc.add_paragraph()
    p.add_run('签字：' + '_' * 20)

    p = doc.add_paragraph()
    p.add_run('日期：' + '_' * 15 + '年' + '_' * 2 + '月' + '_' * 2 + '日')

    p = doc.add_paragraph()
    p.add_run('（盖章）')

    doc.add_paragraph()

    # 乙方
    p = doc.add_paragraph()
    p.add_run('乙方（债务人）：').bold = True
    p.add_run('GEO')

    p = doc.add_paragraph()
    p.add_run('法人代表：' + '_' * 20)

    p = doc.add_paragraph()
    p.add_run('授权代表：' + '_' * 20)

    p = doc.add_paragraph()
    p.add_run('签字：' + '_' * 20)

    p = doc.add_paragraph()
    p.add_run('日期：' + '_' * 15 + '年' + '_' * 2 + '月' + '_' * 2 + '日')

    p = doc.add_paragraph()
    p.add_run('（盖章）')

    doc.add_paragraph()

    # 丙方
    p = doc.add_paragraph()
    p.add_run('丙方（担保人）：').bold = True
    p.add_run('天星科技')

    p = doc.add_paragraph()
    p.add_run('法人代表：' + '_' * 20)

    p = doc.add_paragraph()
    p.add_run('授权代表：' + '_' * 20)

    p = doc.add_paragraph()
    p.add_run('签字：' + '_' * 20)

    p = doc.add_paragraph()
    p.add_run('日期：' + '_' * 15 + '年' + '_' * 2 + '月' + '_' * 2 + '日')

    p = doc.add_paragraph()
    p.add_run('（盖章）')

    # 保存文档
    output_path = '/Users/shu/.openclaw/workspace/drafts/三方担保协议_v1.docx'
    doc.save(output_path)
    print(f'Word文档已生成：{output_path}')

if __name__ == '__main__':
    create_guarantee_agreement()
