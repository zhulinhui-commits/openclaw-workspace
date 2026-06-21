#!/usr/bin/env python3
"""Quick Outlook/iCloud email summary with timeout handling"""
import imaplib
import email
from email.header import decode_header
import re
from datetime import datetime
import os
from pathlib import Path
import socket

# Set socket default timeout
socket.setdefaulttimeout(15)

def load_config():
    config_file = Path.home() / '.openclaw' / '.email-config.sh'
    if not config_file.exists():
        return None, None, None, None
    with open(config_file) as f:
        content = f.read()
    # 优先从环境变量读取
    email_addr = os.environ.get('OUTLOOK_EMAIL')
    if email_addr:
        return (email_addr,
                os.environ.get('OUTLOOK_PASSWORD'),
                os.environ.get('OUTLOOK_IMAP_SERVER', 'imap.mail.me.com'),
                os.environ.get('OUTLOOK_IMAP_PORT', '993'))
    # 否则从配置文件读取
    email_match = re.search(r'OUTLOOK_EMAIL="([^"]+)"', content)
    password_match = re.search(r'OUTLOOK_PASSWORD="([^"]+)"', content)
    server_match = re.search(r'OUTLOOK_IMAP_SERVER="([^"]+)"', content)
    port_match = re.search(r'OUTLOOK_IMAP_PORT="([^"]+)"', content)
    return (
        email_match.group(1) if email_match else None,
        password_match.group(1) if password_match else None,
        server_match.group(1) if server_match else 'imap.mail.me.com',
        port_match.group(1) if port_match else '993'
    )

def decode_header_safe(h):
    if not h:
        return ""
    decoded = []
    for content, encoding in decode_header(h):
        if isinstance(content, bytes):
            try:
                decoded.append(content.decode(encoding if encoding else 'utf-8', errors='ignore'))
            except:
                decoded.append(content.decode('utf-8', errors='ignore'))
        else:
            decoded.append(str(content))
    return ''.join(decoded)

def main():
    email_addr, password, server, port = load_config()
    if not email_addr or not password:
        print("❌ 邮箱配置未找到")
        return

    print(f"📧 正在连接到 {email_addr}...")

    try:
        imap = imaplib.IMAP4_SSL(server, int(port), timeout=15)
        imap.login(email_addr, password)
        imap.select('INBOX')

        status, messages = imap.search(None, 'ALL')
        if status != 'OK':
            print("❌ 搜索邮件失败")
            return

        email_ids = messages[0].split()
        email_ids = email_ids[-15:]  # 最近15封
        print(f"找到 {len(email_ids)} 封邮件")

        emails = []
        for eid in email_ids:
            try:
                status, msg_data = imap.fetch(eid, '(BODY[])')
                if status != 'OK':
                    continue
                raw = None
                for part in msg_data:
                    if isinstance(part, tuple) and len(part) > 1:
                        raw = part[1]
                        break
                if not raw:
                    continue

                msg = email.message_from_bytes(raw)
                subject = decode_header_safe(msg.get('Subject', ''))
                from_addr = decode_header_safe(msg.get('From', ''))
                date_str = msg.get('Date', '')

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

                emails.append({
                    'from': from_addr,
                    'subject': subject,
                    'date': date_str,
                    'snippet': body[:200] if body else ""
                })
            except Exception as e:
                print(f"解析邮件出错: {e}")
                continue

        imap.close()
        imap.logout()

        if not emails:
            summary = "📧 iCloud 邮件日报\n\n✅ 最近没有新邮件"
        else:
            lines = [
                f"📧 iCloud 邮件日报 - {datetime.now().strftime('%Y-%m-%d')}",
                "",
                f"📊 共 {len(emails)} 封邮件",
                ""
            ]
            for i, e in enumerate(emails[:10], 1):
                sender = e['from'].split('<')[0].strip() if '<' in e['from'] else e['from']
                sender_short = sender[:25] if len(sender) > 25 else sender
                subj_short = e['subject'][:45] if len(e['subject']) > 45 else e['subject']
                lines.append(f"{i}. {sender_short}")
                lines.append(f"   📝 {subj_short}")
                if e['snippet']:
                    snip = e['snippet'].replace('\n', ' ').strip()[:80]
                    lines.append(f"   💬 {snip}")
                lines.append("")

            lines.append(f"生成时间: {datetime.now().strftime('%H:%M')}")
            summary = '\n'.join(lines)

        output_file = Path.home() / '.openclaw' / 'email-summary.txt'
        with open(output_file, 'w') as f:
            f.write(summary)

        print("\n" + summary)
        print(f"\n✅ 摘要已保存到: {output_file}")

    except Exception as e:
        error_msg = f"📧 iCloud 邮件日报 - {datetime.now().strftime('%Y-%m-%d')}\n\n❌ 获取邮件失败: {e}"
        output_file = Path.home() / '.openclaw' / 'email-summary.txt'
        with open(output_file, 'w') as f:
            f.write(error_msg)
        print(error_msg)

if __name__ == "__main__":
    main()
