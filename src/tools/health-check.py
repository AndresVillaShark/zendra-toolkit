#!/usr/bin/env python3
"""
health-check.py - Verify tool and skill health
"""

import subprocess
import sys
from pathlib import Path

TOOLS_DIR = Path("/home/morpheus/.openclaw/workspace")
SKILLS_DIR = Path("/home/morpheus/.npm-global/lib/node_modules/openclaw/skills")

def check_executable(name, path=None):
    """Check if an executable exists and is working"""
    try:
        result = subprocess.run([name or path, "--version"], capture_output=True, timeout=5)
        return True, result.stdout.decode()[:100] if result.returncode == 0 else "No version info"
    except FileNotFoundError:
        return False, "Not found"
    except Exception as e:
        return False, str(e)

def check_path_exists(path, name):
    """Check if a path exists"""
    exists = Path(path).exists()
    return exists, "Exists" if exists else "Not found"

def health_check_all():
    checks = []
    
    print("🔧 Zendra Toolkit Health Check")
    print("=" * 40)
    
    # Check core tools
    tools = [
        ("ssh", None),
        ("adb", None),
        ("git", None),
        ("node", None),
        ("python3", None),
    ]
    
    print("\n📦 Core Executables:")
    for name, path in tools:
        healthy, msg = check_executable(name, path)
        marker = "✅" if healthy else "❌"
        print(f"  {marker} {name}: {msg}")
        checks.append((name, healthy))
    
    # Check skill directories
    print("\n📚 Skills Directory:")
    if SKILLS_DIR.exists():
        skills = list(SKILLS_DIR.glob("*"))
        print(f"  ✅ Skills directory exists ({len(skills)} skills)")
        checks.append(("skills", True))
    else:
        print(f"  ❌ Skills directory not found")
        checks.append(("skills", False))
    
    # Check workspace files
    print("\n📁 Workspace Files:")
    workspace_checks = [
        ("MEMORY.md", TOOLS_DIR / "MEMORY.md"),
        ("HEARTBEAT.md", TOOLS_DIR / "HEARTBEAT.md"),
        ("AGENTS.md", TOOLS_DIR / "AGENTS.md"),
    ]
    
    for name, path in workspace_checks:
        healthy, msg = check_path_exists(str(path), name)
        marker = "✅" if healthy else "❌"
        print(f"  {marker} {name}: {msg}")
        checks.append((name, healthy))
    
    # Summary
    print("\n" + "=" * 40)
    passed = sum(1 for _, h in checks if h)
    total = len(checks)
    print(f"Health Check: {passed}/{total} passed")
    
    if passed == total:
        print("🎉 All systems operational!")
    else:
        failed = [name for name, h in checks if not h]
        print(f"⚠️  Issues found: {', '.join(failed)}")
        print("   Run 'tool-setup.sh --auto-fix' to resolve common issues")

def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--all":
        health_check_all()
    else:
        print("Usage: health-check.py [--all]")
        print("  --all: Run full health audit")

if __name__ == "__main__":
    main()
