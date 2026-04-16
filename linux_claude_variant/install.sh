#!/bin/bash
# Install script - set up cron job for Auto Report Tool

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CRON_SCRIPT="$SCRIPT_DIR/cron_runner.sh"

echo "Installing Auto Report Tool (Linux Claude Code variant)..."

# Make scripts executable
chmod +x "$CRON_SCRIPT"

# Read schedule time from config
SCHEDULE_TIME=$(python3 -c "
import json
with open('$SCRIPT_DIR/data.json') as f:
    data = json.load(f)
    print(data.get('schedule_time', '18:00'))
")

HOUR=$(echo $SCHEDULE_TIME | cut -d: -f1)
MINUTE=$(echo $SCHEDULE_TIME | cut -d: -f2)

# Remove existing cron job if present
crontab -l 2>/dev/null | grep -v "cron_runner.sh" | crontab -

# Add new cron job
CRON_LINE="$MINUTE $HOUR * * * $CRON_SCRIPT"
(crontab -l 2>/dev/null; echo "$CRON_LINE") | crontab -

echo "Installed cron job: $HOUR:$MINUTE daily"
echo "Script: $CRON_SCRIPT"
echo ""
echo "Edit data.json to change directories, time, or output location."
echo "Run ./uninstall.sh to remove."