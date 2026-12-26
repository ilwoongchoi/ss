#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K22 §36 — 구조 윤곽 측정. 61열이 몇 축인지, 행 순서가 선인지 원환인지.
산출: _outline.txt, K22_OUTLINE.csv(동치류), K22_ORBIT.csv(128칸 시간 궤도)
"""
import csv, collections

rows = list(csv.DictReader(open('K22_MASTER_FULL_128.csv', encoding='utf-8')))
H = list(rows[0].keys())
N = len(rows)


def det(a, b):
    m = collections.defaultdict(set)
    for r in rows:
        m[r[a]].add(r[b])
    return all(len(v) == 1 for v in m.values())


def tmin(t):
    h, m = t.split(':')
    return int(h) * 60 + int(m)


def main():
    out = []
    out.append(f"[표] {N}행 × {len(H)}열")

    # 1. 동치류
    nd = {h: len({r[h] for r in rows}) for h in H}
    cls, seen = [], set()
    for h in H:
        if h in seen:
            continue
        grp = [g for g in H if det(h, g) and det(g, h)]
        for g in grp:
            seen.add(g)
        cls.append(grp)
    out.append("")
    out.append(f"[동치류] 서로를 완전히 결정하는 열끼리 묶음 = {len(cls)}개")
    out.append(f"  61열 → {len(cls)}축. 나머지 {len(H)-len(cls)}열은 재부호화.")

    ident = [h for h in H if nd[h] == N]
    out.append("")
    out.append(f"[128고유 열] {len(ident)}개가 전부 같은 것(행 식별자)을 부호화")
    out.append("  " + " · ".join(ident))

    # 2. 원소가 전부를 결정하는가
    notdet = [h for h in H if not det('원소', h)]
    out.append("")
    out.append(f"[원소 → 전 열] 결정 못 하는 열 {len(notdet)}개 {notdet}")
    out.append("  → 한 행의 정보량 = log2(128) = 7비트. 61열은 7비트의 61가지 읽기.")

    # 3. 궤도: 슬롯 순서가 시간 순서인가
    sq = sorted(rows, key=lambda r: int(r['슬롯']))
    ts = [tmin(r['시간']) for r in sq]
    inc = sum(1 for i in range(len(ts) - 1) if ts[i] <= ts[i + 1])
    lap = collections.Counter(r['랩'] for r in sq)
    out.append("")
    out.append("[궤도] 슬롯 1..128 의 시간")
    out.append(f"  단조 증가 쌍 {inc}/{len(ts)-1}  (역행 {len(ts)-1-inc}쌍)")
    out.append(f"  랩 구성 {dict(lap)}")
    out.append(f"  슬롯 1-3 {[r['시간'] for r in sq[:3]]} ... 슬롯 118-120 {[r['시간'] for r in sq[117:120]]}")
    out.append(f"  슬롯 121-128 {[r['시간'] for r in sq[120:]]}")
    out.append(f"  마지막 {sq[-1]['시간']} → 처음 {sq[0]['시간']} = 고리 닫힘")

    # 4. 간격
    l1 = [tmin(sq[i]['시간']) for i in range(120)]
    gaps1 = collections.Counter(l1[i + 1] - l1[i] for i in range(len(l1) - 1))
    l2 = [tmin(sq[i]['시간']) for i in range(120, 128)]
    gaps2 = collections.Counter(l2[i + 1] - l2[i] for i in range(len(l2) - 1))
    out.append("")
    out.append(f"[간격] 랩1 {dict(gaps1)} 분  ·  랩2 {dict(gaps2)} 분")
    out.append(f"  24h/128 = {1440/128:.2f}분  ·  24h/64 = {1440/64:.1f}분")
    out.append(f"  랩1 {len(l1)}칸 × {1440/128:.2f}분 = {len(l1)*1440/128:.0f}분 ({len(l1)*1440/128/60:.2f}h)")

    # 5. 랩2 8칸이 랩1 어느 칸과 겹치나
    over = []
    for i in range(120, 128):
        t = tmin(sq[i]['시간'])
        cand = [j + 1 for j in range(120) if tmin(sq[j]['시간']) == t]
        over.append((i + 1, sq[i]['시간'], cand))
    out.append("")
    out.append("[겹침] 랩2 8칸이 랩1의 같은 시각 칸과 겹치는가")
    hit = [o for o in over if o[2]]
    out.append(f"  겹침 {len(hit)}/8  {hit if hit else '없음 (= 랩2는 랩1과 다른 시각 격자)'}")

    # 6. K22 필드가 행 식별자와 단사인가
    k22 = [int(r['K22']) for r in rows]
    out.append("")
    out.append(f"[주소] K22 고유 {len(set(k22))}/128 · 최대 {max(k22)} < 2^{max(k22).bit_length()}")
    out.append(f"  2^7=128 로 128행 전부 주소 지정 가능 = {2**7 >= 128}")

    # CSV
    with open('K22_OUTLINE.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['축번호', '대표열', '열수', '고유값수', '열목록'])
        for i, g in enumerate(cls, 1):
            w.writerow([i, g[0], len(g), nd[g[0]], ' | '.join(g)])
    with open('K22_ORBIT.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['슬롯', '시간', '랩', '원소', 'K22', '분', '랩내간격'])
        prev = None
        for r in sq:
            t = tmin(r['시간'])
            w.writerow([r['슬롯'], r['시간'], r['랩'], r['원소'], r['K22'], t,
                        '' if prev is None else t - prev])
            prev = t

    res = "\n".join(out)
    print(res)
    open('_outline.txt', 'w', encoding='utf-8').write(res)
    return res


if __name__ == '__main__':
    main()
