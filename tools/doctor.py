#!/usr/bin/env python3
"""Lab ortamını kontrol eder. Eksik araç 0 dışı koda düşer."""

from __future__ import annotations

import shutil
import subprocess
import sys


def run(cmd: list[str]) -> str:
    try:
        out = subprocess.run(cmd, check=False, capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return f"çalışmadı ({exc})"
    text = (out.stdout or out.stderr or "").strip().splitlines()
    return text[0] if text else f"çıkış {out.returncode}"


def main() -> int:
    checks = [
        ("python3", ["python3", "--version"], True),
        ("uv", ["uv", "--version"], False),
        ("git", ["git", "--version"], True),
        ("docker", ["docker", "--version"], False),
        ("kubectl", ["kubectl", "version", "--client"], False),
        ("helm", ["helm", "version", "--short"], False),
        ("kind", ["kind", "version"], False),
    ]
    failed = 0
    print("MLOps lab doctor")
    for name, cmd, required in checks:
        if shutil.which(cmd[0]) is None:
            status = "EKSİK"
            if required:
                failed += 1
        else:
            status = run(cmd)
        print(f"  {name:10} {status}")
    print("zorunlu araçlar tamam" if failed == 0 else "zorunlu araç eksik")
    return failed


if __name__ == "__main__":
    raise SystemExit(main())
