#!/usr/bin/env python3
"""Structural checks for the OpenCode port of the OpenAEO skill.

No dependencies. Run from anywhere: python3 scripts/validate_port.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "openaeo"
SKILL = SKILL_DIR / "SKILL.md"

FORBIDDEN = [
    "claude plugin",
    "/plugin marketplace",
    "/plugin install",
    "/openaeo:openaeo",
    "claude -p",
    "CLAUDE.md",
    "claude mcp add",
]


def main() -> int:
    ok = True

    def check(label: str, condition: bool, detail: str = "") -> None:
        nonlocal ok
        print(f"{'PASS' if condition else 'FAIL'}  {label}{(' — ' + detail) if detail else ''}")
        ok = ok and condition

    text = SKILL.read_text(encoding="utf-8") if SKILL.exists() else ""
    check("SKILL.md exists at skills/openaeo/", bool(text))

    fm = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    check("YAML frontmatter parses (delimited block)", bool(fm))
    frontmatter = fm.group(1) if fm else ""
    fields = dict(
        (k.strip(), v.strip())
        for line in frontmatter.splitlines()
        if ":" in line
        for k, v in [line.split(":", 1)]
    )
    check("name == directory name", fields.get("name") == "openaeo", repr(fields.get("name")))
    desc = fields.get("description", "").strip('>-" ')
    check("description starts with Use when", desc.startswith("Use when"))
    check("description >= 20 chars", len(desc) >= 20, f"{len(desc)} chars")
    check("frontmatter has only name and description", set(fields) == {"name", "description"}, ", ".join(sorted(fields)))

    refs = set(re.findall(r"`((?:references|scripts)/[^`]+)`", text))
    missing = [r for r in sorted(refs) if not (SKILL_DIR / r).exists()]
    check("every referenced path exists", not missing, ", ".join(missing) or f"{len(refs)} paths")

    all_skill_files = [p for p in SKILL_DIR.rglob("*") if p.is_file()]
    hits = []
    for p in all_skill_files:
        try:
            body = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for needle in FORBIDDEN:
            if needle in body:
                hits.append(f"{p.relative_to(ROOT)}: {needle}")
    check("no Claude Code–only commands remain", not hits, "; ".join(hits))

    example = ROOT / "opencode.json.example"
    try:
        json.loads(example.read_text(encoding="utf-8"))
        check("opencode.json.example is valid JSON", True)
    except (OSError, json.JSONDecodeError) as e:
        check("opencode.json.example is valid JSON", False, str(e))

    knowledge = ROOT / "knowledge"
    count = len([p for p in knowledge.rglob("*") if p.is_file()]) if knowledge.exists() else 0
    check("knowledge base preserved", count >= 30, f"{count} files")

    print(f"\n{'ALL CHECKS PASSED' if ok else 'CHECKS FAILED'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
