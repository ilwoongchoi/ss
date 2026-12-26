#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K22 §29 — 5개 메인입자 파생 트리 + 색 가시성 판정
notes3 3624-3641 (중복 337f59c1) 원문 파싱 → 트리 → 스펙트럼 대조

산출:
  K22_DERIVATION_TREE.csv   부모→자녀 간선 + 실제 물리 판정 + BR
  K22_SPECTRAL.csv          입자 질량 → 콤프턴 파장 → 밴드 → 가시 여부
  K22_ASSIGNED_SPECTRAL.csv 배정색 sRGB → 우세파장 → 밴드 → 가시 여부
"""
import csv, math, os

HC_EVNM = 1239.841984          # hc, eV·nm
LAM_C_E = 2.4263102389e-12     # 전자 콤프턴 파장, m
M_E_MEV = 0.51099895000
H_PL = 6.62607015e-34
C_LIGHT = 299792458.0
AMU_KG = 1.66053906660e-27
AMU_MEV = 931.49410242

VIS_LO, VIS_HI = 380.0, 750.0


# ---------------------------------------------------------------- 스펙트럼
def band(nm):
    if nm is None:
        return "비채색(무파장)"
    if nm < 10.0:
        return "감마선"
    if nm < 1.0:
        return "감마선(초고에너지)"
    if nm < 0.01:
        return "X선"
    if nm < VIS_LO:
        return "자외선"
    if nm <= 450:
        return "보라"
    if nm <= 495:
        return "파랑"
    if nm <= 570:
        return "초록"
    if nm <= 590:
        return "노랑"
    if nm <= 620:
        return "주황"
    if nm <= VIS_HI:
        return "빨강"
    if nm <= 1e6:
        return "적외선"
    return "전파"


def band_eV(eV):
    if eV >= 1e6:
        return "감마선"
    if eV >= 100e3:
        return "감마선(경)"
    if eV >= 10.0:
        return "X선"
    if eV >= 3.26:
        return "자외선"
    if eV >= 1.77:
        return "가시광"
    if eV >= 1.24e-3:
        return "적외선"
    return "전파/마이크로파"


def compton(m_mev):
    """콤프턴 파장 (m). 질량 0이면 None."""
    if m_mev is None or m_mev <= 0:
        return None
    return LAM_C_E * (M_E_MEV / m_mev)


# --- CIE 1931 근사 (Wyman/Sloan/Shirley 2013, 다중 로브 가우시안)
def _g(x, mu, s1, s2):
    s = s1 if x < mu else s2
    return math.exp(-0.5 * ((x - mu) / s) ** 2)


def cmf(nm):
    x = (1.056 * _g(nm, 599.8, 37.9, 31.0)
         + 0.362 * _g(nm, 442.0, 16.0, 26.7)
         - 0.065 * _g(nm, 501.1, 20.4, 26.2))
    y = (0.821 * _g(nm, 568.8, 46.9, 40.5)
         + 0.286 * _g(nm, 530.9, 16.3, 31.1))
    z = (1.217 * _g(nm, 437.0, 11.8, 36.0)
         + 0.681 * _g(nm, 459.0, 26.0, 13.8))
    return x, y, z


def srgb_to_xyz(hexstr):
    h = hexstr.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))

    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = lin(r), lin(g), lin(b)
    X = 0.4124564 * r + 0.3575761 * g + 0.1804375 * b
    Y = 0.2126729 * r + 0.7151522 * g + 0.0721750 * b
    Z = 0.0193339 * r + 0.1191920 * g + 0.9503041 * b
    return X, Y, Z


def dominant_wavelength(hexstr):
    """배정색의 우세파장(nm). 무채색이면 None."""
    X, Y, Z = srgb_to_xyz(hexstr)
    s = X + Y + Z
    if s <= 1e-9:
        return None, 0.0, 0.0
    cx, cy = X / s, Y / s
    wx, wy = 0.3127, 0.3290           # D65
    dx, dy = cx - wx, cy - wy
    if math.hypot(dx, dy) < 0.012:    # 회색 임계
        return None, cx, cy
    cand = []
    prev = None
    for i in range(380, 781):
        nm = float(i)
        xx, yy, zz = cmf(nm)
        t = xx + yy + zz
        cur = (xx / t, yy / t)
        if prev is not None:
            px, py = prev
            f1 = dx * (cur[1] - wy) - dy * (cur[0] - wx)
            f2 = dx * (py - wy) - dy * (px - wx)
            if f1 * f2 < 0:
                w = abs(f2) / (abs(f1) + abs(f2))
                lnm = nm - 1.0 + w
                lx = px + w * (cur[0] - px)
                ly = py + w * (cur[1] - py)
                proj = (lx - wx) * dx + (ly - wy) * dy
                cand.append((proj, lnm))
        prev = cur
    if not cand:
        return None, cx, cy
    cand.sort()
    return cand[-1][1], cx, cy


# ---------------------------------------------------------------- 트리 원문
# notes3 3624-3641. 들여쓰기 없음(전 행 column 1) → 그룹은 의미로만.
MAINS = [
    # 이름, 행, 부모 채널 원문
    ("양성자", 3626, "탁도 haze / 모로코"),
    ("음파이온", 3629, "brightness / 수증기·bicarbonate"),
    ("포논", 3639, "채도 + 연보라도"),
    ("양파이온", 3640, "색차 + 수증기"),
    ("오메가바리온", 3641, "실망고통·색상·실리콘·그렐린·도움고통·덮개·광도·para-H2O·pinesdemon·휘도·whiteness"),
]

# 부모, 자녀, 부여 채널, 행
EDGES = [
    ("음파이온", "타우", "크로마(thickness 아님)", 3630),
    ("음파이온", "뮤온", "색감 tone", 3631),
    ("음파이온", "뮤온 뉴트리노", "검정도 → 파라물", 3631),
    ("음파이온", "전자", "그레이스케일 / 마이크로파", 3632),
    ("음파이온", "광자", "수증기 chroma / 수산화기 빨간도", 3633),
    ("오메가바리온", "pines demon", "수평축 우상 · whiteness · 도움고통자체", 3624),
    ("오메가바리온", "광자", "수직각도 자체 · 생색내기", 3624),
    ("오메가바리온", "실리콘(그렐린 커버)", "더 왼쪽 · 도움고통 기억 삭제", 3624),
]

# 실제 물리 붕괴 사슬 (PDG). 판정: 확인 / 역전 / 간접 / 불성립
PHYS = {
    ("음파이온", "타우"): ("역전", "τ⁻ → π⁻ + π⁰ + ν_τ 가 25.49%. τ가 π의 부모다", 0.2549),
    ("음파이온", "뮤온"): ("확인", "π⁻ → μ⁻ + ν̄_μ 99.9877%", 0.999877),
    ("음파이온", "뮤온 뉴트리노"): ("역전", "π⁻ → μ⁻ + ν̄_μ. 나오는 건 반뮤온중성미자다", 0.999877),
    ("음파이온", "전자"): ("간접", "π⁻ → μ⁻ → e⁻. 손자가 맞고 아들이 아니다", 0.999877 * 1.0),
    ("음파이온", "광자"): ("간접", "π⁻ → π⁰ e⁻ ν̄ 1.04e-8, 이어 π⁰ → γγ 98.823%. 실질 부모는 π⁰", 1.04e-8 * 0.98823),
    ("오메가바리온", "pines demon"): ("불성립", "Ω⁻ 붕괴 생성물에 플라스몬 없음. Pines demon은 고체 준입자", None),
    ("오메가바리온", "광자"): ("간접", "Ω⁻ → Λ K⁻ 67.8% → Λ → p π⁻ 63.9% → π⁰ → γγ", 0.678 * 0.639),
    ("오메가바리온", "실리콘(그렐린 커버)"): ("불성립", "Ω⁻ → Si 없음. Si는 원소(14), Ω는 바리온. 층이 다르다", None),
}

# 질량 (MeV/c²). None = 무질량
MASS = {
    "양성자": 938.27208816,
    "양파이온": 139.57039,
    "음파이온": 139.57039,
    "중성파이온(π⁰)": 134.9768,
    "오메가바리온(Ω⁻)": 1672.45,
    "포논": 0.0,
    "광자": 0.0,
    "타우": 1776.86,
    "뮤온": 105.6583755,
    "전자": 0.51099895000,
    "뮤온 뉴트리노": 1e-6,          # < 0.8 eV 상한 → 상한값으로 계산
    "pines demon": 0.0,
    "실리콘(그렐린 커버)": 28.0855 * AMU_MEV,
    "protium": 1.007825 * AMU_MEV,
    "수산화기": 17.00274 * AMU_MEV,
    "수증기": 18.010565 * AMU_MEV,
    "sodium diphosphate": 265.9024 * AMU_MEV,
    "lghq": None,
    "W boson": 80377.0,
}

# 수명 (s) — 메인입자 정렬축
LIFETIME = {
    "양성자": ("안정", None, "> 3.6e29 yr (p→e⁺π⁰ 하한)"),
    "포논": ("준입자", None, "붕괴 없음 · 감쇠는 디페이징"),
    "양파이온": ("유한", 2.6033e-8, "cτ = 7.804 m"),
    "음파이온": ("유한", 2.6033e-8, "cτ = 7.804 m"),
    "오메가바리온": ("유한", 8.21e-11, "cτ = 2.461 cm"),
}


def de_broglie_velocity(m_kg, lam_m):
    """물질파 파장이 lam_m 이 되는 속도 (m/s)"""
    return H_PL / (m_kg * lam_m)


def main():
    out = []

    # ---------------- 1. 트리 집계
    children = {}
    for p, c, ch, row in EDGES:
        children.setdefault(p, []).append((c, ch, row))
    n_nodes = len(MAINS) + len({c for _, c, _, _ in EDGES})
    out.append(f"[트리] 메인 {len(MAINS)} + 자녀 {len({c for _, c, _, _ in EDGES})} = 노드 {n_nodes}")
    for m, row, ch in MAINS:
        kids = children.get(m, [])
        out.append(f"  {m}({row}) 자녀 {len(kids)} : " + (" · ".join(k[0] for k in kids) if kids else "없음(잎)"))
    dup = [c for c in {c for _, c, _, _ in EDGES} if sum(1 for _, cc, _, _ in EDGES if cc == c) > 1]
    out.append(f"  두 부모를 가진 노드: {dup}")

    # ---------------- 2. 판정 집계
    tally = {}
    for k, (verdict, why, br) in PHYS.items():
        tally[verdict] = tally.get(verdict, 0) + 1
    out.append(f"[판정] {tally}")

    # ---------------- 3. 스펙트럼: 질량 → 콤프턴 파장
    spec_rows = []
    out.append("[질량→콤프턴 파장] 가시광 380-750nm 대비")
    for name, m in MASS.items():
        if m is None:
            spec_rows.append((name, "", "", "", "데이터없음", "불가", "질량 미지"))
            out.append(f"  {name:22s} 질량 미지 → 판정 불가")
            continue
        lc = compton(m)
        if lc is None:
            spec_rows.append((name, "0", "0", "0", "비채색(무파장)", "불가(질량0)",
                              "질량0 → 파장은 에너지가 정한다"))
            out.append(f"  {name:22s} m=0        λ 무한        → 파장은 E가 정함(가시 가능)")
            continue
        nm = lc * 1e9
        eV = m * 1e6
        vis = "가시" if VIS_LO <= nm <= VIS_HI else "불가"
        # 가시광 550nm 가 되려면 필요한 속도
        m_kg = m * 1.782661921e-30
        v = de_broglie_velocity(m_kg, 550e-9)
        spec_rows.append((name, f"{m:.6g}", f"{nm:.6g}", f"{eV:.6g}", band(nm), vis,
                          f"550nm 물질파 속도 {v:.4g} m/s"))
        out.append(f"  {name:22s} m={m:>12.6g}MeV λ={nm:>12.5g}nm {band(nm):<12s} {vis}"
                   f"  (550nm 되려면 v={v:.4g} m/s)")

    # ---------------- 4. 배정색 → 우세파장
    assigned = []
    path = "K22_APPEARANCE_PROPOSAL.csv"
    if os.path.exists(path):
        with open(path, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                hexv = r["hex제안"]
                nm, cx, cy = dominant_wavelength(hexv)
                assigned.append((r["원본"], r["소유채널"], hexv,
                                 "무채색" if nm is None else f"{nm:.0f}",
                                 band(nm), "가시" if nm else "무채색",
                                 f"{cx:.4f},{cy:.4f}"))
    out.append("[배정색→우세파장] 모두 380-750 안이면 배정색은 항상 '보이는' 색")
    vis_n = sum(1 for a in assigned if a[5] == "가시")
    for a in assigned:
        out.append(f"  {a[0]:20s} {a[2]}  우세파장 {a[3]:>6s}nm  {a[4]:<8s} {a[5]}")
    out.append(f"  → 가시 {vis_n}/{len(assigned)} · 무채색 {len(assigned)-vis_n}")

    # ---------------- 5. 메인입자 정렬축
    out.append("[메인입자 정렬] 수명·붕괴길이 cτ")
    order = sorted(MAINS, key=lambda x: (LIFETIME[x[0]][1] is not None,
                                         LIFETIME[x[0]][1] or 0), reverse=True)
    for name, row, ch in order:
        kind, tau, note = LIFETIME[name]
        out.append(f"  {name:12s} {kind:8s} τ={'' if tau is None else f'{tau:.3g}'}  {note}")

    # ---------------- 6. 축 분할 (5 메인 × 6 독립축)
    partition = {
        "양성자": ["α 탁도"],
        "음파이온": ["Y brightness"],
        "포논": ["C 채도", "α 연보라도"],
        "양파이온": ["ΔE 색차"],
        "오메가바리온": ["h 색상", "Y 휘도", "Y whiteness", "w 두께"],
    }
    out.append("[축 분할] 5 메인이 6축을 중복 없이 덮는가")
    seen = {}
    for m, ax in partition.items():
        for a in ax:
            seen.setdefault(a, []).append(m)
    clash = {a: v for a, v in seen.items() if len(v) > 1}
    out.append(f"  쓴 축 {len(seen)} · 충돌 {clash if clash else '없음'}")

    res = "\n".join(out)
    print(res)

    # ---------------- CSV 쓰기
    with open("K22_DERIVATION_TREE.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["부모", "자녀", "부여채널", "원문행", "물리판정", "판정근거", "BR"])
        for p, c, ch, row in EDGES:
            v, why, br = PHYS[(p, c)]
            w.writerow([p, c, ch, row, v, why, "" if br is None else f"{br:.3g}"])
        for m, row, ch in MAINS:
            w.writerow([m, "(메인·직접배정)", ch, row, "자체", "5개 메인입자 · 부모 없음", ""])

    with open("K22_SPECTRAL.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["입자", "질량MeV", "콤프턴파장nm", "광자등가eV", "밴드", "가시여부", "비고"])
        for r in spec_rows:
            w.writerow(r)

    with open("K22_ASSIGNED_SPECTRAL.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["개체", "소유채널", "hex", "우세파장nm", "밴드", "가시여부", "색도xy"])
        for a in assigned:
            w.writerow(a)

    return res


if __name__ == "__main__":
    main()
