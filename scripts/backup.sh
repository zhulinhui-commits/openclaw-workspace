#!/bin/bash
# 自动备份脚本 - 备份OpenClaw工作空间数据

BACKUP_DIR="/Users/shu/.openclaw/workspace/backups"
WORKSPACE="/Users/shu/.openclaw/workspace"
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_FILE="backup_${DATE}.tar.gz"

echo "[$(date '+%Y-%m-%d %H:%M:%S')] 开始备份..."

# 创建备份
cd "$WORKSPACE"
tar -czf "$BACKUP_DIR/$BACKUP_FILE" \
    --exclude='node_modules' \
    --exclude='.git' \
    --exclude='backups' \
    --exclude='*.pyc' \
    --exclude='__pycache__' \
    data/ \
    scripts/ \
    *.md \
    memory/ 2>/dev/null || echo "部分文件备份失败，继续..."

# 只保留最近7天的备份
find "$BACKUP_DIR" -name "backup_*.tar.gz" -mtime +7 -delete 2>/dev/null

echo "[$(date '+%Y-%m-%d %H:%M:%S')] 备份完成: $BACKUP_FILE"

# 显示备份文件大小
ls -lh "$BACKUP_DIR/$BACKUP_FILE" 2>/dev/null || echo "备份文件不存在"

# 显示备份目录内容
echo ""
echo "最近的备份文件:"
ls -lt "$BACKUP_DIR" | head -6
