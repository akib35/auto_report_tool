# Auto Report Agent - Linux Claude Code Integration

Check git changes across configured repos at scheduled time. Generate markdown report.

## How it works

1. **Cron** fires at scheduled time (default: 18:00)
2. **Cron script** reads `data.json`, launches **Claude Code** with agent prompt
3. **Claude Agent** reads dirs from `data.json`, runs git commands, writes report

## Files

- `data.json` — User config (dirs, time, output path)
- `agent_prompt.md` — Prompt injected into Claude Code
- `cron_runner.sh` — Script called by cron, launches Claude Code
- `install.sh` — One-time setup script
- `uninstall.sh` — Remove cron job

## Setup

```bash
# Run once on each machine
./install.sh

# Edit config after install
nano data.json
```

## Config fields

| Field | Description |
|-------|-------------|
| `schedule_time` | HH:MM format, 24-hour |
| `work_directories` | Array of absolute paths |
| `report_save_location` | Output directory |
| `claude_code_path` | Path to claude CLI (optional) |
| `agent_prompt_file` | Prompt file name (optional) |