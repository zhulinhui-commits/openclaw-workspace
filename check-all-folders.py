#!/usr/bin/env python3
# 检查 iCloud 邮件所有文件夹的邮件数量

import imaplib
import os

EMAIL = os.getenv('OUTLOOK_EMAIL', '')
PASSWORD = os.getenv('OUTLOOK_PASSWORD', '')
IMAP_SERVER = os.getenv('OUTLOOK_IMAP_SERVER', 'imap.mail.me.com')
IMAP_PORT = int(os.getenv('OUTLOOK_IMAP_PORT', '993'))

try:
    mail = imaplib.IMAP4_SSL(IMAP_SERVER, IMAP_PORT)
    mail.login(EMAIL, PASSWORD)

    # 列出所有文件夹
    typ, folders = mail.list()
    print("📁 iCloud 邮箱文件夹统计:\n")

    for folder in folders:
        folder_name = folder.decode().split('"')[-2] if '"' in folder.decode() else folder.decode()
        try:
            status, count = mail.select(f'"{folder_name}"', readonly=True)
            if status == 'OK':
                mail_count = int(count[0]) if count and count[0] else 0
                print(f"📂 {folder_name}: {mail_count} 封邮件")
        except Exception as e:
            print(f"❌ {folder_name}: 无法访问 ({e})")

    mail.close()
    mail.logout()

except Exception as e:
    print(f"❌ 连接失败: {e}")
