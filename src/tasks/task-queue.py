#!/usr/bin/env python3
"""
task-queue.py - Priority task management with persistence
"""

import json
import sys
from pathlib import Path
from datetime import datetime

TASK_FILE = Path("/home/morpheus/.openclaw/workspace/memory/tasks.json")

PRIORITY_ORDER = {"critical": 1, "high": 2, "medium": 3, "low": 4}

def load_tasks():
    if TASK_FILE.exists():
        return json.loads(TASK_FILE.read_text())
    return {"tasks": [], "archived": []}

def save_tasks(data):
    TASK_FILE.parent.mkdir(parents=True, exist_ok=True)
    TASK_FILE.write_text(json.dumps(data, indent=2))

def add_task(description, priority="medium", deadline=None, category=None):
    data = load_tasks()
    task = {
        "id": len(data["tasks"]) + 1,
        "description": description,
        "priority": priority,
        "deadline": deadline,
        "category": category,
        "created": datetime.now().isoformat(),
        "status": "pending"
    }
    data["tasks"].append(task)
    save_tasks(data)
    print(f"✅ Added task #{task['id']}: {description}")
    print(f"   Priority: {priority}")
    if deadline:
        print(f"   Deadline: {deadline}")

def list_tasks(status=None, sort_by="priority", group=False):
    data = load_tasks()
    tasks = data["tasks"]
    
    if status:
        tasks = [t for t in tasks if t["status"] == status]
    
    # Sort by priority or deadline
    if sort_by == "priority":
        tasks.sort(key=lambda x: PRIORITY_ORDER.get(x["priority"], 99))
    elif sort_by == "deadline":
        tasks.sort(key=lambda x: x["deadline"] or "9999-99-99")
    
    if group:
        by_priority = {}
        for t in tasks:
            p = t["priority"]
            by_priority.setdefault(p, []).append(t)
        for priority in ["critical", "high", "medium", "low"]:
            if priority in by_priority:
                print(f"\n🔴 {priority.upper()}")
                for t in by_priority[priority]:
                    print(f"  [#{t['id']}] {t['description']}")
                    if t.get("deadline"):
                        print(f"       📅 Deadline: {t['deadline']}")
    else:
        for t in tasks:
            priority_marker = {"critical": "🔴", "high": "🟠", "medium": "🟡", "low": "🟢"}.get(t["priority"], "⚪")
            print(f"{priority_marker} [#{t['id']}] [{t['priority']}] {t['description']}")
            if t.get("deadline"):
                print(f"    📅 Deadline: {t['deadline']}")
    
    if not tasks:
        print("No tasks found.")

def main():
    if len(sys.argv) < 2:
        print("Usage: task-queue.py <command> [args]")
        print("\nCommands:")
        print("  add <description> --priority <critical|high|medium|low> --deadline YYYY-MM-DD")
        print("  list [--status pending|done] [--sort priority|deadline] [--group]")
        print("  done <task_id>")
        sys.exit(1)
    
    cmd = sys.argv[1]
    
    if cmd == "add":
        description = sys.argv[2]
        priority = "medium"
        deadline = None
        i = 3
        while i < len(sys.argv):
            if sys.argv[i] == "--priority":
                priority = sys.argv[i+1]
                i += 2
            elif sys.argv[i] == "--deadline":
                deadline = sys.argv[i+1]
                i += 2
            else:
                i += 2
        add_task(description, priority, deadline)
    
    elif cmd == "list":
        status = None
        sort_by = "priority"
        group = False
        i = 2
        while i < len(sys.argv):
            if sys.argv[i] == "--status":
                status = sys.argv[i+1]
                i += 2
            elif sys.argv[i] == "--sort":
                sort_by = sys.argv[i+1]
                i += 2
            elif sys.argv[i] == "--group":
                group = True
                i += 1
            else:
                i += 1
        list_tasks(status, sort_by, group)
    
    elif cmd == "done":
        task_id = int(sys.argv[2])
        data = load_tasks()
        for t in data["tasks"]:
            if t["id"] == task_id:
                t["status"] = "done"
                t["completed"] = datetime.now().isoformat()
                save_tasks(data)
                print(f"✅ Task #{task_id} marked complete")
                break
        else:
            print(f"❌ Task #{task_id} not found")
    
    else:
        print(f"Unknown command: {cmd}")
        sys.exit(1)

if __name__ == "__main__":
    main()
