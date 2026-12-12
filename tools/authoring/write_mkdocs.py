#!/usr/bin/env python3
"""catalog.py dosyasından mkdocs.yml üretir."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "authoring"))

from catalog import EK_PAGES, GROUPS, MODULES  # noqa: E402

HEADER = """site_name: MLOps Engineering — Türkçe Tutorial
site_description: Üretim odaklı MLOps, LLMOps ve ML Platform Engineering eğitimi
site_url: https://birdalugur.github.io/mlops-engineering-tutorial/
repo_url: https://github.com/birdalugur/mlops-engineering-tutorial
repo_name: birdalugur/mlops-engineering-tutorial
edit_uri: edit/main/docs/
copyright: İçerik CC BY-SA 4.0 · Kod MIT

theme:
  name: material
  language: tr
  logo: assets/svg/logo.svg
  favicon: assets/favicon.svg
  palette:
    - media: "(prefers-color-scheme: light)"
      scheme: default
      primary: indigo
      accent: deep orange
      toggle:
        icon: material/weather-night
        name: Koyu moda geç
    - media: "(prefers-color-scheme: dark)"
      scheme: slate
      primary: indigo
      accent: deep orange
      toggle:
        icon: material/weather-sunny
        name: Açık moda geç
  features:
    - navigation.tabs
    - navigation.tabs.sticky
    - navigation.sections
    - navigation.path
    - navigation.indexes
    - navigation.top
    - navigation.footer
    - toc.follow
    - search.suggest
    - search.highlight
    - content.code.copy
    - content.code.annotate
    - content.tabs.link
    - content.action.edit

plugins:
  - search:
      lang: tr

markdown_extensions:
  - admonition
  - attr_list
  - md_in_html
  - def_list
  - footnotes
  - tables
  - toc:
      permalink: true
  - pymdownx.details
  - pymdownx.highlight:
      anchor_linenums: true
  - pymdownx.inlinehilite
  - pymdownx.snippets:
      base_path:
        - docs/includes
  - pymdownx.tabbed:
      alternate_style: true
  - pymdownx.tasklist:
      custom_checkbox: true
  - pymdownx.superfences:
      custom_fences:
        - name: mermaid
          class: mermaid
          format: !!python/name:pymdownx.superfences.fence_code_format
  - pymdownx.emoji:
      emoji_index: !!python/name:material.extensions.emoji.twemoji
      emoji_generator: !!python/name:material.extensions.emoji.to_svg
  - abbr

extra_css:
  - stylesheets/extra.css

extra_javascript:
  - javascripts/mermaid-zoom.js
  - javascripts/inline-svg.js
  - javascripts/progress.js

extra:
  social:
    - icon: fontawesome/brands/github
      link: https://github.com/birdalugur/mlops-engineering-tutorial

exclude_docs: |
  includes/**

validation:
  omitted_files: warn
  absolute_links: warn
  unrecognized_links: warn
  anchors: warn

nav:
  - Ana Sayfa: index.md
  - Nasıl Kullanılır: nasil-kullanilir.md
"""


def quote(title: str) -> str:
    if any(ch in title for ch in ":#{}[]&*?|>%@`"):
        return '"' + title.replace('"', '\\"') + '"'
    return title


def build() -> str:
    lines = [HEADER.rstrip(), ""]
    grouped: dict[str, list] = {name: [] for name in GROUPS}
    for module in MODULES:
        grouped[module["group"]].append(module)
    for name in GROUPS:
        if name == "Ek":
            continue
        lines.append(f"  - {quote(name)}:")
        for module in grouped[name]:
            lines.append(f"    - {quote(module['title'])}:")
            for filename, title in module["pages"]:
                path = f"{module['dir']}/{filename}"
                if filename == "index.md":
                    lines.append(f"      - {path}")
                else:
                    lines.append(f"      - {quote(title)}: {path}")
    lines.append("  - Ek:")
    lines.append("    - ek/sozluk.md")
    lines.append("    - Kaynaklar: ek/kaynaklar.md")
    lines.append("    - Sık sorulan sorular: ek/sss.md")
    lines.append("    - Sürüm tablosu: ek/surum-tablosu.md")
    lines.append("    - Şablonlar: ek/sablonlar.md")
    lines.append("    - Şekil dizini: ek/gorseller.md")
    lines.append("    - Cheat sheet'ler:")
    for path, title in EK_PAGES:
        if not path.startswith("ek/cheatsheets/"):
            continue
        if path.endswith("index.md"):
            lines.append(f"      - {path}")
        else:
            lines.append(f"      - {quote(title)}: {path}")
    lines.append("    - Karşılaştırma:")
    for path, title in EK_PAGES:
        if not path.startswith("ek/karsilastirma/"):
            continue
        if path.endswith("index.md"):
            lines.append(f"      - {path}")
        else:
            lines.append(f"      - {quote(title)}: {path}")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    target = ROOT / "mkdocs.yml"
    target.write_text(build(), encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
