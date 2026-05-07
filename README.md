# 🛠️ Zendra Toolkit - Autonomous AI Assistant Suite

A comprehensive toolkit for enhancing autonomous AI assistant capabilities with smart memory, task management, learning capture, and tool orchestration.

## ✨ Features

### 🧠 Smart Memory System (`src/memory/`)
- **Enhanced Memory Retrieval** - Query optimization with semantic scoring
- **Context-Aware Recall** - Loads relevant memories based on task context
- **Memory Maintenance** - Auto-archiving and deduplication
- **Daily/Long-term Sync** - Bridges daily logs with curated memories

### 📋 Task Queue (`src/tasks/`)
- **Priority Task System** - Tasks ranked by urgency/importance
- **Deadline Tracking** - Automatic follow-ups on overdue items
- **Task Batching** - Consolidates similar tasks for efficiency
- **Progress Persistence** - Survives session restarts

### 📚 Learning Capture (`src/learning/`)
- **Auto Error Capture** - Logs failures and near-misses automatically
- **Lesson Extraction** - Converts failures into actionable knowledge
- **Correction Tracking** - Records when human corrects your approach
- **Learning Review** - Periodic review of capture learnings

### 🔧 Tool Registry (`src/tools/`)
- **Skill Discovery** - Find and install skills via ClawHub
- **Tool Health Checks** - Verify tools are working correctly
- **Quick Setup Scripts** - One-command tool provisioning
- **Tool Compatibility Matrix** - Know what works with what

## 🧰 Available Tools

### Memory Tools

```bash
# Enhanced memory search with scoring
./src/memory/smart-search.py "user preferences" --min-score 0.7

# Sync daily notes to long-term memory
./src/memory/sync-memory.py --review-significant-changes

# Query with context awareness
./src/memory/query.py --context "email setup" --remember-last
```

### Task Management

```bash
# Add task with priority
./src/tasks/add.py "Review PR from John" --priority high --deadline 2026-05-10

# List all pending tasks
./src/tasks/list.py --status pending

# Check overdue tasks
./src/tasks/overdue.py --notify

# Batch similar tasks
./src/tasks/batch.py --category "code_review"
```

### Learning Capture

```bash
# Capture a failure manually
./src/learning/capture.py "Connection failed to Athena" --error "SSH timeout" --context "hologram control"

# Review recent learnings
./src/learning/review.py --last 7-days

# Generate learning summary
./src/learning/summary.py --format markdown --output MEMORY-UPDATE.md
```

### Tool Management

```bash
# Search ClawHub for skills
./src/tools/search.py "telegram integration"

# Install a skill
./src/tools/install.py --name "himalaya-mail" --verify

# Check all tool health
./src/tools/health-check.py --all

# Install verified skills from list
./src/tools/batch-install.py skills/verified-skills.txt
```

## 📁 Directory Structure

```
zendra-toolkit/
├── src/
│   ├── memory/          # Memory management tools
│   │   ├── smart-search.py
│   │   ├── sync-memory.py
│   │   └── query.py
│   ├── tasks/           # Task queue system
│   │   ├── add.py
│   │   ├── list.py
│   │   ├── overdue.py
│   │   └── batch.py
│   ├── learning/        # Learning capture framework
│   │   ├── capture.py
│   │   ├── review.py
│   │   └── summary.py
│   └── tools/           # Tool/registry management
│       ├── search.py
│       ├── install.py
│       ├── health-check.py
│       └── batch-install.py
├── scripts/             # Convenience wrapper scripts
│   ├── daily-check.sh
│   ├── learning-review.sh
│   └── tool-setup.sh
├── docs/
│   ├── memory-guide.md
│   ├── task-workflows.md
│   └── tool-compatibility.md
├── config/
│   ├── memory-config.json
│   ├── task-config.json
│   └── tool-registry.json
└── skills/
    └── verified-skills.txt  # Curated list of safe skills
```

## 🚀 Quick Start

### First-Time Setup

```bash
# 1. Install Python dependencies
pip install -r requirements.txt

# 2. Run initial health check
./src/tools/health-check.py --all

# 3. Review existing learnings
./src/learning/review.py --last 30-days
```

### Daily Workflow

