#!/bin/bash
# Cron runner - launches Claude Code agent for git report
# Called by cron at scheduled time

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CONFIG_FILE="$SCRIPT_DIR/data.json"
PROMPT_FILE="$SCRIPT_DIR/agent_prompt.md"

# Check config exists
if [ ! -f "$CONFIG_FILE" ]; then
    echo "$(date): config.json not found at $CONFIG_FILE" >> /tmp/auto_report_error.log
    exit 1
fi

# Read directories from config (using python for reliable JSON parsing)
DIRECTORIES=$(python3 -c "
import json
with open('$CONFIG_FILE') as f:
    data = json.load(f)
    dirs = data.get('work_directories', [])
    print(' '.join(dirs))
")

REPORT_LOCATION=$(python3 -c "
import json
with open('$CONFIG_FILE') as f:
    data = json.load(f)
    print(data.get('report_save_location', '/tmp/reports'))
")

# Build prompt with actual values
PROMPT=$(cat "$PROMPT_FILE")
PROMPT="${PROMPT//\{DIRECTORIES\}/$DIRECTORIES}"
PROMPT="${PROMPT//\{REPORT_LOCATION\}/$REPORT_LOCATION}"
PROMPT="${PROMPT//\{YYYY-MM-DD\}/$(date +%Y-%m-%d)}"

# Write temp prompt with substitutions
TEMP_PROMPT=$(mktemp)
echo "$PROMPT" > "$TEMP_PROMPT"

# Launch Claude Code in background
claude --dangerously-skip-permissions -p "$(cat $TEMP_PROMPT)" &

# Cleanup
rm -f "$TEMP_PROMPT"

echo "$(date): Claude Code agent launched" >> /tmp/auto_report.log