"""Müfredattaki infografikler için yerleşim fonksiyonları."""

from __future__ import annotations

import math
from pathlib import Path

from svgkit import (
    AMBER,
    BLUE,
    CYAN,
    GREEN,
    INDIGO,
    ORANGE,
    PALETTE,
    PURPLE,
    RED,
    SLATE,
    TEAL,
    Drawing,
)

OUT = Path(__file__).resolve().parents[2] / "docs" / "assets" / "svg"


def _canvas(name: str, title: str, desc: str, w: int = 1200, h: int = 680) -> Drawing:
    return Drawing(w, h, title, desc, uid=name.replace("-", ""))


def save(drawing: Drawing, name: str) -> None:
    drawing.save(OUT / name)


def banner(num: str, title: str, level: str, hours: str, blurb: str) -> None:
    name = f"s{num}-banner"
    d = _canvas(name, f"Modül {num} — {title}", blurb, h=300)
    d.card_bg()
    d.rect(8, 8, 16, 284, INDIGO, rx=8)
    d.text(52, 78, f"MODÜL {num}", size=15, fill=INDIGO, cls="", weight=700)
    d.wrap(52, 124, title, 900, size=34, weight=700, line_h=40)
    d.chip(52, 210, level, CYAN)
    d.chip(52 + 16 + len(level) * 8.2, 210, hours, ORANGE)
    d.wrap(52, 268, blurb, 1080, size=15, cls="d-muted", line_h=20)
    save(d, f"{name}.svg")


def konum(num: str, title: str, stage_index: int) -> None:
    name = f"s{num}-konum"
    stages = [
        "00–03 Temel",
        "04–06 Veri",
        "07–09 Hat",
        "10–11 Sunum",
        "12–14 Güven",
        "15–16 Platform",
        "17–19 LLM",
        "20–21 Kariyer",
    ]
    d = _canvas(name, f"Modül {num} yaşam döngüsündeki yeri", f"{title} vurgulanmış kurs haritası", h=240)
    d.card_bg()
    d.text(36, 46, "Büyük resim — bu modül nerede?", size=22, weight=700)
    d.text(36, 74, f"Modül {num}: {title}", size=14, cls="d-muted")
    gap = 12
    box_w = (1200 - 72 - gap * (len(stages) - 1)) / len(stages)
    y = 110
    for i, label in enumerate(stages):
        x = 36 + i * (box_w + gap)
        fill = ORANGE if i == stage_index else INDIGO
        d.rect(x, y, box_w, 70, fill, rx=12)
        d.wrap(x + box_w / 2, y + 30, label, box_w - 12, size=13, fill="#FFFFFF", cls="", weight=700, anchor="middle", line_h=16)
        if i < len(stages) - 1:
            d.line(x + box_w, y + 35, x + box_w + gap, y + 35, stroke="#90A4AE", sw=2)
    d.footer("Vurgulu durak, bu modülün öğrettiği yetkinliği gösterir.")
    save(d, f"{name}.svg")


def flow(name: str, title: str, subtitle: str, desc: str, steps: list[tuple[str, str]], note: str = "") -> None:
    d = _canvas(name, title, desc, h=520 if len(steps) > 5 else 420)
    d.card_bg()
    d.header(title, subtitle)
    top = steps[:5]
    bottom = steps[5:]
    _flow_row(d, top, y=130)
    if bottom:
        _flow_row(d, bottom, y=290, offset=1)
        d.text(600, 270, "devam", size=13, fill=SLATE, cls="", anchor="middle")
    d.footer(note or desc)
    save(d, f"{name}.svg")


def _flow_row(d: Drawing, steps: list[tuple[str, str]], y: float, offset: int = 0) -> None:
    n = len(steps)
    box_w = 180
    gap = 36
    total = n * box_w + (n - 1) * gap
    x = (1200 - total) / 2
    for i, (label, sub) in enumerate(steps):
        d.node(x, y, box_w, 88, label, sub, fill=PALETTE[(i + offset) % len(PALETTE)])
        if i:
            d.line(x - gap + 4, y + 44, x - 2, y + 44, stroke=INDIGO, sw=2.4, marker=True)
        x += box_w + gap


