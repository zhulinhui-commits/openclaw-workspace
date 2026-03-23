#!/usr/bin/env python3
"""
Outlook 邮件每日摘要生成器
通过 IMAP 连接 Outlook，获取最近邮件并生成摘要
"""

import imaplib
import email
from email.header import decode_header
import re
import json
from datetime import datetime, timedelta
import os
from pathlib import Path

# 加载配置
def load_config():
    """从环境变量或配置文件加载邮箱配置"""
    # 尝试从环境变量加载
    email_addr = os.getenv('OUTLOOK_EMAIL')
    password = os.getenv('OUTLOOK_PASSWORD')
    server = os.getenv('OUTLOOK_IMAP_SERVER', 'outlook.office365.com')
    port = os.getenv('OUTLOOK_IMAP_PORT', '993')

    # 如果环境变量没有，从配置文件加载
    if not email_addr or not password:
        config_file = Path.home() / '.openclaw' / '.email-config.sh'
        if config_file.exists():
            with open(config_file) as f:
                content = f.read()
                email_match = re.search(r'OUTLOOK_EMAIL="([^"]+)"', content)
                password_match = re.search(r'OUTLOOK_PASSWORD="([^"]+)"', content)
                server_match = re.search(r'OUTLOOK_IMAP_SERVER="([^"]+)"', content)
                port_match = re.search(r'OUTLOOK_IMAP_PORT="([^"]+)"', content)

                if email_match and password_match:
                    email_addr = email_match.group(1)
                    password = password_match.group(1)
                    if server_match:
                        server = server_match.group(1)
                    if port_match:
                        port = port_match.group(1)

    return email_addr, password, server, port


def decode_email_header(header):
    """解码邮件头部"""
    if not header:
        return ""
    decoded = []
    for content, encoding in decode_header(header):
        if isinstance(content, bytes):
            try:
                decoded.append(content.decode(encoding if encoding else 'utf-8', errors='ignore'))
            except:
                decoded.append(content.decode('utf-8', errors='ignore'))
        else:
            decoded.append(str(content))
    return ''.join(decoded)


def get_recent_emails(email_addr, password, server, port, limit=20):
    """获取最近的邮件"""
    try:
        # 连接到 IMAP 服务器
        imap = imaplib.IMAP4_SSL(server, int(port))
        imap.login(email_addr, password)
        imap.select('INBOX')

        # 搜索所有邮件（不限制时间范围）
        status, messages = imap.search(None, 'ALL')

        if status != 'OK':
            return []

        # 获取邮件 ID
        email_ids = messages[0].split()
        email_ids = email_ids[-limit:]  # 只获取最近的 N 封

        emails = []
        for email_id in email_ids:
            try:
                # 使用 BODY.PEEK[] 读取完整邮件内容（不标记为已读）
                status, msg_data = imap.fetch(email_id, '(BODY[])')
                if status == 'OK':
                    # 处理 IMAP 返回的数据格式
                    # iCloud 返回格式：[(b'1 (BODY[] {size}', <email_bytes>), b')']
                    raw_email = None

                    for part in msg_data:
                        if isinstance(part, tuple) and len(part) > 1:
                            # 第一个元素是响应标签，第二个是邮件内容
                            raw_email = part[1]
                            break

                    if raw_email:
                        msg = email.message_from_bytes(raw_email)

                        # 提取邮件信息
                        email_info = {
                            'id': email_id.decode() if isinstance(email_id, bytes) else str(email_id),
                            'from': decode_email_header(msg.get('From', '')),
                            'subject': decode_email_header(msg.get('Subject', '')),
                            'date': msg.get('Date', ''),
                            'to': decode_email_header(msg.get('To', ''))
                        }

                        # 获取邮件正文（前 200 字符）
                        body = ""
                        if msg.is_multipart():
                            for part in msg.walk():
                                if part.get_content_type() == 'text/plain':
                                    try:
                                        body = part.get_payload(decode=True).decode('utf-8', errors='ignore')
                                        break
                                    except:
                                        continue
                        else:
                            try:
                                body = msg.get_payload(decode=True).decode('utf-8', errors='ignore')
                            except:
                                body = ""

                        email_info['snippet'] = body[:200] if body else ""
                        emails.append(email_info)

            except Exception as e:
                print(f"Error parsing email {email_id}: {e}")
                continue

        imap.close()
        imap.logout()
        return emails

    except Exception as e:
        print(f"Error connecting to email server: {e}")
        return []


