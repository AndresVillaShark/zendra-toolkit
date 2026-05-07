#!/usr/bin/env python3
"""
smart-search.py - Enhanced memory retrieval with semantic scoring
"""

import json
import sys
from pathlib import Path

MEMORY_FILE = Path("/home/morpheus/.openclaw/workspace/MEMORY.md")
DAILY_NOTES_DIR = Path("/home/morpheus/.openclaw/workspace/memory")

def smart_search(query, min_score=0.5, max_results=10, context=None):
    """
    Search memory with context-awareness and relevance scoring.
    
    Args:
        query: Search query string
        min_score: Minimum relevance score (0.0-1.0)
        max_results: Maximum results to return
        context: List of context keywords for boosting relevance
    
    Returns:
        List of (score, match) tuples ranked by relevance
    """
    results = []
    
    # Load memory.md
    if MEMORY_FILE.exists():
        content = MEMORY_FILE.read_text()
        # Simple keyword-based scoring (can be enhanced with embeddings)
        query_words = query.lower().split()
        for i, line in enumerate(content.split('\n')):
            score = sum(1 for word in query_words if word in line.lower())
            if score > 0:
                # Boost if context matches
                if context:
                    context_matches = sum(1 for ctx in context if ctx in line.lower())
                    score += context_matches * 0.5
                
                results.append((score, f"MEMORY.md:{i+1}", line.strip()))
    
    # Load daily notes
    if DAILY_NOTES_DIR.exists():
        for daily_file in sorted(DAILY_NOTES_DIR.glob("*.md"), reverse=True):
            if daily_file.is_file():
                content = daily_file.read_text()
                query_words = query.lower().split()
                for i, line in enumerate(content.split('\n')):
                    score = sum(1 for word in query_words if word in line.lower())
                    if score > 0:
                        results.append((score, f"{daily_file.name}:{i+1}", line.strip()))
    
    # Sort by score (descending)
    results.sort(key=lambda x: x[0], reverse=True)
    
    # Filter and limit
    return [(score, loc, text) for score, loc, text in results if score >= min_score][:max_results]

def main():
    if len(sys.argv) < 2:
        print("Usage: smart-search.py <query> [--min-score 0.5] [--max-results 10] [--context 'keyword1,keyword2']")
        print("\nExample: smart-search.py 'email setup' --min-score 0.7 --context 'smtp,himalaya'")
        sys.exit(1)
    
    query = sys.argv[1]
    min_score = 0.5
    max_results = 10
    context = None
    
    # Parse arguments
    i = 2
    while i < len(sys.argv):
        if sys.argv[i] == "--min-score":
            min_score = float(sys.argv[i+1])
            i += 2
        elif sys.argv[i] == "--max-results":
            max_results = int(sys.argv[i+1])
            i += 2
        elif sys.argv[i] == "--context":
            context = sys.argv[i+1].split(",")
            i += 2
        else:
            i += 1
    
    results = smart_search(query, min_score, max_results, context)
    
    if not results:
        print("No relevant memories found.")
        sys.exit(0)
    
    print(f"\n🔍 Found {len(results)} relevant memories for: '{query}'\n")
    for score, location, text in results:
        print(f"[{score:.1f}] {location}")
        print(f"    {text}\n")

if __name__ == "__main__":
    main()
