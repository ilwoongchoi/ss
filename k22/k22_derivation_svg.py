#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""K22 §29·§30 SVG 생성 — 파생 트리 / 스펙트럼 대조 / 24시간 문자판"""
import math
from k22_derivation import MASS, compton, band, dominant_wavelength
from k22_cycle24 import OPERATORS, LABELS_B, PHASE, GROWTH

FONT = "'Noto Sans CJK KR','Malgun Gothic',sans-serif"


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


# ------------------------------------------------------------------ 1. 트리
def tree_svg():
    W, H = 1080, 720
    p = []
    p.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    p.append(f'<rect width="{W}" height="{H}" fill="#0e1116"/>')
    p.append(f'<text x="30" y="42" fill="#e8eef7" font-family={FONT!r} font-size="22" '
             f'font-weight="700">K22 §29 · 5개 메인입자 파생 트리 (notes3 3624-3641)</text>')
    p.append(f'<text x="30" y="66" fill="#7c8798" font-family={FONT!r} font-size="13">'
             f'들여쓰기 없는 원문을 의미로 묶음 · 간선 판정은 PDG 붕괴 사슬 대조</text>')

    mains = [
        ("양성자", 3626, "#89939e", "잎"),
        ("음파이온", 3629, "#adc1cf", "자녀 5"),
        ("포논", 3639, "#d6b7ff", "잎"),
        ("양파이온", 3640, "#c59986", "잎"),
        ("오메가바리온", 3641, "#dfded7", "자녀 3"),
    ]
    kids = [
        ("음파이온", ["타우|역전", "뮤온|확인", "뮤온 뉴트리노|역전", "전자|간접", "광자|간접"]),
        ("오메가바리온", ["pines demon|불성립", "광자|간접", "실리콘(그렐린)|불성립"]),
    ]
    kid_color = {"역전": "#ff6b5e", "확인": "#4dd08a", "간접": "#e0b53c", "불성립": "#8b6bd6"}

    y0 = 118
    for i, (m, row, c, tag) in enumerate(mains):
        y = y0 + i * 62
        p.append(f'<rect x="40" y="{y-18}" width="210" height="38" rx="6" fill="{c}" opacity="0.16"/>')
        p.append(f'<rect x="40" y="{y-18}" width="210" height="38" rx="6" fill="none" stroke="{c}" stroke-width="1.4"/>')
        p.append(f'<text x="54" y="{y+4}" fill="{c}" font-family={FONT!r} font-size="15" font-weight="600">{esc(m)}</text>')
        p.append(f'<text x="238" y="{y+4}" fill="#5d6779" font-family={FONT!r} font-size="10" text-anchor="end">§{row}</text>')
        p.append(f'<text x="256" y="{y+4}" fill="#8a93a5" font-family={FONT!r} font-size="10">{tag}</text>')

    for parent, kl in kids:
        py = y0 + [m[0] for m in mains].index(parent) * 62
        for j, k in enumerate(kl):
            name, verdict = k.split("|")
            y = py - (len(kl) - 1) * 21 + j * 42
            x1, x2 = 250, 470
            col = kid_color[verdict]
            p.append(f'<path d="M{x1},{py} C{x1+90},{py} {x2-90},{y} {x2},{y}" fill="none" '
                     f'stroke="{col}" stroke-width="1.3" opacity="0.75"/>')
            p.append(f'<rect x="{x2}" y="{y-15}" width="196" height="30" rx="5" fill="#151a22" stroke="{col}" stroke-width="1"/>')
            p.append(f'<text x="{x2+10}" y="{y+4}" fill="#dfe6f0" font-family={FONT!r} font-size="12">{esc(name)}</text>')
            p.append(f'<text x="{x2+186}" y="{y+4}" fill="{col}" font-family={FONT!r} font-size="9.5" text-anchor="end">{verdict}</text>')

    # 광자 두 번
    p.append('<text x="700" y="196" fill="#fff" font-family=' + repr(FONT) + ' font-size="12" font-weight="700">광자 = 두 부모</text>')
    p.append('<text x="700" y="214" fill="#8a93a5" font-family=' + repr(FONT) + ' font-size="10">음파이온→광자 (3633)</text>')
    p.append('<text x="700" y="230" fill="#8a93a5" font-family=' + repr(FONT) + ' font-size="10">오메가바리온→광자 (3624)</text>')
    p.append('<text x="700" y="252" fill="#e0b53c" font-family=' + repr(FONT) + ' font-size="10">실물리: π⁰ → γγ 이므로</text>')
    p.append('<text x="700" y="268" fill="#e0b53c" font-family=' + repr(FONT) + ' font-size="10">광자 둘은 한 부모에서 나온다</text>')

    # 판정 요약
    p.append('<rect x="700" y="300" width="340" height="168" rx="8" fill="#141a23" stroke="#2a3546"/>')
    p.append('<text x="716" y="326" fill="#e8eef7" font-family=' + repr(FONT) + ' font-size="13" font-weight="700">간선 8개 판정</text>')
    tally = [("확인", 1, "#4dd08a"), ("간접", 3, "#e0b53c"), ("역전", 2, "#ff6b5e"), ("불성립", 2, "#8b6bd6")]
    for i, (k, v, c) in enumerate(tally):
        y = 356 + i * 26
        p.append(f'<rect x="716" y="{y-11}" width="{v*30}" height="14" rx="3" fill="{c}" opacity="0.85"/>')
        p.append(f'<text x="{716+v*30+8}" y="{y}" fill="{c}" font-family={FONT!r} font-size="11">{k} {v}</text>')
    p.append('<text x="716" y="464" fill="#7c8798" font-family=' + repr(FONT) + ' font-size="9.5">노드 12 = 메인 5 + 자녀 7</text>')

    p.append('<text x="40" y="700" fill="#5d6779" font-family=' + repr(FONT) + ' font-size="9.5">'
             '판정 기준: PDG 붕괴 사슬. 확인=원문 방향 그대로 / 간접=중간 단계 있음 / 역전=부모와 자녀가 뒤바뀜 / 불성립=층이 다름</text>')
    p.append('</svg>')
    return "\n".join(p)


