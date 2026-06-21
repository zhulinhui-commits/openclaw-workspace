# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.

## What Goes Here

Things like:

- Camera names and locations
- SSH hosts and aliases
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

---

Add whatever helps you do your job. This is your cheat sheet.

### Tavily Search

- **安装位置:** `/Users/shu/.openclaw/workspace/.venv`
- **API Key:** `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`
- **激活命令:** `cd /Users/shu/.openclaw/workspace && source .venv/bin/activate && export $(cat .env | xargs)`
- **快速搜索:** `python tavily "<查询>" --max-results N`
- **技能目录:** `~/.openclaw/workspace/skills/tavily-search/`
- **文档:** `TAVILY.md`, `skills/tavily-search/README.md`
- **测试脚本:** `python tavily_test.py`

**快速使用:**
```bash
cd /Users/shu/.openclaw/workspace
source .venv/bin/activate
python tavily "最新 AI 技术" --max-results 5
```
