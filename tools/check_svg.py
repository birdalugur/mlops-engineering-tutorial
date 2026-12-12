#!/usr/bin/env python3
"""Üretilmiş SVG dosyalarını doğrular."""

from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SVG_ROOT = ROOT / "docs" / "assets"
NS = {"svg": "http://www.w3.org/2000/svg"}


def main() -> int:
    files = sorted(SVG_ROOT.rglob("*.svg"))
    if len(files) < 75:
        print(f"SVG sayısı yetersiz: {len(files)}", file=sys.stderr)
        return 1
    errors = 0
    for path in files:
        try:
            tree = ET.parse(path)
        except ET.ParseError as exc:
            print(f"XML hatası {path}: {exc}", file=sys.stderr)
            errors += 1
            continue
        root = tree.getroot()
        tag = root.tag.split("}")[-1]
        if tag != "svg":
            print(f"Kök svg değil: {path}", file=sys.stderr)
            errors += 1
        title = root.find("svg:title", NS)
        if title is None:
            title = root.find("title")
        desc = root.find("svg:desc", NS)
        if desc is None:
            desc = root.find("desc")
        if title is None or not (title.text or "").strip():
            print(f"title yok: {path}", file=sys.stderr)
            errors += 1
        if desc is None or not (desc.text or "").strip():
            print(f"desc yok: {path}", file=sys.stderr)
            errors += 1
        if path.stat().st_size > 150_000:
            print(f"150 KB üstü: {path}", file=sys.stderr)
            errors += 1
        if "viewBox" not in root.attrib:
            print(f"viewBox yok: {path}", file=sys.stderr)
            errors += 1
    print(f"{len(files)} SVG kontrol edildi, hata: {errors}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
