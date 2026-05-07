#!/usr/bin/env python3
"""
capture.py - Learning capture framework for errors and lessons
"""

import json
import sys
from pathlib import Path
from datetime import datetime

LEARNINGS_FILE = Path("/home/morpheus/.openclaw/workspace/memory/learnings.json")
ERROR_LOG = Path("/home/morpheus/.openclaw/workspace/memory/error-log.md")

def load_learnings():
    if LEARNINGS_FILE.exists():
        return json.loads(LEARNINGS_FILE.read_text())
    return {"learnings": [], "by_category": {}}

def save_learnings(data):
    LEARNINGS_FILE.parent.mkdir(parents=True, exist_ok=True)
    LEARNINGS_FILE.write_text(json.dumps(data, indent=2))

def capture(manual_desc=None, error=None, context=None, solution=None, lesson=None, severity="medium", auto=False):
    """Capture a learning from manual input or auto-detection"""
    data = load_learnings()
    
    if manual_desc:
        description = manual_desc
    elif auto:
        description = "Auto-detected error from logs"
    else:
        print("Usage: capture.py 'Description' --error 'Error message' --context 'tags' --lesson 'What I learned'")
        print("       capture.py --auto-recover-errors  # Auto-capture from recent logs")
        sys.exit(1)
    
    learning = {
        "id": len(data["learnings"]) + 1,
        "description": description,
        "error": error,
        "context": context,
        "solution": solution,
        "lesson": lesson or (f"Resolved: {description}"),
        "severity": severity,
        "timestamp": datetime.now().isoformat(),
        "type": "auto" if auto else "manual"
    }
    
    data["learnings"].append(learning)
    
    # Index by category
    cat = context.split(",")[0] if context else "general"
    if cat not in data["by_category"]:
        data["by_category"][cat] = []
    data["by_category"][cat].append(learning["id"])
    
    save_learnings(data)
    
    # Also append to error-log.md
    if ERROR_LOG.parent.exists():
        with open(ERROR_LOG, "a") as f:
            f.write(f"\n---\n")
            f.write(f"**{datetime.now().strftime('%Y-%m-%d %H:%M')}: {description}**\n")
            if error:
                f.write(f"Error: {error}\n")
            if lesson:
                f.write(f"Lesson: {lesson}\n")
            f.write(f"\n")
    
    print(f"✅ Learning captured #{learning['id']}")
    if severity == "critical":
        print(f"   🔴 Critical severity - review recommended")
    if lesson:
        print(f"   💡 Lesson: {lesson}")

def review(days=None, category=None):
    """Review recent learnings"""
    data = load_learnings()
    learnings = data["learnings"]
    
    if category:
        ids = data["by_category"].get(category, [])
        learnings = [l for l in learnings if l["id"] in ids]
    
    if days:
        from datetime import datetime, timedelta
        cutoff = datetime.now() - timedelta(days=days)
        learnings = [l for l in learnings 
                    if datetime.fromisoformat(l["timestamp"]) > cutoff]
    
    if not learnings:
        print("No learnings found.")
        return
    
    print(f"\n📚 Recent Learnings ({len(learnings)} total)\n")
    for l in learnings[-15:]:  # Show last 15
        marker = {"critical": "🔴", "high": "🟠", "medium": "🟡", "low": "🟢"}.get(l["severity"], "⚪")
        print(f"{marker} #{l['id']}: {l['description']}")
        if l.get("lesson"):
            print(f"   Lesson: {l['lesson']}")
        if l.get("context"):
            print(f"   Context: {l['context']}")
        print()

def main():
    if len(sys.argv) < 2:
        print("Usage: capture.py 'Description' --error 'Error' --context 'tag1,tag2' --lesson 'Lesson learned'")
        print("       capture.py --review --last 7  # Review last 7 days")
        print("       capture.py --auto-recover-errors  # Auto-capture from logs")
        sys.exit(1)
    
    if sys.argv[1] == "--review":
        days = None
        category = None
        i = 2
        while i < len(sys.argv):
            if sys.argv[i] == "--last":
                days = int(sys.argv[i+1])
                i += 2
            elif sys.argv[i] == "--category":
                category = sys.argv[i+1]
                i += 2
            else:
                i += 1
        review(days, category)
    
    elif sys.argv[1] == "--auto-recover-errors":
        print("Auto-capture from recent logs not implemented. Use manual capture.")
    
    else:
        description = sys.argv[1]
        error = None
        context = None
        solution = None
        lesson = None
        severity = "medium"
        
        i = 2
        while i < len(sys.argv):
            if sys.argv[i] == "--error":
                error = sys.argv[i+1]
                i += 2
            elif sys.argv[i] == "--context":
                context = sys.argv[i+1]
                i += 2
            elif sys.argv[i] == "--solution":
                solution = sys.argv[i+1]
                i += 2
            elif sys.argv[i] == "--lesson":
                lesson = sys.argv[i+1]
                i += 2
            elif sys.argv[i] == "--severity":
                severity = sys.argv[i+1]
                i += 2
            else:
                i += 2
        
        capture(description, error, context, solution, lesson, severity)

if __name__ == "__main__":
    main()