def columns(name: str, title: str, subtitle: str, desc: str, left_title: str, right_title: str, left: list[str], right: list[str], left_color: str = RED, right_color: str = GREEN) -> None:
    d = _canvas(name, title, desc, h=560)
    d.card_bg()
    d.header(title, subtitle)
    d.rect(40, 110, 540, 400, left_color, rx=16, opacity=0.12)
    d.rect(620, 110, 540, 400, right_color, rx=16, opacity=0.12)
    d.rect(40, 110, 540, 48, left_color, rx=16)
    d.rect(40, 142, 540, 16, left_color, rx=0)
    d.rect(620, 110, 540, 48, right_color, rx=16)
    d.rect(620, 142, 540, 16, right_color, rx=0)
    d.text(310, 142, left_title, size=18, fill="#FFFFFF", cls="", weight=700, anchor="middle")
    d.text(890, 142, right_title, size=18, fill="#FFFFFF", cls="", weight=700, anchor="middle")
    y = 190
    for item in left:
        d.circle(68, y - 4, 6, left_color)
        d.wrap(84, y, item, 470, size=15, line_h=18)
        y += 48
    y = 190
    for item in right:
        d.circle(648, y - 4, 6, right_color)
        d.wrap(664, y, item, 470, size=15, line_h=18)
        y += 48
    d.footer(desc)
    save(d, f"{name}.svg")


def matrix(name: str, title: str, subtitle: str, desc: str, headers: list[str], rows: list[list[str]]) -> None:
    d = _canvas(name, title, desc, h=120 + 48 + len(rows) * 52 + 40)
    d.card_bg()
    d.header(title, subtitle)
    cols = len(headers)
    table_w = 1120
    col_w = table_w / cols
    x0, y0 = 40, 110
    d.rect(x0, y0, table_w, 44, INDIGO, rx=10)
    for i, header in enumerate(headers):
        d.text(x0 + i * col_w + col_w / 2, y0 + 28, header, size=14, fill="#FFFFFF", cls="", weight=700, anchor="middle")
    for r, row in enumerate(rows):
        y = y0 + 44 + r * 52
        bg = "#EEF1F8" if r % 2 == 0 else "#F6F7FB"
        d.rect(x0, y, table_w, 52, bg, rx=0, cls="d-bg" if r % 2 else "")
        if r % 2 == 0:
            d.rect(x0, y, table_w, 52, "#E8EAF6", rx=0, opacity=0.65)
        for i, cell in enumerate(row):
            weight = 700 if i == 0 else 500
            d.wrap(x0 + i * col_w + 12, y + 22, cell, col_w - 20, size=14, weight=weight, line_h=16)
    d.footer(desc)
    save(d, f"{name}.svg")


def bars(name: str, title: str, subtitle: str, desc: str, items: list[tuple[str, float, str]], unit: str = "") -> None:
    d = _canvas(name, title, desc, h=max(420, 140 + len(items) * 56))
    d.card_bg()
    d.header(title, subtitle)
    max_v = max(v for _, v, _ in items) or 1
    y = 120
    for i, (label, value, color) in enumerate(items):
        d.text(40, y + 22, label, size=15, weight=600)
        width = 760 * (value / max_v)
        d.rect(280, y, 760, 32, "#E3E7F0", rx=8)
        d.rect(280, y, max(width, 8), 32, color, rx=8)
        d.text(1052, y + 22, f"{value:g}{unit}", size=15, weight=700)
        y += 52
    d.footer(desc)
    save(d, f"{name}.svg")


