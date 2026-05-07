#!/bin/bash
#
# tool-setup.sh - Quick setup for Zendra Toolkit
#

set -e

echo "🛠️  Zendra Toolkit Setup"
echo "========================"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3."
    exit 1
fi

# Check required executables
echo "📦 Checking dependencies..."
for cmd in ssh git node; do
    if command -v $cmd &> /dev/null; then
        echo "  ✅ $cmd"
    else
        echo "  ⚠️  $cmd (optional for some features)"
    fi
done

# Create memory directories
echo ""
echo "📁 Setting up directories..."
mkdir -p ~/.openclaw/workspace/memory
echo "  ✅ Memory directory exists"

# Make scripts executable
echo ""
echo "🔧 Making scripts executable..."
chmod +x src/memory/smart-search.py
chmod +x src/tasks/task-queue.py
chmod +x src/learning/capture.py
chmod +x src/tools/health-check.py
echo "  ✅ Scripts are executable"

# Run initial health check
echo ""
echo "🏥 Running health check..."
python3 src/tools/health-check.py --all

echo ""
echo "========================"
echo "🎉 Setup complete!"
echo ""
echo "Quick Start:"
echo "  python3 src/memory/smart-search.py 'your search query'"
echo "  python3 src/tasks/task-queue.py list"
echo "  python3 src/learning/capture.py 'Lesson learned' --context 'tag'"
echo ""
