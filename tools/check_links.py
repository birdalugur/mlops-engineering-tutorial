#!/usr/bin/env python3
"""Göreli Markdown ve görsel bağlantılarını dosya sisteminde çözer."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
LINK = re.compile(r"\[[^\]]+\]\(([^)\s]+)\)")
IMG = re.compile(r"!\[[^\]]*\]\(([^)\s]+)\)")


def strip_code(text: str) -> str:
    return re.sub(r"```.*?```", "", text, flags=re.DOTALL)


def main() -> int:
    errors = 0
    for path in DOCS.rglob("*.md"):
        text = strip_code(path.read_text(encoding="utf-8"))
        for match in list(LINK.finditer(text)) + list(IMG.finditer(text)):
            target = match.group(1).split("#", 1)[0].strip()
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            if target.startswith("/"):
                print(f"mutlak site yolu {path}: {target}")
                errors += 1
                continue
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                print(f"kırık bağlantı {path.relative_to(ROOT)} -> {target}")
                errors += 1
    print(f"bağlantı hataları: {errors}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
