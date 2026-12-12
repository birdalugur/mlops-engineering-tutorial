"""Küçük, temaya uyumlu SVG çizim kiti.

Üretilen dosyalar hem tek başına (açık kart) hem de sitede satır içi
gömüldüğünde koyu/açık tema değişkenleriyle okunur. İşaretçi kimlikleri
dosya bazında benzersizdir; bir sayfada birden çok SVG gömülünce çakışmaz.
"""

from __future__ import annotations

import html
from pathlib import Path

INDIGO = "#3F51B5"
INDIGO_DARK = "#283593"
CYAN = "#00838F"
ORANGE = "#E64A19"
GREEN = "#2E7D32"
AMBER = "#F9A825"
RED = "#C62828"
PURPLE = "#5E35B1"
TEAL = "#00695C"
SLATE = "#455A64"
BLUE = "#1565C0"

PALETTE = [INDIGO, CYAN, ORANGE, GREEN, PURPLE, BLUE, TEAL, SLATE]

STYLE = """
<style>
  .d-bg { fill: var(--diagram-bg, #F6F7FB); }
  .d-fg { fill: var(--diagram-fg, #1B2437); }
  .d-muted { fill: var(--diagram-muted, #4A5568); }
  .d-line { stroke: var(--diagram-line, #C5CDD8); }
  .d-cardstroke { stroke: var(--diagram-stroke, #D5DBE6); }
  text { font-family: Inter, Roboto, "Segoe UI", system-ui, sans-serif; }
  @media (prefers-color-scheme: dark) {
    svg:not(.svg-inline) .d-bg { fill: #1B2130; }
    svg:not(.svg-inline) .d-fg { fill: #E8EAF0; }
    svg:not(.svg-inline) .d-muted { fill: #C5CAD6; }
    svg:not(.svg-inline) .d-line { stroke: #3A4458; }
    svg:not(.svg-inline) .d-cardstroke { stroke: #3A4458; }
  }
</style>
"""


def esc(value: str) -> str:
    return html.escape(value, quote=True)


class Drawing:
    def __init__(self, width: int, height: int, title: str, desc: str, uid: str):
        self.w = width
        self.h = height
        self.title = title
        self.desc = desc
        self.uid = uid
        self.els: list[str] = []

    def _add(self, element: str) -> None:
        self.els.append(element)

    def rect(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        fill: str,
        rx: float = 12,
        stroke: str = "none",
        sw: float = 0,
        cls: str = "",
        opacity: float = 1,
    ) -> None:
        klass = f' class="{cls}"' if cls else ""
        op = f' opacity="{opacity}"' if opacity != 1 else ""
        self._add(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{op}{klass}/>'
        )

    def circle(self, cx: float, cy: float, r: float, fill: str, stroke: str = "none", sw: float = 0) -> None:
        self._add(
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
        )

    def line(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        stroke: str = "#90A4AE",
        sw: float = 2,
        marker: bool = False,
        dash: str = "",
    ) -> None:
        mark = f' marker-end="url(#{self.uid}-arrow)"' if marker else ""
        dashed = f' stroke-dasharray="{dash}"' if dash else ""
        self._add(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" '
            f'stroke-width="{sw}" stroke-linecap="round"{dashed}{mark}/>'
        )

    def polygon(self, points: list[tuple[float, float]], fill: str, stroke: str = "none", sw: float = 1, opacity: float = 1) -> None:
        pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
        op = f' opacity="{opacity}"' if opacity != 1 else ""
        self._add(f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{op}/>')

    def text(
        self,
        x: float,
        y: float,
        value: str,
        size: int = 16,
        fill: str | None = None,
        cls: str = "d-fg",
        weight: int = 500,
        anchor: str = "start",
    ) -> None:
        fill_attr = f' fill="{fill}"' if fill else ""
        klass = f' class="{cls}"' if cls else ""
        self._add(
            f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}"{fill_attr}{klass}>{esc(value)}</text>'
        )

    def wrap(
        self,
        x: float,
        y: float,
        value: str,
        width: float,
        size: int = 15,
        fill: str | None = None,
        cls: str = "d-fg",
        weight: int = 500,
        anchor: str = "start",
        line_h: int | None = None,
    ) -> int:
        line_h = line_h or (size + 6)
        max_chars = max(8, int(width / (size * 0.55)))
        lines: list[str] = []
        current = ""
        for word in value.split():
            trial = (current + " " + word).strip()
            if len(trial) <= max_chars:
                current = trial
            else:
                if current:
                    lines.append(current)
                current = word
        if current:
            lines.append(current)
        for index, line in enumerate(lines):
            self.text(x, y + index * line_h, line, size=size, fill=fill, cls=cls, weight=weight, anchor=anchor)
        return len(lines) * line_h

    def card_bg(self) -> None:
        self.rect(0, 0, self.w, self.h, "#F6F7FB", rx=0, cls="d-bg")
        self.rect(8, 8, self.w - 16, self.h - 16, "none", rx=16, stroke="#D5DBE6", sw=1.5, cls="d-cardstroke")

    def header(self, title: str, subtitle: str = "") -> None:
        self.text(40, 48, title, size=26, weight=700)
        if subtitle:
            self.text(40, 76, subtitle, size=15, cls="d-muted", weight=400)

    def footer(self, note: str = "MLOps Engineering — Türkçe Tutorial") -> None:
        self.text(40, self.h - 24, note, size=13, cls="d-muted")

    def chip(self, x: float, y: float, label: str, fill: str) -> None:
        width = max(88, 12 + len(label) * 8.2)
        self.rect(x, y, width, 28, fill, rx=14)
        self.text(x + width / 2, y + 19, label, size=13, fill="#FFFFFF", cls="", weight=700, anchor="middle")

    def node(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        sub: str = "",
        fill: str = INDIGO,
    ) -> None:
        self.rect(x, y, w, h, fill, rx=14)
        cx = x + w / 2
        if sub:
            self.text(cx, y + h / 2 - 2, title, size=16, fill="#FFFFFF", cls="", weight=700, anchor="middle")
            self.wrap(cx, y + h / 2 + 20, sub, w - 24, size=13, fill="#E8EAF6", cls="", weight=400, anchor="middle")
        else:
            self.text(cx, y + h / 2 + 6, title, size=16, fill="#FFFFFF", cls="", weight=700, anchor="middle")

    def render(self) -> str:
        body = "\n  ".join(self.els)
        return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" role="img">
  <title>{esc(self.title)}</title>
  <desc>{esc(self.desc)}</desc>
  <defs>
    <marker id="{self.uid}-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#3F51B5"/>
    </marker>
  </defs>
  {STYLE}
  {body}
</svg>
"""

    def save(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        data = self.render()
        path.write_text(data, encoding="utf-8")
        size = path.stat().st_size
        if size > 150_000:
            raise SystemExit(f"SVG 150 KB sınırını aşıyor: {path} ({size} bayt)")
        if "ç" in self.title or "ğ" in self.title or "ı" in self.title or "ö" in self.title or "ş" in self.title or "ü" in self.title:
            if not any(ch in data for ch in "çğıöşüÇĞİÖŞÜ"):
                raise SystemExit(f"Türkçe karakter kayboldu: {path}")
