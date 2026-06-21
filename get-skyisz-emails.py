#!/usr/bin/env python3
"""
Skyisz 邮件监查脚本
获取最新邮件并发送通知
"""

import imaplib
import email
from email.header import decode_header
import os
import sys
import json
from datetime import datetime, timedelta
import re

# 加载配置
config_path = os.path.expanduser("~/.openclaw/.email-config-skyisz.sh")

def load_config():
    """从 shell 配置文件加载邮箱配置"""
    config = {}
    try:
        with open(config_path, 'r') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    config[key.strip()] = value.strip().strip('"\'')
    except Exception as e:
        print(f"Error loading config: {e}")
        sys.exit(1)
    return config

def decode_email_header(header):
    """解码邮件头"""
    if not header:
        return ""
    decoded = []
    for part, encoding in decode_header(header):
        if isinstance(part, bytes):
            try:
                decoded.append(part.decode(encoding or 'utf-8', errors='replace'))
            except:
                decoded.append(part.decode('utf-8', errors='replace'))
        else:
            decoded.append(str(part))
    return ''.join(decoded)

def check_emails():
    """检查新邮件"""
    config = load_config()

    print(f"正在连接邮箱: {config['EMAIL']}")

    try:
        # 连接到 IMAP 服务器
        mail = imaplib.IMAP4_SSL(config['IMAP_SERVER'], int(config['IMAP_PORT']))
        mail.login(config['EMAIL'], config['PASSWORD'])
        mail.select('INBOX')

        # 获取未读邮件
        status, messages = mail.search(None, '(UNSEEN)')

        if status != 'OK':
            print("搜索邮件失败")
            return

        email_ids = messages[0].split()

        if not email_ids:
            print("没有新邮件")
            return None

        print(f"找到 {len(email_ids)} 封新邮件")

        # 获取最新 5 封邮件
        new_emails = []
        for i, email_id in enumerate(reversed(email_ids[-5:])):
            # 获取邮件
            status, msg_data = mail.fetch(email_id, '(RFC822)')

            if status != 'OK':
                continue

            # 解析邮件
            raw_email = msg_data[0][1]
            msg = email.message_from_bytes(raw_email)

            # 提取信息
            sender = decode_email_header(msg.get('From', ''))
            subject = decode_email_header(msg.get('Subject', ''))
            date = msg.get('Date', '')

            # 提取正文（简短摘要）
            body = ""
            if msg.is_multipart():
                for part in msg.walk():
                    content_type = part.get_content_type()
                    if content_type == "text/plain":
                        try:
                            body = part.get_payload(decode=True).decode('utf-8', errors='replace')
                            break
                        except:
                            pass
            else:
                try:
                    body = msg.get_payload(decode=True).decode('utf-8', errors='replace')
                except:
                    pass

            # 截取正文前 200 字符作为摘要
            body_snippet = re.sub(r'\s+', ' ', body)[:200]

            new_emails.append({
                'sender': sender,
                'subject': subject,
                'date': date,
                'snippet': body_snippet
            })

        mail.close()
        mail.logout()

        return new_emails

    except Exception as e:
        print(f"检查邮件时出错: {e}")
        return None

def format_email_notification(emails):
    """格式化邮件通知"""
    if not emails:
        return None

    lines = []
    lines.append("📧 新邮件通知")
    lines.append(f"时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"数量: {len(emails)} 封")
    lines.append("=" * 50)

    for i, email_info in enumerate(emails, 1):
        lines.append(f"\n📬 邮件 {i}")
        lines.append(f"发件人: {email_info['sender']}")
        lines.append(f"主题: {email_info['subject']}")
        lines.append(f"时间: {email_info['date']}")
        lines.append(f"摘要: {email_info['snippet']}...")

    return '\n'.join(lines)

if __name__ == "__main__":
    print("开始检查邮箱...")
    emails = check_emails()

    if emails:
        notification = format_email_notification(emails)
        print("\n" + notification)

        # 保存到文件
        output_path = os.path.expanduser("~/.openclaw/email-notification-skyisz.txt")
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(notification)

        print(f"\n通知已保存到: {output_path}")
    else:
        print("没有新邮件")
