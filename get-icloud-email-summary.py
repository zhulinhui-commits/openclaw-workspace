#!/usr/bin/env python3
# iCloud 邮件每日摘要脚本（简化版，带超时）

import imaplib
import email
from email.header import decode_header
import os
import re
import signal

# 从环境变量读取配置
EMAIL = os.getenv('OUTLOOK_EMAIL', '')
PASSWORD = os.getenv('OUTLOOK_PASSWORD', '')
IMAP_SERVER = os.getenv('OUTLOOK_IMAP_SERVER', 'imap.mail.me.com')
IMAP_PORT = int(os.getenv('OUTLOOK_IMAP_PORT', '993'))

# 设置超时
TIMEOUT_SECONDS = 15

class TimeoutException(Exception):
    pass

def timeout_handler(signum, frame):
    raise TimeoutException("操作超时")

def decode_mime_words(s):
    """解码 MIME 编码的文本"""
    if s is None:
        return ''
    decoded_list = decode_header(s)
    decoded_str = ''
    for content, encoding in decoded_list:
        if isinstance(content, bytes):
            try:
                decoded_str += content.decode(encoding or 'utf-8', errors='ignore')
            except:
                decoded_str += content.decode('utf-8', errors='ignore')
        else:
            decoded_str += str(content)
    return decoded_str

def get_emails_from_folder(mail, folder_name, limit=3):
    """从指定文件夹获取邮件（带超时）"""
    try:
        signal.signal(signal.SIGALRM, timeout_handler)
        signal.alarm(8)  # 8秒超时

        status, count = mail.select(f'"{folder_name}"', readonly=True)
        if status != 'OK':
            signal.alarm(0)
            return []

        email_count = int(count[0]) if count and count[0] else 0
        if email_count == 0:
            mail.close()
            signal.alarm(0)
            return []

        status, messages = mail.search(None, 'ALL')
        signal.alarm(0)  # 搜索完成后取消超时

        if status != 'OK' or not messages or messages[0] is None:
            mail.close()
            return []

        email_ids = messages[0].split()
        total = len(email_ids)

        recent_emails = []
        limit = min(limit, total)

        for i in range(total - limit, total):
            try:
                _, msg_data = mail.fetch(email_ids[i], '(RFC822)')

                for response_part in msg_data:
                    if isinstance(response_part, tuple):
                        msg = email.message_from_bytes(response_part[1])

                        sender = decode_mime_words(msg.get('From', ''))
                        subject = decode_mime_words(msg.get('Subject', ''))
                        date_str = msg.get('Date', '')

                        recent_emails.append({
                            'sender': sender[:50],
                            'subject': subject[:100],
                            'date': date_str,
                            'folder': folder_name,
                        })
            except Exception as e:
                continue

        mail.close()
        return recent_emails
    except TimeoutException:
        return []
    except Exception as e:
        return []

def get_emails_summary():
    """获取邮件摘要"""
    try:
        signal.signal(signal.SIGALRM, timeout_handler)
        signal.alarm(TIMEOUT_SECONDS)

        mail = imaplib.IMAP4_SSL(IMAP_SERVER, IMAP_PORT)
        mail.login(EMAIL, PASSWORD)

        # 只检查一个文件夹以加快速度
        folders_to_check = [
            ('INBOX', '收件箱'),
        ]

        all_emails = []
        folder_stats = {}

        for folder, folder_cn in folders_to_check:
            emails = get_emails_from_folder(mail, folder, limit=5)
            folder_stats[folder_cn] = len(emails)

            for email_data in emails:
                email_data['folder_cn'] = folder_cn
                all_emails.append(email_data)

        mail.logout()
        signal.alarm(0)

        return all_emails, folder_stats

    except TimeoutException:
        return f"⏰ 连接 iCloud 服务器超时，可能网络较慢。建议在 cron 任务中设置更长的超时时间。"
    except Exception as e:
        return f"❌ 获取邮件失败: {str(e)}"

def generate_summary(emails_data):
    """生成邮件摘要"""
    today = datetime.now().strftime('%Y-%m-%d')

    summary = f"📧 iCloud 邮件日报 - {today}\n\n"

    if isinstance(emails_data, str):
        summary += emails_data
        return summary

    all_emails, folder_stats = emails_data

    summary += "📊 文件夹统计:\n"
    for folder, count in folder_stats.items():
        summary += f"- {folder}: {count} 封\n"

    total_count = sum(folder_stats.values())
    summary += f"- **总计**: {total_count} 封\n\n"

    if all_emails:
        summary += f"📬 最新邮件（显示最近 {len(all_emails)} 封）:\n\n"

        for i, mail in enumerate(reversed(all_emails), 1):
            summary += f"{i}. [{mail['folder_cn']}] {mail['sender']}\n"
            summary += f"   主题: {mail['subject']}\n\n"
    else:
        summary += "📭 收件箱暂无新邮件\n"

    return summary

from datetime import datetime

if __name__ == '__main__':
    result = get_emails_summary()
    summary = generate_summary(result)
    print(summary)
