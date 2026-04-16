Check git changes across configured directories. Generate report.

## Directories
{DIRECTORIES}

## Report output
{REPORT_LOCATION}

## Tasks

For each directory:
1. Check if valid git repo
2. Run `git status --porcelain`
3. Run `git log --oneline -10`
4. Run `git branch --show-current`

## Output format

Write to `{REPORT_LOCATION}/git-report-{YYYY-MM-DD}.md`

Format:
```markdown
# Git Change Report
**Generated:** {timestamp}
**Repos checked:** {count}

## {repo_name}
**Path:** {path}
**Branch:** {branch}

### Status
```
{status output}
```

### Recent commits
```
{log output}
```
```

If directory is not a git repo, skip with note.
If no changes, show "Clean".