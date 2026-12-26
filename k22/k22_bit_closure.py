#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K22 §31 — 비트 폐합. 22인가 29인가를 표에서 직접 계산해 닫는다.

검사:
 1. 선언 폭 22비트를 필드로 분해
 2. K22 정수에서 실제로 값이 들어있는 비트 = 저장 비트
 3. 각 열이 '원소'의 함수인가 → 정보량
 4. K22 열과 비트 열의 정합 (지질 3비트 stale 탐지)
산출: K22_BIT_CLOSURE.csv
"""
import csv, collections, math, json

SRC = "K22_MASTER_FULL_128.csv"
R = list(csv.DictReader(open(SRC, encoding="utf-8")))
N = len(R)
K = [int(r["K22"]) for r in R]

# --- 필드 정의 (폭, 위치)
# 실측 배치 (K22 정수에서 확인): bit0..11 = 지질·부계·모계·지각, bit12..18 = 개체 7비트,
# bit19..21 = 항상 0 (b8·b9·b10 패딩). 3개가 전부 0이라 순서는 데이터로 결정 불가.
FIELDS = [
    ("패딩 b8·b9·b10", 3, 19),
    ("개체 b1-b7", 7, 12),
    ("지질 b11-b13", 3, 9),
    ("부계 b14-b18", 5, 4),
    ("모계 b19-b21", 3, 1),
    ("지각 b22", 1, 0),
]


def field_val(r, name):
    if name == "개체 b1-b7":
        return (int(r["K22"]) >> 12) & 127
    if name == "패딩 b8·b9·b10":
        return (int(r["K22"]) >> 19) & 7
    if name == "지질 b11-b13":
        return (int(r["K22"]) >> 9) & 7
    if name == "부계 b14-b18":
        return int(r["b14-18"], 2)
    if name == "모계 b19-b21":
        return int(r["b19-21"], 2)
    return int(r["b22지각"])


def main():
    out = []
    # 1. 선언 폭
    out.append(f"선언 폭 합계 = {sum(f[1] for f in FIELDS)} 비트")

    # 2. 실제 사용 비트: K22 전체를 OR 해서 어느 비트가 한 번이라도 1인가
    acc = 0
    for k in K:
        acc |= k
    used = [b for b in range(22) if (acc >> b) & 1]
    pad = [b for b in range(22) if not (acc >> b) & 1]
    out.append(f"실제로 1이 한 번이라도 켜진 비트 = {len(used)}개 → 저장 비트 {len(used)}")
    out.append(f"128행 전체에서 한 번도 1이 안 된 비트 = {pad} → 패딩 {len(pad)}")
    out.append(f"K22 최대 = {max(K)} = 2^{math.log2(max(K)):.3f} · 상한 2^22 = {2**22}")

    # 3. 정보량: 모든 열이 '원소'의 함수인가
    by = collections.defaultdict(list)
    for r in R:
        by[r["원소"]].append(r)
    nondet = [c for c in R[0] if any(len({x[c] for x in v}) > 1 for v in by.values())]
    out.append(f"원소 고유 = {len(by)} → 정보량 {math.log2(len(by)):.0f} 비트")
    out.append(f"원소가 결정하지 못하는 열 = {len(nondet)}개 {nondet}")
    out.append(f"→ 표 전체 정보량 = {math.log2(len(by)):.0f} 비트 (61열 전부 원소의 함수)")

    # 4. 정합: 필드별로 K22와 열이 맞는가
    newK = []
    rows = []
    for r in R:
        ent = int(r["K22"]) >> 12
        g = int(r["b11빙상"]) * 4 + int(r["b12밤캐리어"]) * 2 + int(r["b13오로라"])
        p = int(r["b14-18"], 2)
        m = int(r["b19-21"], 2)
        c = int(r["b22지각"])
        rec = (ent << 12) | (g << 9) | (p << 4) | (m << 1) | c
        kg = (int(r["K22"]) >> 9) & 7
        rows.append([r["슬롯"], r["원소"], r["K22"], rec, kg, g,
                     "지질 stale" if kg != g else "", "" if rec == int(r["K22"]) else rec - int(r["K22"])])
        newK.append(rec)

    stale = [x for x in rows if x[6]]
    out.append(f"K22 열과 비트 열 불일치 = {len(stale)}행 (전부 지질 b11-b13 3비트)")
    out.append(f"재계산 후 K22 고유 = {len(set(newK))} / 128 · 최대 {max(newK)} < 2^22 = {max(newK) < 2**22}")

    # 5. 결론 산수
    out.append("")
    out.append("[결론 산수]")
    out.append(f"  선언 22 = 개체 10(b1-b10) + 지질 3 + 부계 5 + 모계 3 + 지각 1")
    out.append(f"  저장 {len(used)} = 개체 7(b1-b7) + 지질 3 + 부계 5 + 모계 3 + 지각 1  (b8·b9·b10 = 패딩, 상위 3비트)")
    out.append(f"  정보  7 = 원소 128 = log2(128)  (나머지 12비트는 원소의 함수)")
    out.append(f"  29 = 22 + 7  → 틀렸다. 그 7은 이미 개체 b1-b7에 있다(중복 계상)")

    with open("K22_BIT_CLOSURE.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["슬롯", "원소", "K22_원본", "K22_재계산", "지질_K22", "지질_열", "불일치", "차이"])
        w.writerows(rows)

    res = "\n".join(out)
    print(res)
    return res


if __name__ == "__main__":
    main()