def generate_summary(emails):
    """生成邮件摘要"""
    if not emails:
        return "📧 iCloud 邮件日报\n\n✅ 没有新邮件"

    total = len(emails)
    important = []
    work = []
    others = []

    for email in emails:
        subject = email.get('subject', '')
        from_addr = email.get('from', '')

        # 判断邮件类型
        is_important = any(keyword in subject.lower() for keyword in
                          ['urgent', 'important', '紧急', '重要', 'asap', 'deadline'])
        is_work = any(keyword in from_addr.lower() for keyword in
                      ['@skyisz.com', '@company', 'work', 'business', '@me.com'])

        if is_important:
            important.append(email)
        elif is_work:
            work.append(email)
        else:
            others.append(email)

    # 生成摘要
    summary_lines = [
        f"📧 iCloud 邮件日报 - {datetime.now().strftime('%Y-%m-%d')}",
        "",
        f"📊 统计概览:",
        f"- 总计: {total} 封",
        f"⚠️ 重要邮件: {len(important)} 封",
        f"💼 工作/个人邮件: {len(work)} 封",
        f"📬 其他: {len(others)} 封",
        ""
    ]

    if important:
        summary_lines.append("🔴 重要邮件:")
        for i, email in enumerate(important[:5], 1):
            sender = email['from'].split('<')[0].strip() if '<' in email['from'] else email['from']
            summary_lines.append(f"{i}. [{sender}]")
            summary_lines.append(f"   {email['subject'][:50]}...")
        summary_lines.append("")

    if work:
        summary_lines.append("💼 工作/个人邮件:")
        for i, email in enumerate(work[:5], 1):
            sender = email['from'].split('<')[0].strip() if '<' in email['from'] else email['from']
            summary_lines.append(f"{i}. [{sender}]")
            summary_lines.append(f"   {email['subject'][:50]}...")
        summary_lines.append("")

    # 添加最近邮件列表
    summary_lines.append("📋 最近邮件:")
    for i, email in enumerate(emails[:10], 1):
        sender = email['from'].split('<')[0].strip() if '<' in email['from'] else email['from']
        summary_lines.append(f"{i}. {sender[:20]:20} {email['subject'][:40]}")

    summary_lines.append("")
    summary_lines.append(f"生成时间: {datetime.now().strftime('%H:%M')}")

    return '\n'.join(summary_lines)


def main():
    """主函数"""
    # 加载配置
    email_addr, password, server, port = load_config()

    if not email_addr or not password:
        print("❌ 邮箱配置未找到")
        print("请确保 ~/.openclaw/.email-config.sh 文件存在且包含正确的邮箱信息")
        return

    print(f"📧 正在连接到 {email_addr}...")

    # 获取邮件
    emails = get_recent_emails(email_addr, password, server, port)

    if emails:
        print(f"✅ 成功获取 {len(emails)} 封邮件")

        # 生成摘要
        summary = generate_summary(emails)

        # 保存摘要到文件
        output_file = Path.home() / '.openclaw' / 'email-summary.txt'
        with open(output_file, 'w') as f:
            f.write(summary)

        print("\n" + summary)
        print(f"\n✅ 摘要已保存到: {output_file}")
    else:
        print("❌ 未能获取邮件，请检查网络连接和邮箱配置")


if __name__ == "__main__":
    main()
