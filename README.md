# Auto Report Tool

Cross-platform + Linux Claude Code variants for scheduled git change reporting.

## Variants

### 1. General (auto_report_tool/)
**Python-only, works Windows/Mac/Linux**
- No Claude Code dependency
- Self-contained Python script
- Config: `config.json`
- Run: `python auto_report.py`

### 2. Linux Claude Code (linux_claude_variant/)
**Cron + Claude Code agent**
- Uses system cron for scheduling
- Claude Code agent does the git work
- Requires Claude Code CLI installed
- More powerful (can do complex analysis via Claude)

---

## Quick Start

### General Variant

```bash
cd auto_report_tool

# Edit config
nano config.json

# Run
python3 auto_report.py
```

### Linux Claude Code Variant

```bash
cd linux_claude_variant

# Edit config
nano data.json

# Install (sets up cron)
./install.sh

# Check cron installed
crontab -l
```

---

## Config Fields

| Field | Type | Description |
|-------|------|-------------|
| `schedule_time` | string | HH:MM (24-hour) |
| `work_directories` | array | Absolute paths to git repos |
| `report_save_location` | string | Output directory |

**Linux variant only:**
| Field | Description |
|-------|-------------|
| `claude_code_path` | Path to `claude` CLI |
| `agent_prompt_file` | Prompt template file |

---

## Uninstall (Linux variant)

```bash
cd linux_claude_variant
./uninstall.sh
```

---

## Report Format

Generated: `git-report-YYYY-MM-DD.md`

```markdown
# Git Change Report
**Generated:** 2026-04-16 18:00:00
**Scheduled:** 18:00
**Repos checked:** 2

---

## projectA
**Path:** /home/user/projects/projectA
**Branch:** main

### Status
(clean or git status output)

### Recent commits
(log output)
```

---

## Share with Coworkers

### General variant
```bash
zip -r auto_report_tool.zip auto_report_tool/
# Share zip
# Recipient: unzip, edit config.json, run python3 auto_report.py
```

### Linux variant
```bash
zip -r auto_report_tool_linux.zip linux_claude_variant/
# Share zip
# Recipient: unzip, ./install.sh, edit data.json
```