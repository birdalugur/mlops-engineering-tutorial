#!/usr/bin/env python3
"""Sayfa envanteri, ön yüz, görsel ve yasak ifadeleri denetler."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "authoring"))

from catalog import EK_PAGES, MODULES  # noqa: E402

DOCS = ROOT / "docs"
BANNED = re.compile(
    r"\b(TODO|TBD|lorem ipsum|placeholder|yakında eklenecek|bu bölüm hazırlanıyor|içerik eklenecek)\b",
    re.IGNORECASE,
)
FENCE = re.compile(r"```.*?```", re.DOTALL)
FRONT = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)


def words(text: str) -> int:
    body = FRONT.sub("", text, count=1)
    body = FENCE.sub(" ", body)
    body = re.sub(r"[#>*`\-\[\]\(\)!]", " ", body)
    return len(re.findall(r"\w+", body, flags=re.UNICODE))


def main() -> int:
    errors: list[str] = []
    expected: list[Path] = [DOCS / "index.md", DOCS / "nasil-kullanilir.md"]
    for module in MODULES:
        for filename, _title in module["pages"]:
            expected.append(DOCS / module["dir"] / filename)
    for rel, _title in EK_PAGES:
        expected.append(DOCS / rel)

    module_mermaid: dict[str, int] = {}
    module_svg: dict[str, set[str]] = {}

    for path in expected:
        if not path.exists():
            errors.append(f"eksik dosya: {path.relative_to(ROOT)}")
            continue
        text = path.read_text(encoding="utf-8")
        if not FRONT.search(text):
            errors.append(f"ön yüz yok: {path.relative_to(ROOT)}")
        elif "title:" not in text.split("---", 2)[1] or "description:" not in text.split("---", 2)[1]:
            errors.append(f"title/description eksik: {path.relative_to(ROOT)}")
        if BANNED.search(text):
            errors.append(f"yasak ifade: {path.relative_to(ROOT)}")
        count = words(text)
        if count < 220:
            errors.append(f"çok kısa ({count} kelime): {path.relative_to(ROOT)}")
        mermaids = len(re.findall(r"```mermaid", text))
        svgs = set(re.findall(r"assets/svg/([A-Za-z0-9._-]+\.svg)", text))
        if mermaids < 1 and not svgs and "```" not in text:
            errors.append(f"görsel yok: {path.relative_to(ROOT)}")
        if mermaids < 1 and not svgs:
            errors.append(f"mermaid veya svg yok: {path.relative_to(ROOT)}")
        for module in MODULES:
            if module["dir"] in path.parts:
                module_mermaid[module["dir"]] = module_mermaid.get(module["dir"], 0) + mermaids
                module_svg.setdefault(module["dir"], set()).update(svgs)

    for module in MODULES:
        directory = module["dir"]
        if module_mermaid.get(directory, 0) < 3:
            errors.append(f"{directory}: mermaid < 3 ({module_mermaid.get(directory, 0)})")
        if len(module_svg.get(directory, set())) < 3:
            errors.append(f"{directory}: svg < 3 ({len(module_svg.get(directory, set()))})")

    referenced = set()
    for path in DOCS.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        for name in re.findall(r"assets/svg/([A-Za-z0-9._-]+\.svg)", text):
            referenced.add(name)
            if not (DOCS / "assets" / "svg" / name).exists() and not (DOCS / "assets" / name).exists():
                target = DOCS / "assets" / "svg" / name
                if not target.exists():
                    errors.append(f"svg yok {name} <- {path.relative_to(ROOT)}")
    orphans = [
        p.name
        for p in (DOCS / "assets" / "svg").glob("s*.svg")
        if p.name not in referenced and not p.name.endswith("-banner.svg") and not p.name.endswith("-konum.svg")
    ]
    # Banner ve konum dahil hepsi bir sayfada geçmeli.
    for path in (DOCS / "assets" / "svg").glob("*.svg"):
        if path.name not in referenced and path.name.startswith("s"):
            errors.append(f"başvurulmayan svg: {path.name}")

    print(f"{len(expected)} sayfa tarandı, hata: {len(errors)}")
    for item in errors:
        print(item)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
