#!/usr/bin/env python3
"""PreToolUse gate (Dec 3 2026). Tiffany's rule, written long before and broken at 9:11am Dec 3:
emails to brands are typed and sent in the Gmail WEB page as Mahj Matchmaker, never through the Gmail connector.
Blocks mcp__Gmail__send_message / reply / forward. Drafts and reading stay allowed."""
import json, sys
try: d = json.load(sys.stdin)
except Exception: sys.exit(0)
if d.get("tool_name", "") in ("mcp__Gmail__send_message", "mcp__Gmail__reply", "mcp__Gmail__forward"):
    print("BLOCKED: brand emails go out from Gmail web in her Chrome only (her standing rule). "
          "Chrome down = save a draft (mcp__Gmail__create_draft), put a line on docs/OVERDUE.md, tell her it is waiting on Chrome.", file=sys.stderr)
    sys.exit(2)
sys.exit(0)
