#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K22 §33 — 밀집 접기. 22비트 컨테이너를 21비트로 조인다.

지질이 8칸 중 4종만 쓰므로 3비트가 아니라 2비트면 된다. 재부호화하면 필드 폭 합이 21이 된다.

  K22_D21 = (개체7 << 14) | (g3 << 11) | (지질2 << 9) | (부계5 << 4) | (모계3 << 1) | 지각1

같이 계산: 7(정보) / 19(현 K22) / 21(밀집) / 22(원장) 사다리.
산출: K22_STACK21.csv
"""
import csv, math

SRC = "K22_MASTER_FULL_128.csv"
R = list(csv.DictReader(open(SRC, encoding="utf-8")))

# 지질 4종 → 2비트 재부호화 (b11b12b13 값 8칸 중 실제 4종)
def gil3(r):
    return int(r["b11빙상"]) * 4 + int(r["b12밤캐리어"]) * 2 + int(r["b13오로라"])


def unfold(r):
    k = int(r["K22"])
    return {
        "개체7": (k >> 12) & 127,
        "g3": (k >> 9) & 7,
        "지질3": gil3(r),
        "부계5": int(r["b14-18"], 2),
        "모계3": int(r["b19-21"], 2),
        "지각1": int(r["b22지각"]),
    }


def main():
    out = []
    F = [(n, unfold(r)) for n, r in zip([x["슬롯"] for x in R], R)]

    # 지질 코드표
    codes = sorted({f["지질3"] for _, f in F})
    cmap = {v: i for i, v in enumerate(codes)}
    imap = {i: v for v, i in cmap.items()}
    out.append(f"지질 실제 {len(codes)}종 {codes} → 2비트 코드 {list(cmap.values())}")

    W21 = [("개체7", 7, 14), ("g3", 3, 11), ("지질2", 2, 9),
           ("부계5", 5, 4), ("모계3", 3, 1), ("지각1", 1, 0)]
    out.append(f"필드 폭 합 = {sum(w for _, w, _ in W21)}")

    rows = []
    rt = 0
    for r in R:
        f = unfold(r)
        g2 = cmap[f["지질3"]]
        v = ((f["개체7"] << 14) | (f["g3"] << 11) | (g2 << 9)
             | (f["부계5"] << 4) | (f["모계3"] << 1) | f["지각1"])
        u = {"개체7": (v >> 14) & 127, "g3": (v >> 11) & 7, "지질2": (v >> 9) & 3,
             "부계5": (v >> 4) & 31, "모계3": (v >> 1) & 7, "지각1": v & 1}
        ok = (u["개체7"] == f["개체7"] and u["g3"] == f["g3"]
              and imap[u["지질2"]] == f["지질3"]
              and u["부계5"] == f["부계5"] and u["모계3"] == f["모계3"]
              and u["지각1"] == f["지각1"])
        rt += ok
        rows.append([r["슬롯"], r["원소"], f["개체7"], f["g3"], f["지질3"],
                     f["부계5"], f["모계3"], f["지각1"], g2, v,
                     format(v, "021b"), "일치" if ok else "불일치"])
    out.append(f"21비트 접기→펴기 왕복 {rt}/128")

    vals = [r[9] for r in rows]
    out.append(f"K22_D21 고유 {len(set(vals))}/128 · 최대 {max(vals)} < 2^21 {max(vals) < 2**21}")
    acc = 0
    for v in vals:
        acc |= v
    out.append(f"21비트 중 1이 된 비트 {sum(1 for b in range(21) if (acc>>b)&1)}개 · 안 쓰인 비트 {[b for b in range(21) if not (acc>>b)&1]}")

    # 사다리
    K19 = [int(r["K22"]) for r in R]
    out.append("")
    out.append("[주소 사다리]")
    for name, width, note in [
        ("정보", 7, "원소 128. 필드 조회 불가, 순번만"),
        ("현 K22", 19, "개체7+g3+부계5+모계3+지각1. 지질은 밖"),
        ("밀집", 21, "필드 6개 전부. 지질 2비트 재부호화"),
        ("원장", 22, "지질 3비트 그대로. 1비트 낭비"),
    ]:
        out.append(f"  {width:2d}비트  {name:6s}  2^{width} = {2**width:>9,}  {note}")
    out.append(f"  절감: 22 → 21 = {2**22-2**21:,} 주소 (절반)")
    out.append(f"  밀도(21): {len(set(vals))/2**21:.3e}")

    with open("K22_STACK21.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["슬롯", "원소", "개체7", "g3", "지질3", "부계5", "모계3", "지각1",
                    "지질2코드", "K22_D21", "21비트문자열", "왕복판정"])
        w.writerows(rows)

    res = "\n".join(out)
    print(res)
    return res


if __name__ == "__main__":
    main()
