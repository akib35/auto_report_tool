#!/usr/bin/env python3
"""
Auto Report Tool - Cross-platform daily git change reporter
Run: python auto_report.py
Config: config.json (in same directory or parent)
"""

import json
import os
import sys
import subprocess
from datetime import datetime
from pathlib import Path

CONFIG_FILE = "config.json"
REQUIRED_FIELDS = ["schedule_time", "work_directories", "report_save_location"]


def load_config():
    config_path = Path(__file__).parent / CONFIG_FILE
    if not config_path.exists():
        config_path = Path(CONFIG_FILE)
    if not config_path.exists():
        raise FileNotFoundError(f"config.json not found. Create one in script dir or current dir.")

    with open(config_path) as f:
        config = json.load(f)

    for field in REQUIRED_FIELDS:
        if field not in config:
            raise ValueError(f"Missing required field: {field}")

    return config


def run_git_command(repo_path, command):
    try:
        result = subprocess.run(
            command,
            shell=True,
            cwd=repo_path,
            capture_output=True,
            text=True,
            timeout=30
        )
        return result.stdout.strip() or result.stderr.strip() or "(no output)"
    except subprocess.TimeoutExpired:
        return "(command timed out)"
    except Exception as e:
        return f"(error: {e})"


def generate_report(config):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    schedule_time = config["schedule_time"]
    repos = config["work_directories"]
    output_dir = Path(config["report_save_location"])

    lines = [
        f"# Git Change Report",
        f"**Generated:** {timestamp}",
        f"**Scheduled:** {schedule_time}",
        f"**Repos checked:** {len(repos)}",
        "",
        "---",
        ""
    ]

    for repo in repos:
        repo_path = Path(repo)
        repo_name = repo_path.name

        lines.append(f"## {repo_name}")
        lines.append(f"**Path:** `{repo}`")
        lines.append("")

        # Check if git repo
        is_git = run_git_command(repo, "git rev-parse --git-dir 2>nul || echo 'not-git'")
        if "not-git" in is_git.lower():
            lines.append("*Not a git repository*")
            lines.append("")
            continue

        # Git status
        lines.append("**Status:**")
        status = run_git_command(repo, "git status --porcelain")
        if status == "(no output)":
            lines.append("Clean - no changes")
        else:
            lines.append("```")
            lines.append(status)
            lines.append("```")

        lines.append("")

        # Recent commits
        lines.append("**Recent commits (last 5):**")
        commits = run_git_command(repo, "git log --oneline -5")
        lines.append("```")
        lines.append(commits)
        lines.append("```")

        # Branch info
        lines.append("")
        lines.append(f"**Branch:** `{run_git_command(repo, 'git branch --show-current')}`")

        lines.append("")
        lines.append("---")
        lines.append("")

    return "\n".join(lines)


def save_report(content, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    date_str = datetime.now().strftime("%Y-%m-%d")
    filename = f"git-report-{date_str}.md"
    filepath = output_dir / filename
    with open(filepath, "w") as f:
        f.write(content)
    return filepath


def parse_schedule_time(time_str):
    """Parse HH:MM time string"""
    parts = time_str.split(":")
    if len(parts) != 2:
        raise ValueError(f"Invalid time format: {time_str}. Use HH:MM")
    return int(parts[0]), int(parts[1])


def wait_until(target_hour, target_min):
    """Cross-platform sleep until target time. Check every 60 seconds."""
    while True:
        now = datetime.now()
        if now.hour == target_hour and now.minute == target_min:
            return
        # Sleep 60 seconds to avoid busy loop
        import time
        time.sleep(60)


def main():
    print("Auto Report Tool starting...")
    print(f"PID: {os.getpid()}")

    try:
        config = load_config()
    except Exception as e:
        print(f"Config error: {e}")
        sys.exit(1)

    print(f"Schedule: {config['schedule_time']}")
    print(f"Repos: {len(config['work_directories'])}")
    print(f"Output: {config['report_save_location']}")
    print("Press Ctrl+C to stop")

    target_hour, target_min = parse_schedule_time(config["schedule_time"])

    while True:
        now = datetime.now()

        # Run immediately if close to scheduled time (within 2 minutes)
        if now.hour == target_hour and now.minute in (target_min - 1, target_min):
            pass  # proceed to run
        elif now.hour == target_hour and now.minute == target_min:
            pass  # proceed to run
        else:
            # Not at scheduled time - wait
            if now.minute == 0:  # Only check once per hour on the hour
                print(f"Waiting... current time {now.strftime('%H:%M')}, scheduled {config['schedule_time']}")
            import time
            time.sleep(60)
            continue

        print(f"\n[{now.strftime('%Y-%m-%d %H:%M:%S')}] Running scheduled report...")

        try:
            report = generate_report(config)
            filepath = save_report(report, config["report_save_location"])
            print(f"Report saved: {filepath}")
        except Exception as e:
            print(f"Error generating report: {e}")

        # Wait at least 2 minutes before next possible run
        import time
        time.sleep(120)


if __name__ == "__main__":
    main()