# ------------------------------------------------------------------ 2. 스펙트럼
def spectral_svg():
    W, H = 1080, 620
    p = []
    p.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    p.append(f'<rect width="{W}" height="{H}" fill="#0e1116"/>')
    p.append(f'<text x="30" y="40" fill="#e8eef7" font-family={FONT!r} font-size="21" font-weight="700">'
             f'색이 보이는가 — 입자 파장 vs 배정색 (log nm)</text>')

    x0, x1 = 90, 1030
    lo, hi = -7, 7.5          # log10(nm)

    def X(nm):
        return x0 + (math.log10(nm) - lo) / (hi - lo) * (x1 - x0)

    yaxis = 300
    # 가시창
    p.append(f'<rect x="{X(380):.1f}" y="90" width="{X(750)-X(380):.1f}" height="430" fill="#1b2740" opacity="0.55"/>')
    p.append(f'<text x="{X(565):.1f}" y="82" fill="#8fb6ff" font-family={FONT!r} font-size="12" text-anchor="middle">가시광 380-750 nm</text>')
    # 스펙트럼 그라디언트
    stops = [(380, "#7b3fbf"), (450, "#2f4be0"), (495, "#20a9d8"), (570, "#43c95c"),
             (590, "#d8d43a"), (620, "#e08a2a"), (750, "#c62b3a")]
    for i in range(len(stops) - 1):
        a, ca = stops[i]
        b, cb = stops[i + 1]
        p.append(f'<rect x="{X(a):.1f}" y="{yaxis}" width="{X(b)-X(a):.1f}" height="18" fill="{ca}" opacity="0.9"/>')
    # 축
    p.append(f'<line x1="{x0}" y1="{yaxis}" x2="{x1}" y2="{yaxis}" stroke="#39465a" stroke-width="1"/>')
    for e in range(-7, 8):
        x = X(10 ** e)
        p.append(f'<line x1="{x:.1f}" y1="{yaxis}" x2="{x:.1f}" y2="{yaxis+26}" stroke="#39465a" stroke-width="0.7"/>')
        p.append(f'<text x="{x:.1f}" y="{yaxis+42}" fill="#5d6779" font-family={FONT!r} font-size="9.5" text-anchor="middle">1e{e}</text>')
    p.append(f'<text x="{x1}" y="{yaxis+62}" fill="#5d6779" font-family={FONT!r} font-size="10" text-anchor="end">nm</text>')

    # 입자 콤프턴 파장
    items = [("양성자", "#89939e"), ("음파이온", "#adc1cf"), ("오메가바리온", "#dfded7"),
             ("타우", "#d300cc"), ("뮤온", "#aa3f4e"), ("전자", "#484848"),
             ("실리콘", "#00d3e4"), ("sodium diphosphate", "#ffae00")]
    for i, (name, c) in enumerate(items):
        m = MASS.get(name) or MASS.get(name + "(Ω⁻)")
        if not m:
            continue
        nm = compton(m) * 1e9
        y = 200 - (i % 4) * 26
        p.append(f'<circle cx="{X(nm):.1f}" cy="{y}" r="4.5" fill="{c}"/>')
        p.append(f'<text x="{X(nm)-8:.1f}" y="{y+4}" fill="#c6cfdc" font-family={FONT!r} font-size="9.5" text-anchor="end">{esc(name)}</text>')
    p.append(f'<text x="{x0}" y="158" fill="#ff6b5e" font-family={FONT!r} font-size="12" font-weight="700">'
             f'입자 자체: 전부 1e-6 nm 이하 = 감마선 · 눈에 안 보인다</text>')

    # 배정색 우세파장
    for name, c in [("감각", "#adc1cf"), ("수축", "#89939e"), ("연결", "#d6b7ff"), ("관계", "#c59986"), ("각도", "#dfded7")]:
        nmm, _, _ = dominant_wavelength(OPERATORS[name][2])
        y = 470 + (0 if name in ("감각", "수축") else 22)
        if nmm is None:
            p.append(f'<text x="{X(560):.1f}" y="{y}" fill="{OPERATORS[name][2]}" font-family={FONT!r} '
                     f'font-size="10" text-anchor="middle">▲{name}=무채색</text>')
        else:
            p.append(f'<polygon points="{X(nmm):.1f},{y-9} {X(nmm)-6:.1f},{y+2} {X(nmm)+6:.1f},{y+2}" fill="{OPERATORS[name][2]}"/>')
            p.append(f'<text x="{X(nmm):.1f}" y="{y+16}" fill="{OPERATORS[name][2]}" font-family={FONT!r} '
                     f'font-size="9.5" text-anchor="middle">{name} {nmm:.0f}</text>')
    p.append(f'<text x="{x0}" y="452" fill="#4dd08a" font-family={FONT!r} font-size="12" font-weight="700">'
             f'배정색: 우세파장이 전부 가시창 안 = 눈에 보인다 (라벨이지 발광이 아님)</text>')

    p.append('<text x="30" y="592" fill="#5d6779" font-family=' + repr(FONT) + ' font-size="10">'
             '간격 = 약 8.8 자릿수. 양성자가 550nm 물질파를 가지려면 0.72 m/s로 움직여야 한다.</text>')
    p.append('</svg>')
    return "\n".join(p)