def stacked(name: str, title: str, subtitle: str, desc: str, segments: list[tuple[str, float, str]], caption: str) -> None:
    d = _canvas(name, title, desc, h=420)
    d.card_bg()
    d.header(title, subtitle)
    total = sum(v for _, v, _ in segments) or 1
    x = 80
    y = 160
    bar_w = 1040
    d.rect(x, y, bar_w, 72, "#ECEFF1", rx=12)
    cursor = x
    for label, value, color in segments:
        w = bar_w * (value / total)
        d.rect(cursor, y, w, 72, color, rx=0)
        if w > 70:
            d.text(cursor + w / 2, y + 42, f"{int(round(100 * value / total))}%", size=16, fill="#FFFFFF", cls="", weight=700, anchor="middle")
        cursor += w
    d.rect(x, y, 12, 72, segments[0][2], rx=8)
    d.rect(x + bar_w - 12, y, 12, 72, segments[-1][2], rx=8)
    lx = 80
    ly = 280
    for label, value, color in segments:
        d.rect(lx, ly, 18, 18, color, rx=4)
        d.text(lx + 28, ly + 15, f"{label} ({value:g})", size=15, weight=600)
        lx += 250
        if lx > 1000:
            lx = 80
            ly += 36
    d.footer(caption)
    save(d, f"{name}.svg")


def radar(name: str, title: str, subtitle: str, desc: str, axes: list[str], series: list[tuple[str, list[float], str]]) -> None:
    d = _canvas(name, title, desc, h=680)
    d.card_bg()
    d.header(title, subtitle)
    cx, cy, radius = 470, 380, 210
    n = len(axes)
    for ring in (0.25, 0.5, 0.75, 1):
        pts = [_polar(cx, cy, radius * ring, i, n) for i in range(n)]
        d.polygon(pts, "none", stroke="#CFD8DC", sw=1)
    for i, axis in enumerate(axes):
        x, y = _polar(cx, cy, radius, i, n)
        d.line(cx, cy, x, y, stroke="#B0BEC5", sw=1)
        lx, ly = _polar(cx, cy, radius + 28, i, n)
        d.text(lx, ly, axis, size=14, weight=600, anchor="middle")
    for label, values, color in series:
        pts = [_polar(cx, cy, radius * (v / 5), i, n) for i, v in enumerate(values)]
        d.polygon(pts, color, stroke=color, sw=2.5, opacity=0.28)
        d.polygon(pts, "none", stroke=color, sw=2.5)
    lx = 820
    ly = 180
    for label, _, color in series:
        d.rect(lx, ly, 18, 18, color, rx=4)
        d.text(lx + 28, ly + 15, label, size=15, weight=600)
        ly += 32
    d.text(820, ly + 20, "Ölçek 0–5", size=13, cls="d-muted")
    d.footer(desc)
    save(d, f"{name}.svg")


def _polar(cx: float, cy: float, r: float, i: int, n: int) -> tuple[float, float]:
    angle = -math.pi / 2 + i * (2 * math.pi / n)
    return cx + r * math.cos(angle), cy + r * math.sin(angle)


def timeline(name: str, title: str, subtitle: str, desc: str, events: list[tuple[str, str, str]]) -> None:
    d = _canvas(name, title, desc, h=460)
    d.card_bg()
    d.header(title, subtitle)
    y = 230
    d.line(70, y, 1130, y, stroke=INDIGO, sw=4)
    n = len(events)
    for i, (when, label, detail) in enumerate(events):
        x = 90 + i * (1000 / max(n - 1, 1))
        d.circle(x, y, 10, ORANGE if i % 2 else INDIGO, stroke="#FFFFFF", sw=3)
        anchor_y = y - 70 if i % 2 == 0 else y + 50
        d.text(x, anchor_y, when, size=13, fill=INDIGO, cls="", weight=700, anchor="middle")
        d.wrap(x, anchor_y + 22, label, 160, size=14, weight=700, anchor="middle", line_h=18)
        d.wrap(x, anchor_y + 58, detail, 170, size=12, cls="d-muted", anchor="middle", line_h=15)
    d.footer(desc)
    save(d, f"{name}.svg")


