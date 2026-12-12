"""Pytest, lab paketlerini kök dizinden içe aktarabilsin."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PATHS = [
    ROOT / "labs" / "02-temeller" / "src",
    ROOT / "labs" / "04-veri",
    ROOT / "labs" / "05-feast",
    ROOT / "labs" / "07-orkestrasyon" / "dagster",
    ROOT / "labs" / "08-registry",
    ROOT / "labs" / "10-serving" / "fastapi",
    ROOT / "labs" / "12-monitoring",
    ROOT / "labs" / "15-platform",
    ROOT / "labs" / "16-gpu",
    ROOT / "labs" / "17-rag",
    ROOT / "labs" / "19-agent",
    ROOT / "capstone" / "starter",
    ROOT / "capstone" / "reference",
]
for path in PATHS:
    sys.path.insert(0, str(path))
