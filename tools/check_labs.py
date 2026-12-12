#!/usr/bin/env python3
"""Lab YAML, Dockerfile ve Python dosyalarının sözdizimini denetler."""

from __future__ import annotations

import ast
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
TARGETS = [ROOT / "labs", ROOT / "capstone"]


def main() -> int:
    errors = 0
    py_files = []
    yml_files = []
    dockerfiles = []
    for base in TARGETS:
        py_files.extend(base.rglob("*.py"))
        yml_files.extend(base.rglob("*.yml"))
        yml_files.extend(base.rglob("*.yaml"))
        dockerfiles.extend(base.rglob("Dockerfile"))
    for path in py_files:
        try:
            ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        except SyntaxError as exc:
            print(f"python {path}: {exc}")
            errors += 1
    for path in yml_files:
        try:
            yaml.safe_load(path.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            print(f"yaml {path}: {exc}")
            errors += 1
    for path in dockerfiles:
        text = path.read_text(encoding="utf-8")
        if "FROM " not in text:
            print(f"dockerfile FROM yok: {path}")
            errors += 1
    print(f"lab dosyaları py={len(py_files)} yaml={len(yml_files)} docker={len(dockerfiles)} hata={errors}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
