#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K22 §32 — 22비트 스태킹. 펼쳐진 22비트(6필드)를 정수 1개로 접는다.

기존 K22 정수는 19비트만 담았다(지질 3비트는 정수 밖, 상위 3비트는 패딩).
여기서는 22비트를 남김없이 접는다: 패딩 자리에 지질을 넣는다.

  K22_FULL = (개체7 << 15) | (g3 << 12) | (지질3 << 9) | (부계5 << 4) | (모계3 << 1) | 지각1

산출: K22_STACK22.csv
"""
import csv, collections, math

SRC = "K22_MASTER_FULL_128.csv"
R = list(csv.DictReader(open(SRC, encoding="utf-8")))

# 필드: 이름, 폭, 시프트, 열에서 읽는 법
LAYOUT = [
    ("개체7",  7, 15),
    ("g3",     3, 12),
    ("지질3",  3, 9),
    ("부계5",  5, 4),
    ("모계3",  3, 1),
    ("지각1",  1, 0),
]


def unfold(r):
    """행 → 6필드 (펼친 상태)"""
    k = int(r["K22"])
    return {
        "개체7": (k >> 12) & 127,
        "g3": (k >> 9) & 7,
        "지질3": int(r["b11빙상"]) * 4 + int(r["b12밤캐리어"]) * 2 + int(r["b13오로라"]),
        "부계5": int(r["b14-18"], 2),
        "모계3": int(r["b19-21"], 2),
        "지각1": int(r["b22지각"]),
    }


def stack(f):
    """6필드 → 정수 1개 (접힌 상태)"""
    v = 0
    for name, w, sh in LAYOUT:
        v |= (f[name] & ((1 << w) - 1)) << sh
    return v


def unstack(v):
    """정수 1개 → 6필드"""
    return {name: (v >> sh) & ((1 << w) - 1) for name, w, sh in LAYOUT}


def main():
    out = []
    rows = []
    rt_ok = 0
    for r in R:
        f = unfold(r)
        v = stack(f)
        b = unstack(v)
        ok = (b == f)
        rt_ok += ok
        rows.append([r["슬롯"], r["원소"]] + [f[n] for n, _, _ in LAYOUT] + [v,
                    format(v, "022b"),
                    "일치" if ok else "불일치"])
    out.append(f"접기→펴기 왕복 {rt_ok}/128")

    vals = [r[8] for r in rows]  # K22_FULL 위치
    out.append(f"K22_FULL 고유 {len(set(vals))}/128 · 최대 {max(vals)} < 2^22 {max(vals) < 2**22}")

    # 어느 비트가 실제로 쓰이나
    acc = 0
    for v in vals:
        acc |= v
    used = [b for b in range(22) if (acc >> b) & 1]
    out.append(f"22비트 중 한 번이라도 1이 된 비트 {len(used)}개: {used}")
    out.append(f"한 번도 1이 안 된 비트 {[b for b in range(22) if not (acc>>b)&1]} ← 해당 필드가 그 폭을 안 씀")

    # 필드별 실제 사용 폭
    out.append("")
    out.append("[필드별 실제 값 폭]")
    for name, w, sh in LAYOUT:
        vs = [f[name] for f in (unfold(r) for r in R)]
        need = max(1, math.ceil(math.log2(len(set(vs)))))
        out.append(f"  {name:6s} 선언 {w}비트 · 고유 {len(set(vs)):3d}종 · 실제 필요 {need}비트"
                   f" · 최대값 {max(vs)}")

    # 주소공간
    out.append("")
    out.append("[주소공간]")
    out.append(f"  선언 2^22 = {2**22:,}")
    out.append(f"  사용 = {len(set(vals))}")
    out.append(f"  밀도 = {len(set(vals))/2**22:.3e}")
    out.append(f"  정보량 = log2(128) = 7비트")

    # 기존 K22와의 관계
    diff = sum(1 for r, v in zip(R, vals) if int(r["K22"]) != v)
    out.append("")
    out.append(f"[기존 K22 대비] 값이 다른 행 {diff}/128 (지질 3비트가 새로 들어간 만큼)")
    out.append(f"  기존 K22 = 19비트(패딩 3) · K22_FULL = 22비트(패딩 0)")

    with open("K22_STACK22.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["슬롯", "원소"] + [n for n, _, _ in LAYOUT] +
                   ["K22_FULL", "22비트문자열", "왕복판정"])
        w.writerows(rows)

    res = "\n".join(out)
    print(res)
    return res


if __name__ == "__main__":
    main()
