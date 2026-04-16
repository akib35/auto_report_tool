#!/bin/bash
# Uninstall script - remove cron job

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CRON_SCRIPT="$SCRIPT_DIR/cron_runner.sh"

echo "Removing Auto Report Tool cron job..."

crontab -l 2>/dev/null | grep -v "cron_runner.sh" | crontab -

echo "Cron job removed."
echo "Files left in: $SCRIPT_DIR"