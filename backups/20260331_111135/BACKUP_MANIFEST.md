# moe 配置备份清单

**备份时间**: 2026-03-31 11:11:35
**备份目录**: `/Users/shu/.openclaw/workspace/backups/20260331_111135/`

---

## 📋 已备份文件

| 文件 | 大小 | 说明 |
|------|------|------|
| IDENTITY.md | 299B | moe 的身份信息 |
| USER.md | 559B | 用户信息（Alex） |
| SOUL.md | 1.6KB | moe 的灵魂/性格 |
| MEMORY.md | 1.6KB | 长期记忆（含声音配置） |
| TOOLS.md | 1.5KB | 工具配置（Tavily、TTS等） |
| AGENTS.md | 7.7KB | Agent 工作区规则 |
| HEARTBEAT.md | 193B | 心跳检查配置（当前为空） |
| TAVILY.md | 1.2KB | Tavily 搜索配置 |
| .env | 145B | 环境变量（API keys 等） |

---

## 🔐 敏感信息说明

**⚠️ .env 文件包含：**
- Tavily API Key
- 其他可能的 API 密钥

请妥善保管此备份目录，不要上传到公开仓库。

---

## 📦 备份用途

1. **迁移到新机器**：复制整个 `workspace` 目录 + OpenClaw 配置
2. **恢复误删配置**：需要时从备份恢复
3. **版本对比**：查看配置变更历史

---

## 🚀 恢复步骤

如需恢复配置：

```bash
# 停止 OpenClaw
openclaw gateway stop

# 恢复配置文件
cp /Users/shu/.openclaw/workspace/backups/20260331_111135/*.md /Users/shu/.openclaw/workspace/
cp /Users/shu/.openclaw/workspace/backups/20260331_111135/.env /Users/shu/.openclaw/workspace/

# 重启 OpenClaw
openclaw gateway start
```

---

**备注**: 此备份不包含 OpenClaw 核心配置（~/.openclaw/agents/），仅包含工作区自定义配置。
