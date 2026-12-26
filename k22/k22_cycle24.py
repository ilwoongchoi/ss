#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K22 §30 — 24시간 사이클 = 5개 메인입자 디스패치 표
원문: notes3 2841-2897 (중복 337f59c1 동일), 3001 (24시간 5-주기 규칙)

구조:
  층 A(2841-2863) 사건 서술 / 층 B(2865-2887) 라벨만
  → 같은 12칸 문자판 2층 = 24시간
  5개 메인입자 = 5개 연산자(감각·각도·수축·연결·관계) 디스패치
"""
import csv
from k22_derivation import MASS, compton, band, dominant_wavelength, VIS_LO, VIS_HI

# ---- 5개 연산자 = 5개 메인입자 (배정 근거는 K22_CYCLE24.md)
OPERATORS = {
    "감각": ("음파이온", "brightness", "#adc1cf", "10시반 감각 마이크로파 ↔ 3632 전자 마이크로파"),
    "각도": ("오메가바리온", "색상 h", "#dfded7", "3624 'omegabaryon(각도. 세개로 나눠짐)' 명시"),
    "수축": ("양성자", "탁도 α", "#89939e", "938MeV 중 99%가 결합에너지 = 수축이 질량"),
    "연결": ("포논", "채도 C + 연보라도", "#d6b7ff", "격자 연결 모드. 원문에서 유일하게 채널 2개"),
    "관계": ("양파이온", "색차 ΔE", "#c59986", "ΔE는 절대색이 아니라 두 색 사이 관계량"),
}

# ---- 층 B 라벨 (2865-2887) — 12칸
LABELS_B = {
    1: ["감각"], 2: ["연결"], 3: ["관계"], 4: ["관계"],
    5: ["감각", "각도", "수축", "연결"],
    6: ["각도"], 7: ["수축"], 8: ["연결"], 9: ["관계"],
    10: ["감각"], 11: ["각도"], 12: ["관계"],
}

# ---- 층 A 사건 (2841-2863)
EVENT_A = {
    1: "빛을 만들고 시간이 생긴다 (시간 자체가 빛)",
    2: "양전자가 생기고 공간과 함께 뒤를 보는 눈(양심)이 생긴다",
    3: "뒤를 돌아보고 나를 만든다 = 빛 반대방향의 먹음",
    4: "방향을 안으로 튼다. 양심 발동 → 나를 먹음 / 물질 발동 → 타를 먹음. 나를 먹으면 10시로 웜홀",
    5: "두 가지 잘못(빛을 만든 것/먹은 것)을 뒤돌아봄. 뼈에서 CaCO3로 옆 웜홀",
    6: "섭취 → 염기·소변·glucose 후식 → 인내해 인(phosphorus)",
    7: "성장은 먼저 잡고, 수축은 먹는 것을 안 잡고 각도를 놓는다. 성장 바꾸는 건 스톱 뒤로 포논 각도",
    8: "잡고 수축·각도 수축·각도 수축 → 수축 연결 관계 관계 → 관계 감각 각도",
    9: "관계 관계 또는 각도(우각도) 그렐린",
    10: "관계",
    11: "뼈 아래로 내려가 감각 수축",
    12: "수축 감각 연결 관계 관계 — 뼈 말고 인을 태워, 공간 당 태워, 운동 황 태워, 직선",
}

# ---- 상수: 성장 구간 −1 → 0
GROWTH = {1: -1.00, 2: -0.75, 3: -0.50, 4: -0.25, 5: 0.00}

PHASE = {
    1: "성장", 2: "성장", 3: "성장", 4: "성장",
    5: "성장→물질보충", 6: "물질보충", 7: "물질보충", 8: "물질보충",
    9: "물질보충", 10: "물질보충", 11: "회복", 12: "재순환",
}

# 관계 두 번 연속(3·4시반)의 구분 — 사용자 지정
REL_TWO = {
    3: "관계①=자아를 거는 것",
    4: "관계②=무게를 줘서 아래로 누르거나, 아래에서 도르래 당겨 올라가는 것",
}

CYCLE5 = ["감각", "각도", "수축", "연결", "관계"]


def fit_period5():
    """12칸에 주기5를 맞춰보고 잔차를 센다."""
    best = None
    single = {k: v[0] for k, v in LABELS_B.items() if len(v) == 1}
    for start in range(5):
        for direction in (1, -1):
            res = []
            for k in range(1, 13):
                if k not in single:
                    continue
                want = CYCLE5[(start + direction * (k - 6)) % 5]
                res.append((k, single[k], want, single[k] == want))
            hit = sum(1 for r in res if r[3])
            if best is None or hit > best[0]:
                best = (hit, len(res), start, direction, res)
    return best


def main():
    out = []
    n = fit_period5()
    out.append(f"[주기5 적합] 최적 시작={CYCLE5[n[2]]} 방향={n[3]:+d} → 적중 {n[0]}/{n[1]}")
    for k, got, want, ok in n[4]:
        out.append(f"   {k:2d}시반  실제 {got:<4s} 예측 {want:<4s} {'O' if ok else 'X'}")

    rows = []
    # 두 층을 24칸으로 편다: 층B=낮, 층A=밤 (명시 가정)
    for layer, labels, tag in (("낮", LABELS_B, "층B 2865-2887"), ("밤", None, "층A 2841-2863")):
        for k in range(1, 13):
            labs = labels[k] if labels else LABELS_B[k]
            op = labs[0] if len(labs) == 1 else "복합"
            particle, ch, hexv, why = OPERATORS.get(op, ("복합", "4채널", "#cccccc",
                                                         "5시반 = 갖고올라온 것을 4연산자로 인계"))
            nm, _, _ = dominant_wavelength(hexv)
            rows.append([
                tag, layer, f"{k}시반", PHASE.get(k, ""),
                "" if k not in GROWTH else f"{GROWTH[k]:+.2f}",
                "+".join(labs), op, particle, ch, hexv,
                "" if nm is None else f"{nm:.0f}", band(nm),
                "가시" if nm else "무채색",
                EVENT_A.get(k, ""), REL_TWO.get(k, ""),
            ])

    out.append("[24칸 표]")
    for r in rows:
        out.append(f"  {r[1]}{r[2]:>6s} {r[3]:<12s} {r[4]:>6s}  {r[5]:<20s} → {r[7]:<8s} {r[9]} {r[10]:>4s}nm {r[11]}")

    # 입자 자체에 파장이 있는가
    out.append("[입자 vs 배정색] 두 층의 판정")
    for op, (p, ch, hexv, why) in OPERATORS.items():
        m = MASS.get(p)
        lc = compton(m) if m else None
        nm_p = None if lc is None else lc * 1e9
        nm_c, _, _ = dominant_wavelength(hexv)
        out.append(f"  {op} = {p:<8s} 입자 파장 {('무한' if nm_p is None else f'{nm_p:.4g}nm'):>10s} "
                   f"{'불가' if nm_p is None or not (VIS_LO <= nm_p <= VIS_HI) else '가시':<4s}"
                   f" | 배정색 {hexv} → {'' if nm_c is None else f'{nm_c:.0f}nm'} {band(nm_c)}")

    with open("K22_CYCLE24.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["층", "낮밤", "시각", "국면", "성장값", "라벨", "연산자", "입자",
                    "채널", "hex", "우세파장nm", "밴드", "가시", "사건(층A)", "관계이중"])
        w.writerows(rows)

    res = "\n".join(out)
    print(res)
    return res


if __name__ == "__main__":
    main()