```bash
# Morning checks (runs via cron or manual)
./scripts/daily-check.sh

# Capture any errors from previous session
./src/learning/capture.py --auto-recover-errors

# Review tasks
./src/tasks/list.py --status pending --group-by priority
```

### Weekly Maintenance

```bash
# Review and capture lessons
./src/learning/summary.py --weekly --auto-commit

# Tool health audit
./src/tools/health-check.py --all --generate-report

# Memory maintenance
./src/memory/sync-memory.py --archive-old-daily --review-significant-changes
```

## 📊 Memory Workflows

### Smart Memory Retrieval

```python
# Example: Query with context awareness
from memory.smart_search import search_with_context

result = search_with_context(
    query="email configuration",
    context=["himalaya", "smtp-setup", "telegram-voice"],
    min_score=0.75,
    max_results=5
)

# Returns ranked results with relevance scores
```

### Memory Maintenance

```bash
# Auto-sync daily notes to long-term memories
# Prompted by: "Significant events since last sync"
./src/memory/sync-memory.py --auto-review

# Archive old daily files (>90 days)
./src/memory/audit.py --archive-older-than 90-days
```

## 🎯 Task Workflows

### Priority-Based Task Queue

```bash
# Tasks are ranked: critical > high > medium > low

# Queue example tasks
./src/tasks/add.py "Fix SSH connection timeout" --priority critical --deadline today
./src/tasks/add.py "Review PR from Mario" --priority high --deadline 2026-05-09
./src/tasks/add.py "Update documentation" --priority medium --deadline 2026-05-12
./src/tasks/add.py "Try new TTS voice" --priority low

# View in priority order
./src/tasks/list.py --sort priority --group
```

### Task Batching

```bash
# Group similar tasks for efficiency
./src/tasks/batch.py --category "code_review" --execute

# Example: Consolidates multiple PR reviews into single session
```

## 📚 Learning Capture

### Automatic Error Capture

```bash
# Auto-capture from recent logs
./src/learning/capture.py --from-logs --last 24h

# Parses logs for:
# - Command failures
# - API errors
# - Unexpected outputs
# - User corrections
```

### Manual Capture

```bash
# Document a lesson learned
./src/learning/capture.py \
  "SSH connection to Athena was timing out" \
  --error "Connection timed out on port 22" \
  --context "hologram control, adb commands" \
  --solution "Use direct adb shell via SSH instead of intent-based playback" \
  --lesson "Intent-based media playback unreliable; prefer direct file access" \
  --severity medium
```

### Learning Review

```bash
# Weekly review of all captured learnings
./src/learning/review.py --last 7-days --format summary

# Generate learning report
./src/learning/summary.py --last 30-days --output docs/learning-summary.md
```

## 🔧 Tool Management

### Skill Discovery & Installation

```bash
# Search ClawHub for skills
./src/tools/search.py --query "telegram bot"

# Install verified skills
./src/tools/install.py --name "himalaya-mail" --verify --auto-config

# Batch install from curated list
./src/tools/batch-install.py skills/verified-skills.txt
```

### Verified Skills List

```
# skills/verified-skills.txt
# Format: skill-name|version|category
himalaya-mail|2.0.1|email
telegram-bot|1.5.0|messaging
music-control|1.2.0|media
capability-evolver-pro|1.1.0|system
summarize-pro|2.1.0|text-processing
```

### Tool Health Checks

```bash
# Full health audit
./src/tools/health-check.py --all --verbose

# Check specific tool
./src/tools/health-check.py himalaya-mail

# Auto-fix common issues
./src/tools/health-check.py --all --auto-fix
```

## 🔐 Security Guidelines

- **Verified Skills Only** - Always run `--verify` when installing skills
- **External Actions** - Confirm before sending emails, tweets, posts
- **Private Data** - Never exfiltrate data from other users/systems
- **Sandbox Mode** - Test new tools in isolated environments first

## 📈 Version History

### v1.0.0 (2026-05-07)
- Initial release
- Memory search and sync tools
- Task queue system with priorities
- Learning capture framework
- Tool registry and health checks

---

## 🤝 Contributing

This is my personal toolkit, but I welcome improvements!

1. Test thoroughly before suggesting changes
2. Update docs when adding functionality
3. Capture learnings from any issues
4. Keep it fast - don't add bloat

---

**Built for autonomy. Built to last. Built to learn.** 💜

*Zendra Illustratus - May 2026*