def pyramid(name: str, title: str, subtitle: str, desc: str, layers: list[tuple[str, str, str]]) -> None:
    d = _canvas(name, title, desc, h=640)
    d.card_bg()
    d.header(title, subtitle)
    n = len(layers)
    top = 120
    height = 70
    for i, (label, detail, color) in enumerate(layers):
        shrink = (n - i) * 70
        x = 80 + shrink
        w = 1040 - shrink * 2
        y = top + i * (height + 10)
        d.rect(x, y, w, height, color, rx=10)
        d.text(x + 24, y + 30, label, size=18, fill="#FFFFFF", cls="", weight=700)
        d.text(x + 24, y + 54, detail, size=14, fill="#F5F5F5", cls="")
    d.footer(desc)
    save(d, f"{name}.svg")


def panels(name: str, title: str, subtitle: str, desc: str, items: list[tuple[str, str, str]]) -> None:
    d = _canvas(name, title, desc, h=680)
    d.card_bg()
    d.header(title, subtitle)
    coords = [(40, 110), (620, 110), (40, 380), (620, 380)]
    for (x, y), (label, body, color) in zip(coords, items):
        d.rect(x, y, 540, 240, color, rx=16, opacity=0.12)
        d.rect(x, y, 12, 240, color, rx=6)
        d.text(x + 32, y + 42, label, size=20, fill=color, cls="", weight=700)
        d.wrap(x + 32, y + 80, body, 480, size=15, line_h=22)
    d.footer(desc)
    save(d, f"{name}.svg")


def metro(name: str, title: str, desc: str) -> None:
    d = _canvas(name, title, desc, h=720)
    d.card_bg()
    d.header(title, "Üç hat: hızlı, standart ve tam yol. İstasyonlar modüllerdir.")
    lines = [
        (160, INDIGO, "Hızlı yol", ["00", "01", "02", "03", "06", "07", "09", "10", "12", "21"]),
        (330, CYAN, "Standart", ["00", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "21"]),
        (520, ORANGE, "Tam yol", [f"{i:02d}" for i in range(22)]),
    ]
    for y, color, label, stops in lines:
        d.text(36, y - 28, label, size=16, fill=color, cls="", weight=700)
        d.line(40, y, 1160, y, stroke=color, sw=8)
        step = 1080 / max(len(stops) - 1, 1)
        for i, stop in enumerate(stops):
            x = 50 + i * step
            d.circle(x, y, 11, "#FFFFFF", stroke=color, sw=4)
            d.text(x, y + 28, stop, size=12, weight=700, anchor="middle")
    d.footer("Aktarma istasyonları capstone'da birleşir. Sayılar modül numarasıdır.")
    save(d, f"{name}.svg")


def histogram(name: str, title: str, subtitle: str, desc: str) -> None:
    d = _canvas(name, title, desc, h=520)
    d.card_bg()
    d.header(title, subtitle)
    ref = [2, 5, 12, 22, 35, 48, 55, 48, 35, 22, 12, 5, 2]
    drift = [1, 2, 4, 8, 14, 22, 32, 42, 50, 48, 36, 22, 12]
    base_x, base_y = 120, 400
    d.line(base_x, 140, base_x, base_y, stroke=SLATE, sw=2)
    d.line(base_x, base_y, 1100, base_y, stroke=SLATE, sw=2)
    for i, (a, b) in enumerate(zip(ref, drift)):
        x = base_x + 40 + i * 68
        d.rect(x, base_y - a * 4.2, 26, a * 4.2, INDIGO, rx=4, opacity=0.85)
        d.rect(x + 28, base_y - b * 4.2, 26, b * 4.2, ORANGE, rx=4, opacity=0.85)
    d.rect(140, 430, 18, 18, INDIGO, rx=4)
    d.text(168, 445, "Referans pencere (eğitim)", size=15, weight=600)
    d.rect(520, 430, 18, 18, ORANGE, rx=4)
    d.text(548, 445, "Canlı pencere (kayan)", size=15, weight=600)
    d.text(600, 160, "kayma", size=14, fill=ORANGE, cls="", weight=700, anchor="middle")
    d.footer("Çubuklar sentetik dağılımdır; PSI/KS eşiği modül metninde açıklanır.")
    save(d, f"{name}.svg")


