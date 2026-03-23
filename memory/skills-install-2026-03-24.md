# 技能安装记录 - 2026-03-24

## 已成功安装

1. **meeting-prep** (1.0.0) - 会议准备助手
   - 路径: /Users/shu/.openclaw/workspace/skills/meeting-prep

2. **calendar** (1.0.0) - 通用日历
   - 路径: /Users/shu/.openclaw/workspace/skills/calendar

## 安装失败（需要用户确认）

3. **email-daily-summary** - 每日邮件摘要
   - 状态: ⚠️ 被 VirusTotal Code Insight 标记为可疑
   - 原因: 该技能可能包含风险模式（加密密钥、外部 API、eval 等）
   - 解决方案: 可以使用 --force 强制安装，但建议先审查代码

## 关于 email-daily-summary 的说明

该技能被标记为可疑可能是因为：
- 需要访问邮箱账号（Gmail、Outlook 等）
- 可能涉及用户名密码或 API token 的配置
- 这是邮件访问类技能的常见标记

### 用户可以选择：
1. **强制安装**: 运行 `clawhub install email-daily-summary --force`
2. **先查看代码**: 先检查技能代码再决定是否安装
3. **暂时跳过**: 不安装，后续有需要再考虑

## 当前总安装技能

- 原有: 8 个基础技能
- 新增: 2 个技能
- 总计: 10 个技能
