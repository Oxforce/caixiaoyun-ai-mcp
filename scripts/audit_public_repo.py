#!/usr/bin/env python3
"""Offline audit script for Oxforce/caixiaoyun-ai-mcp public docs repository."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = [
    "README.md",
    "README_EN.md",
    "LICENSE",
    "SECURITY.md",
    "CHANGELOG.md",
    "glama.json",
    "server.json",
    "assets/icon-128.png",
    "assets/icon-512.png",
]
FORBIDDEN_SECRETS = ("cxy_mcp_", "sk-", "AKIA", "gho_", "ghp_", "-----BEGIN")
FORBIDDEN_SUPERLATIVES = ("第一", "首个", "领先", "最权威", "全网唯一")
STANDALONE_XIAOYUN = re.compile(r"(?<!财)小云")


def main() -> int:
    errors = []
    for rel in REQUIRED:
        if not (ROOT / rel).is_file():
            errors.append(f"Missing required file: {rel}")

    for jf in ("glama.json", "server.json", "examples/cursor.json", "examples/generic-streamable-http.json"):
        p = ROOT / jf
        if p.is_file():
            try:
                json.loads(p.read_text(encoding="utf-8"))
            except Exception as exc:
                errors.append(f"Invalid JSON {jf}: {exc}")

    for png in ("assets/icon-128.png", "assets/icon-512.png"):
        p = ROOT / png
        if p.is_file() and not p.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"):
            errors.append(f"Invalid PNG header: {png}")

    for p in ROOT.rglob("*"):
        if not p.is_file() or ".git" in p.parts or p.suffix in (".png", ".jpg", ".jpeg", ".webp"):
            continue
        if p.name == "audit_public_repo.py":
            continue
        txt = p.read_text(encoding="utf-8", errors="ignore")
        for s in FORBIDDEN_SECRETS:
            if s in txt:
                errors.append(f"Secret pattern {s!r} found in {p.relative_to(ROOT)}")
        for w in FORBIDDEN_SUPERLATIVES:
            if w in txt:
                errors.append(f"Forbidden superlative {w!r} found in {p.relative_to(ROOT)}")
        if STANDALONE_XIAOYUN.search(txt):
            errors.append(f"Forbidden standalone name found in {p.relative_to(ROOT)}")

    if errors:
        for e in errors:
            print("ERROR:", e, file=sys.stderr)
        return 1
    print("OK: all public repository checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
