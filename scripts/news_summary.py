#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
每日新闻摘要脚本
"""

import xml.etree.ElementTree as ET
import requests
from datetime import datetime, timedelta
import subprocess
import os

# 通知配置
WECOM_USER_ID = "13866766138"
WEIXIN_USER_ID = "o9cq806Pr0DaZQ7Kh_hIhw9SdOPM@im.wechat"

# RSS 源 - 使用更可靠的源
RSS_SOURCES = [
    # 国内新闻
    {
        'name': '新华网',
        'url': 'http://www.xinhuanet.com/politics/news_politics.xml',
        'category': '🇨🇳 国内'
    },
    {
        'name': '网易新闻',
        'url': 'https://www.163.com/dy/media/T1348647853363.html',
        'category': '🇨🇳 国内',
        'use_web_fetch': True
    },
    # 科技
    {
        'name': '36氪科技',
        'url': 'https://36kr.com/feed',
        'category': '🚀 科技'
    },
    {
        'name': '博客园',
        'url': 'https://news.cnblogs.com',
        'category': '🚀 科技',
        'use_web_fetch': True
    },
    # 国际
    {
        'name': '华尔街日报中文',
        'url': 'https://cn.wsj.com/zh-hans/news/archive',
        'category': '🌍 国际',
        'use_web_fetch': True
    }
]

def fetch_rss(url, use_web_fetch=False):
    """获取RSS数据或网页内容"""
    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            # 尝试自动检测编码
            if response.encoding:
                response.encoding = response.encoding
            else:
                # 默认使用utf-8
                response.encoding = 'utf-8'
            return response.text
        return None
    except Exception as e:
        print(f"获取失败 {url}: {str(e)}")
        return None

def extract_headlines_from_web(html_content, max_items=10):
    """从网页HTML中提取标题（简单的正则匹配）"""
    if not html_content:
        return []

    import re
    headlines = []

    # 尝试匹配常见的新闻标题模式
    patterns = [
        # 匹配链接的title属性
        r'<a[^>]+title="([^"]{10,100})"[^>]*>',
        # 匹配链接的文本内容
        r'<a[^>]*>([^<]{10,100})</a>',
        # 匹配h3标签
        r'<h3[^>]*>([^<]{10,100})</h3>',
        # 匹配h4标签
        r'<h4[^>]*>([^<]{10,100})</h4>',
    ]

    for pattern in patterns:
        matches = re.findall(pattern, html_content, re.IGNORECASE)
        for match in matches:
            title = match.strip()
            # 清理HTML实体和多余空白
            title = re.sub(r'&nbsp;|&quot;|&amp;|&lt;|&gt;', ' ', title)
            title = re.sub(r'\s+', ' ', title)

            # 过滤掉无效标题
            if 10 <= len(title) <= 100 and not any(skip in title for skip in ['更多', '展开', '收起', '点击']):
                # 检查是否包含中文或英文内容
                if any('\u4e00' <= c <= '\u9fff' for c in title) or any(c.isalpha() for c in title):
                    if not any(h['title'] == title for h in headlines):
                        headlines.append({
                            'title': title,
                            'description': '',
                            'link': ''
                        })
                        if len(headlines) >= max_items:
                            break
        if len(headlines) >= max_items:
            break

    return headlines

def parse_rss(xml_content, max_items=10):
    """解析RSS数据，提取新闻"""
    if not xml_content:
        return []

    try:
        root = ET.fromstring(xml_content)
        items = []

        # RSS 格式可能是 <item> 或 <entry>
        for item in root.findall('.//item'):
            title = item.find('title')
            description = item.find('description')
            link = item.find('link')

            if title is not None:
                title_text = title.text or ''
                desc_text = description.text if description is not None else ''

                # 清理HTML标签
                import re
                desc_clean = re.sub(r'<[^>]+>', '', desc_text)
                desc_clean = ' '.join(desc_clean.split()[:30])  # 取前30个词

                items.append({
                    'title': title_text,
                    'description': desc_clean,
                    'link': link.text if link is not None else ''
                })

            if len(items) >= max_items:
                break

        return items
    except Exception as e:
        print(f"解析RSS失败: {str(e)}")
        return []

def create_news_summary(max_total=10):
    """创建新闻摘要"""
    all_items = []

    # 从所有源收集新闻
    for source in RSS_SOURCES:
        use_web_fetch = source.get('use_web_fetch', False)

        if use_web_fetch:
            # 使用网页抓取
            html_content = fetch_rss(source['url'], use_web_fetch=True)
            if html_content:
                items = extract_headlines_from_web(html_content, max_items=10)
                for item in items:
                    all_items.append({
                        'title': item['title'],
                        'source': source['name'],
                        'category': source['category']
                    })
        else:
            # 使用RSS
            xml_content = fetch_rss(source['url'])
            if xml_content:
                items = parse_rss(xml_content, max_items=10)
                for item in items:
                    all_items.append({
                        'title': item['title'],
                        'source': source['name'],
                        'category': source['category']
                    })

    # 只返回前10条
    all_items = all_items[:max_total]

    # 构建摘要
    summary = []
    summary.append(f"📰 热点新闻TOP{len(all_items)} [{datetime.now().strftime('%Y-%m-%d')}]")
    summary.append("")

    for i, item in enumerate(all_items, 1):
        summary.append(f"{i}. {item['title']}")
        summary.append(f"   来源：{item['category']} 【{item['source']}】")
        summary.append("")

    summary.append("---")
    summary.append(f"📡 更新时间：{datetime.now().strftime('%H:%M')}")

    return '\n'.join(summary)

def notify_via_wecom(message):
    """通过企业微信发送通知"""
    try:
        cmd = [
            'openclaw', 'message', 'send',
            '--channel', 'wecom',
            '--target', WECOM_USER_ID,
            '--message', message
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            print(f"[企业微信] 新闻摘要已发送")
            return True
        else:
            print(f"[企业微信失败] {result.stderr}")
            return False
    except Exception as e:
        print(f"[企业微信异常] {str(e)}")
        return False

def notify_via_weixin(message):
    """通过微信发送通知"""
    try:
        cmd = [
            'openclaw', 'message', 'send',
            '--channel', 'openclaw-weixin',
            '--target', WEIXIN_USER_ID,
            '--message', message
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)

        if result.returncode == 0:
            print(f"[微信] 新闻摘要已发送")
            return True
        else:
            print(f"[微信失败] {result.stderr}")
            return False
    except Exception as e:
        print(f"[微信异常] {str(e)}")
        return False

def main():
    """主函数"""
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 开始获取新闻摘要...")
    
    # 创建新闻摘要
    summary = create_news_summary()
    
    print("\n" + "=" * 50)
    print(summary)
    print("=" * 50 + "\n")
    
    # 发送通知
    notify_via_wecom(summary)
    notify_via_weixin(summary)
    
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 新闻摘要发送完成\n")

if __name__ == '__main__':
    main()