def poster(name: str, title: str, subtitle: str, desc: str, items: list[str]) -> None:
    d = _canvas(name, title, desc, h=max(480, 130 + math.ceil(len(items) / 2) * 70))
    d.card_bg()
    d.header(title, subtitle)
    for i, item in enumerate(items):
        col = i % 2
        row = i // 2
        x = 40 + col * 580
        y = 110 + row * 68
        d.rect(x, y, 550, 58, "#E8EAF6", rx=12)
        d.circle(x + 28, y + 29, 12, GREEN)
        d.text(x + 28, y + 34, str(i + 1), size=12, fill="#FFFFFF", cls="", weight=700, anchor="middle")
        d.wrap(x + 52, y + 26, item, 480, size=14, weight=600, line_h=16)
    d.footer(desc)
    save(d, f"{name}.svg")


def cheatsheet(name: str, title: str, rows: list[tuple[str, str]]) -> None:
    d = _canvas(name, title, f"{title} komut kartı", h=80 + len(rows) * 48 + 40)
    d.card_bg()
    d.text(36, 46, title, size=26, weight=700)
    y = 78
    for i, (cmd, meaning) in enumerate(rows):
        bg = "#E8EAF6" if i % 2 == 0 else "#F6F7FB"
        d.rect(28, y, 1144, 44, bg, rx=8)
        d.text(44, y + 28, cmd, size=15, fill=INDIGO_DARK if False else INDIGO, cls="", weight=700)
        d.text(520, y + 28, meaning, size=15, weight=500)
        y += 48
    d.footer("Kopyalamadan önce ortamınıza ve sürüme göre doğrulayın. Ayrıntı Ek-G.")
    save(d, f"{name}.svg")


INDIGO_DARK = "#283593"


def logo() -> None:
    d = Drawing(240, 240, "MLOps Engineering logosu", "Üç düğümlü hat ve ML harfleri", uid="logo")
    d.rect(0, 0, 240, 240, INDIGO, rx=48)
    d.circle(70, 120, 16, "#FFFFFF")
    d.circle(120, 78, 16, CYAN)
    d.circle(170, 120, 16, ORANGE)
    d.line(86, 120, 104, 86, stroke="#FFFFFF", sw=6)
    d.line(136, 86, 154, 120, stroke="#FFFFFF", sw=6)
    d.text(120, 190, "ML", size=42, fill="#FFFFFF", cls="", weight=700, anchor="middle")
    d.save(OUT / "logo.svg")
    fav = Drawing(64, 64, "MLOps favicon", "Küçük logo", uid="favicon")
    fav.rect(0, 0, 64, 64, INDIGO, rx=14)
    fav.circle(18, 34, 5, "#FFFFFF")
    fav.circle(32, 20, 5, CYAN)
    fav.circle(46, 34, 5, ORANGE)
    fav.line(23, 34, 28, 22, stroke="#FFFFFF", sw=3)
    fav.line(36, 22, 41, 34, stroke="#FFFFFF", sw=3)
    fav.save(OUT.parent / "favicon.svg")


def social() -> None:
    d = _canvas("social", "MLOps Engineering Türkçe Tutorial", "Üretim sistemleri, LLMOps ve platform", w=1200, h=630)
    d.rect(0, 0, 1200, 630, INDIGO, rx=0)
    d.rect(0, 0, 18, 630, ORANGE, rx=0)
    d.text(72, 180, "AÇIK KAYNAK EĞİTİM", size=18, fill="#FFCCBC", cls="", weight=700)
    d.wrap(72, 260, "MLOps Engineering", 1000, size=64, fill="#FFFFFF", cls="", weight=700, line_h=72)
    d.wrap(72, 400, "Üretim odaklı Türkçe tutorial: veri, model, CI/CD/CT, Kubernetes, izleme ve LLMOps.", 980, size=26, fill="#E8EAF6", cls="", line_h=34)
    d.text(72, 540, "birdalugur.github.io/mlops-engineering-tutorial", size=20, fill="#B3E5FC", cls="", weight=600)
    d.save(OUT.parent / "img" / "social" / "cover.svg")
