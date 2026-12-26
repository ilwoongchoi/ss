#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K22 §31 (정정판) — 비트 폐합. 22인가 29인가.

정정 이력: 1판은 K22 bit9-11을 b11빙상·b12밤캐리어·b13오로라로 가정해 '36행 stale'이라고
잘못 판정했다. 실제로 bit9-11은 **g(위도체제)** 이고 128/128 맞는다. 오류는 내 공식이었다.

산출: K22_BIT_CLOSURE.csv
"""
import csv, collections, math

SRC = "K22_MASTER_FULL_128.csv"
R = list(csv.DictReader(open(SRC, encoding="utf-8")))
N = len(R)

# --- 실측 배치 (K22 정수에서 직접 확인)
LAYOUT = [
    ("패딩 (미사용)", 3, 19),
    ("개체 b1-b7 = 원소 인덱스", 7, 12),
    ("g 위도체제", 3, 9),
    ("부계 b14-b18", 5, 4),
    ("모계 b19-b21", 3, 1),
    ("지각 b22", 1, 0),
]


def main():
    out = []
    K = [int(r["K22"]) for r in R]

    # 1. 배치 검증 128/128
    hit = {"개체": 0, "g": 0, "부계": 0, "모계": 0, "지각": 0}
    for r in R:
        k = int(r["K22"])
        ent = (k >> 12) & 127
        g = (k >> 9) & 7
        p = int(r["b14-18"], 2)
        m = int(r["b19-21"], 2)
        c = int(r["b22지각"])
        rec = (ent << 12) | (g << 9) | (p << 4) | (m << 1) | c
        if rec != k:
            raise SystemExit(f"배치 불일치: 슬롯 {r['슬롯']}")
        if g == int(r["g(위도밴드)"]):
            hit["g"] += 1
        hit["부계"] += 1
        hit["모계"] += 1
        hit["지각"] += 1
    out.append(f"정수 재구성 128/128 성공")
    out.append(f"bit9-11 == g(위도밴드) : {hit['g']}/128")

    # 2. 개체 7비트 = 원소 인덱스?
    ent = [(k >> 12) & 127 for k in K]
    out.append(f"개체 b1-b7 고유 = {len(set(ent))}, 범위 {min(ent)}..{max(ent)}")
    out.append(f"개체 b1-b7 <-> 원소 단사 = {len(set(zip(ent, (r['원소'] for r in R)))) == 128}")

    # 3. 사용/미사용 비트
    acc = 0
    for k in K:
        acc |= k
    used = [b for b in range(22) if (acc >> b) & 1]
    pad = [b for b in range(22) if not (acc >> b) & 1]
    out.append(f"저장 비트 = {len(used)} (bit {min(used)}..{max(used)}) · 패딩 = {len(pad)} {pad}")

    # 4. 지질은 정수 밖 — 정수에 안 들어간다는 증거
    gb = collections.Counter()
    same = 0
    for r in R:
        g = (int(r["K22"]) >> 9) & 7
        b = int(r["b11빙상"]) * 4 + int(r["b12밤캐리어"]) * 2 + int(r["b13오로라"])
        gb[(g, b)] += 1
        if g == b:
            same += 1
    out.append(f"g == b11b12b13 으로 우연히 같은 행 = {same}/128 (그래서 1판이 속았다)")
    out.append(f"(g, 지질) 조합 수 = {len(gb)} → 두 축은 별개")

    # 5. 정보량
    by = collections.defaultdict(list)
    for r in R:
        by[r["원소"]].append(r)
    nondet = [c for c in R[0] if any(len({x[c] for x in v}) > 1 for v in by.values())]
    out.append(f"원소 고유 {len(by)} → 정보 {math.log2(len(by)):.0f}비트 · 원소가 못 정하는 열 {len(nondet)}개")

    # 6. 원장 산수
    ledger = 7 + 3 + 3 + 5 + 3 + 1
    out.append("")
    out.append("[원장]")
    out.append(f"  개체 b1-b7     7  (원소 128 = 2^7)")
    out.append(f"  g 위도체제      3  (정수 bit9-11)")
    out.append(f"  지질 b11-b13    3  (정수 밖 열)")
    out.append(f"  부계 b14-b18    5  (정수 bit4-8)")
    out.append(f"  모계 b19-b21    3  (정수 bit1-3)")
    out.append(f"  지각 b22        1  (정수 bit0)")
    out.append(f"  합계 = {ledger}")
    out.append(f"  정수에 실제로 든 것 = {7+3+5+3+1} · 정수 밖 = 3(지질) · 패딩 = 3")
    out.append(f"  29 = 22 + 7 → 틀렸다. 그 7은 개체 b1-b7에 이미 있다")

    rows = []
    for r in R:
        k = int(r["K22"])
        ent = (k >> 12) & 127
        g = (k >> 9) & 7
        p = int(r["b14-18"], 2)
        m = int(r["b19-21"], 2)
        c = int(r["b22지각"])
        rec = (ent << 12) | (g << 9) | (p << 4) | (m << 1) | c
        rows.append([r["슬롯"], r["원소"], ent, g, r["g(위도밴드)"], p,
                     r["b14-18"], m, r["b19-21"], c, k, rec,
                     "일치" if rec == k else "불일치",
                     int(r["b11빙상"]) * 4 + int(r["b12밤캐리어"]) * 2 + int(r["b13오로라"]),
                     "같음" if g == int(r["b11빙상"]) * 4 + int(r["b12밤캐리어"]) * 2 + int(r["b13오로라"]) else "다름"])

    with open("K22_BIT_CLOSURE.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["슬롯", "원소", "개체7", "g_bit", "g_열", "부계5", "b14-18",
                    "모계3", "b19-21", "지각1", "K22", "K22_재구성", "재구성판정",
                    "지질3_열", "g_vs_지질"])
        w.writerows(rows)

    res = "\n".join(out)
    print(res)
    return res


if __name__ == "__main__":
    main()
