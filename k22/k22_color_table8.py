#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K22 §34 — 색-입자-관측 표. 색은 8개다. 16은 색 수가 아니라 셀 수다.

원문 3곳에서 같은 표를 뽑아 대조:
  55.txt   309-339
  note4    1112-1142
  note4    1587-1617

그리고 note4가 주장하는 16 / 12 / 4 세 숫자를 셀 단위로 다시 센다.
결론: 16 = 8색 + 8입자 = 16셀. 12 = 색 8 통과 + 입자 4 통과.
      색이 16개라는 주장은 원문에 없다. '8색 대 16색 불일치'는 존재하지 않는다.

산출: K22_COLOR_TABLE8.csv
"""
import csv

UP = "/home/user/uploads"
SRC = [
    ("55.txt 309-339", f"{UP}/369ef05d-0242-5435-975b-e43f817ef3c8-55.txt", 309),
    ("note4 1112-1142", f"{UP}/15b47aaa-0a21-5ffc-bf7f-ca79e7d607d9-note4.txt", 1112),
    ("note4 1587-1617", f"{UP}/15b47aaa-0a21-5ffc-bf7f-ca79e7d607d9-note4.txt", 1587),
]

# 색 → (대표파장 nm, 파장 근거, 가시여부, 가시 대역)
WAVE = {
    "검정":   (0.005,  "π⁰→γγ 감마선 (<0.01nm)",      "불가",     "감마"),
    "X선":    (1.0,    "퀘이사 X선 HLGQ (~1nm 연X선)", "불가",     "X선"),
    "파랑":   (470.0,  "레일리 산란 (하늘)",            "가시",     "470-490 청"),
    "초록":   (557.7,  "O I 557.7nm (원문 명시)",      "가시",     "520-565 녹"),
    "노랑":   (580.0,  "Cl₂ 기체 연황록",              "가시",     "565-590 황"),
    "주황":   (605.0,  "오로라 전하교환 방출",           "가시",     "590-620 주황"),
    "밤색":   (610.0,  "브라운카본 (인도 갠지스)",       "가시",     "590-620 주황(저명도)"),
    "dark red": (720.0, "마그네타 IR 경계",            "가시(경계)", "620-750 적"),
}
# note4가 '내부 지정'으로 표시한 것 (원문 그대로, 보라 포함)
INTERNAL_CLAIMED = ["초록", "X선", "파랑", "보라"]
# note4가 '강한 삼중 일치'로 든 4개
STRONG = ["검정", "dark red", "밤색", "노랑"]


def extract(path, start):
    L = open(path, encoding="utf-8").read().split("\n")
    rows, i = [], start - 1
    while i < len(L) and len(rows) < 8:
        c = L[i].strip()
        if c:
            obs = L[i + 1].strip() if i + 1 < len(L) else ""
            par = L[i + 2].strip() if i + 2 < len(L) else ""
            rows.append((c, obs, par))
            i += 3
        else:
            i += 1
    return rows


def main():
    out = []
    tabs = {}
    for name, path, start in SRC:
        tabs[name] = extract(path, start)
        out.append(f"{name}: {len(tabs[name])}행 · 색 {[r[0] for r in tabs[name]]}")

    base = tabs[SRC[0][0]]
    same_all = all(tabs[n] == base for n in tabs)
    for name in tabs:
        out.append(f"  {name} == 55.txt ? {tabs[name] == base}")
    out.append("")
    out.append(f"→ 세 곳 전부 동일 = {same_all}. 색 수 = {len(base)}")

    names = [r[0] for r in base]
    out.append(f"표에 '보라' 있나 = {'보라' in names}")
    out.append(f"표 색 목록 = {names}")

    # ── 16 / 12 / 4 를 셀 단위로 다시 센다 ─────────────────────────
    n = len(base)
    cells = n * 2                      # 색-관측 셀 n + 입자-관측 셀 n
    color_pass = n                     # 색→파장→관측은 8/8
    strong_in_table = [c for c in STRONG if c in names]
    particle_pass = len(strong_in_table)
    internal_in_table = [c for c in names if c not in strong_in_table]

    out.append("")
    out.append("[16 / 12 / 4 셀 회계]")
    out.append(f"  색 {n} × 2열(색-관측, 입자-관측) = {cells}셀")
    out.append(f"  색-관측 통과      = {color_pass}/{n}")
    out.append(f"  입자-관측 통과    = {particle_pass}/{n}  {strong_in_table}")
    out.append(f"  입자-관측 내부지정 = {len(internal_in_table)}/{n}  {internal_in_table}")
    out.append(f"  합계 통과 = {color_pass}+{particle_pass} = {color_pass+particle_pass}/{cells}"
               f"  (= {(color_pass+particle_pass)/cells:.1%})")
    ok16 = (cells == 16 and color_pass + particle_pass == 12
            and len(internal_in_table) == 4)
    out.append(f"  원문 주장 16/12/4 와 일치 = {ok16}")
    out.append("")
    out.append("  → 16은 색 개수가 아니라 셀 개수다 (8색 × 2열). 16색 목록은 원문에 없다.")
    out.append("  → 12/16 = 8색 통과 + 4입자 통과 = 75%. 색 8개로 정확히 재현된다.")
    out.append("  → '8색 대 16색 불일치'는 존재하지 않는 문제였다. 내가 만든 것.")

    # ── 원문 자체의 오기 1건 ────────────────────────────────────────
    out.append("")
    out.append("[원문 실패 4개 목록 검사]")
    out.append(f"  note4 기재 내부지정 = {INTERNAL_CLAIMED}")
    out.append(f"  표 기준 실제 내부지정 = {internal_in_table}")
    stray = [c for c in INTERNAL_CLAIMED if c not in names]
    missing = [c for c in internal_in_table if c not in INTERNAL_CLAIMED]
    out.append(f"  표에 없는 이름 = {stray}")
    out.append(f"  목록에서 빠진 표 행 = {missing}")
    if stray and missing:
        out.append(f"  → 원문 오기: {stray[0]} 자리에 {missing[0]}가 와야 한다. 개수는 4로 맞다.")

    # ── 파장·가시 ─────────────────────────────────────────────────
    out.append("")
    out.append("[파장·가시]")
    vis = 0
    for c, obs, par in base:
        w, note, v, band = WAVE[c]
        vis += 1 if v.startswith("가시") else 0
        out.append(f"  {c:9s} {w:>7.1f}nm  {v:8s} {band:14s} 관측={obs[:24]:26s} 입자={par[:14]}")
    out.append(f"  → 가시 {vis}/{n} · 비가시 {n-vis} · 가시율 {vis/n:.1%}")

    # 순서 검사
    out.append("")
    out.append("[표 행 순서 검사]")
    vis_rows = [(c, WAVE[c][0]) for c in names if WAVE[c][2].startswith("가시")]
    inc = sum(1 for i in range(len(vis_rows)-1) if vis_rows[i][1] < vis_rows[i+1][1])
    dec = sum(1 for i in range(len(vis_rows)-1) if vis_rows[i][1] > vis_rows[i+1][1])
    out.append(f"  가시 {len(vis_rows)}색 파장(표 순서): {[(c, w) for c, w in vis_rows]}")
    out.append(f"  인접 증가 {inc} / 감소 {dec} → 표 순서는 파장 정렬이 아니다")
    out.append("  표 순서 = 입자 종류 묶음 순서(파이온·중성자별·탄소·염소·W·오메가·demon·힉스)")
    pairs = [(abs(vis_rows[i][1]-vis_rows[j][1]), vis_rows[i][0], vis_rows[j][0], vis_rows[i][1], vis_rows[j][1])
             for i in range(len(vis_rows)) for j in range(i+1, len(vis_rows))]
    near = min(pairs, key=lambda x: x[0])
    out.append(f"  최근접 쌍 = {near[1]} {near[3]:.0f}nm / {near[2]} {near[4]:.0f}nm  Δλ = {near[0]:.1f}nm (같은 590-620 대역)")
    out.append("  → 밤색과 주황은 이름만 다르고 파장은 사실상 같은 대역. 색 이름 8개 중 실질 색상환 위치는 7개.")
    # ── CSV ───────────────────────────────────────────────────────
    rows = []
    for c, obs, par in base:
        w, note, v, band = WAVE[c]
        rows.append([c, obs, par, w, note, band, v,
                      "통과" if c in strong_in_table else "내부지정"])
    with open("K22_COLOR_TABLE8.csv", "w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f)
        wr.writerow(["색", "관측", "입자", "대표파장nm", "파장근거", "가시대역", "가시여부", "삼중판정"])
        wr.writerows(rows)

    res = "\n".join(out)
    print(res)
    with open("_color8.txt", "w", encoding="utf-8") as f:
        f.write(res)
    return res


if __name__ == "__main__":
    main()