# ------------------------------------------------------------------ 3. 문자판
def dial_svg():
    W = H = 940
    cx, cy = W // 2, H // 2 + 10
    p = []
    p.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    p.append(f'<rect width="{W}" height="{H}" fill="#0e1116"/>')
    p.append(f'<text x="26" y="38" fill="#e8eef7" font-family={FONT!r} font-size="20" font-weight="700">'
             f'K22 §30 · 24시간 문자판 = 5개 메인입자 디스패치</text>')
    p.append(f'<text x="26" y="60" fill="#7c8798" font-family={FONT!r} font-size="12">'
             f'바깥 고리=낮(층B 2865-2887) · 안 고리=밤(층A 2841-2863) · 12칸 × 2층 = 24</text>')

    def ang(k):
        return math.radians(30 * k - 90)

    def pos(r, k):
        a = ang(k)
        return cx + r * math.cos(a), cy + r * math.sin(a)

    # 국면 호: 성장 1.5-5.5, 물질보충 5.5-10.5, 회복 11.5, 재순환 12.5
    def arc(r, k1, k2, col, op):
        x1, y1 = pos(r, k1)
        x2, y2 = pos(r, k2)
        large = 1 if abs(k2 - k1) > 6 else 0
        return (f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 {large} 1 {x2:.1f},{y2:.1f}" '
                f'fill="none" stroke="{col}" stroke-width="7" opacity="{op}" stroke-linecap="round"/>')

    p.append(arc(410, 1.5, 5.5, "#4dd08a", 0.5))
    p.append(arc(410, 5.5, 10.5, "#8fb6ff", 0.5))
    p.append(f'<text x="{cx}" y="{cy-392}" fill="#4dd08a" font-family={FONT!r} font-size="11" text-anchor="middle">성장 −1→0 (1:30-5:30)</text>')

    for ring, r, layer, rad in ((0, 330, "낮", 0), (1, 232, "밤", 0)):
        p.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#232d3c" stroke-width="1"/>')
        for k in range(1, 13):
            labs = LABELS_B[k]
            op = labs[0] if len(labs) == 1 else "복합"
            col = OPERATORS[op][2] if op in OPERATORS else "#cccccc"
            x, y = pos(r, k)
            # 시각 눈금
            xt, yt = pos(r + 34, k)
            p.append(f'<text x="{xt:.1f}" y="{yt+4:.1f}" fill="#6d7787" font-family={FONT!r} font-size="10" text-anchor="middle">{k}:30</text>')
            p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="17" fill="{col}" opacity="0.22"/>')
            p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="17" fill="none" stroke="{col}" stroke-width="1.5"/>')
            label = op if op == "복합" else op
            p.append(f'<text x="{x:.1f}" y="{y+4:.1f}" fill="{col}" font-family={FONT!r} font-size="10.5" text-anchor="middle">{label}</text>')

    # 중심: 5 연산자 → 입자
    p.append(f'<circle cx="{cx}" cy="{cy}" r="150" fill="#111722" stroke="#2a3546"/>')
    p.append(f'<text x="{cx}" y="{cy-112}" fill="#8a93a5" font-family={FONT!r} font-size="11" text-anchor="middle">연산자 → 입자</text>')
    for i, (op, (part, ch, col, why)) in enumerate(OPERATORS.items()):
        y = cy - 84 + i * 34
        p.append(f'<circle cx="{cx-108}" cy="{y-4}" r="6" fill="{col}"/>')
        p.append(f'<text x="{cx-94}" y="{y}" fill="{col}" font-family={FONT!r} font-size="12" font-weight="600">{op}</text>')
        p.append(f'<text x="{cx+20}" y="{y}" fill="#c6cfdc" font-family={FONT!r} font-size="11">{esc(part)}</text>')
    p.append(f'<text x="{cx}" y="{cy+92}" fill="#5d6779" font-family={FONT!r} font-size="9.5" text-anchor="middle">5시반 = 4연산자 복합 인계점</text>')

    p.append('<text x="26" y="' + str(H - 14) + '" fill="#5d6779" font-family=' + repr(FONT) + ' font-size="10">'
             '주기5 적합: 6:30-11:30 6칸 완전 적합(각도→수축→연결→관계→감각→각도) · 1:30-3:30은 단조 램프라 주기 밖 · 12:30 재순환에서 1칸 어긋남</text>')
    p.append('</svg>')
    return "\n".join(p)


if __name__ == "__main__":
    open("K22_DERIVATION.svg", "w", encoding="utf-8").write(tree_svg())
    open("K22_SPECTRUM.svg", "w", encoding="utf-8").write(spectral_svg())
    open("K22_CYCLE24.svg", "w", encoding="utf-8").write(dial_svg())
    print("SVG 3개 생성")
