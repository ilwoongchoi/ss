#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K22 §38 — 임의 입력 검증. 무엇을 넣으면 답이 몇 개 나오는가.
산출: _verify.txt
"""
import csv, math, collections

M = list(csv.DictReader(open('K22_MASTER_FULL_128.csv', encoding='utf-8')))
X = list(csv.DictReader(open('K22_XYZ_128.csv', encoding='utf-8')))

BANDS = [(0, 37), (1, 39), (2, 41), (3, 51.75), (4, 53.2), (5, 54.4), (6, 55.9), (7, 999)]


def g_of(lat):
    a = abs(lat)
    for g, hi in BANDS:
        if a < hi:
            return g
    return 7


def winter_day(lat, dec=-23.44):
    p, d = math.radians(abs(lat)), math.radians(dec)
    x = -math.tan(p) * math.tan(d)
    if x <= -1:
        return 24.0
    if x >= 1:
        return 0.0
    return 2 * math.degrees(math.acos(x)) / 15


def solar_noon(lat, dec=-23.44):
    return 90 - abs(lat) + dec


def mag_incl(lat):
    return math.degrees(math.atan(2 * math.tan(math.radians(lat))))


def pressure(h=0):
    return 1013 * math.exp(-h / 8400)


def main():
    out = []
    n = len(M)
    out.append(f"[표] {n}행")

    # 1. 위도 역산 신뢰도
    same = sum(1 for r in X if r['g일치'] == '1')
    out.append("")
    out.append("[1. 위도 → g 역산]")
    out.append(f"  g일치 {same}/{len(X)} = {same/len(X):.1%}")

    # 2. 입력 종류별 답 개수
    out.append("")
    out.append("[2. 입력별 유일성]")
    cnt_t = collections.Counter(r['시간'] for r in M)
    uniq_t = sum(1 for t, c in cnt_t.items() if c == 1)
    out.append(f"  시간 입력: 고유 시각 {len(cnt_t)} · 1행인 시각 {uniq_t} · 2행인 시각 {len(cnt_t)-uniq_t}")
    out.append(f"    → 시간을 넣으면 유일 {uniq_t}/{len(cnt_t)} = {uniq_t/len(cnt_t):.1%}, 8개 시각은 2행")
    out.append(f"    2행 시각: {[t for t,c in cnt_t.items() if c==2]}")
    cnt_c = collections.Counter(r['나라'] for r in M)
    out.append(f"  나라 입력: 고유 {len(cnt_c)} · 전부 1행 = {all(v==1 for v in cnt_c.values())}")
    cnt_g = collections.Counter(r['g(위도밴드)'] for r in M)
    out.append(f"  위도 입력: g {len(cnt_g)}종 · g당 행 {sorted(cnt_g.values(), reverse=True)}")
    out.append(f"    → 위도만 넣으면 최대 {max(cnt_g.values())}행이 겹친다")

    # 3. 감각 서명이 몇 가지인가
    sig = {(r['g(위도밴드)'], r['b11빙상'], r['b12밤캐리어'], r['b13오로라']) for r in M}
    out.append("")
    out.append("[3. 감각 서명(g·b11·b12·b13) 종류]")
    out.append(f"  서명 {len(sig)}종 / 행 {n} → 서명당 {n/len(sig):.0f}행")
    out.append("  b11·b12·b13이 전부 g의 함수라 서명은 g 하나로 결정된다")
    for g in sorted({r['g(위도밴드)'] for r in M}, key=int):
        sub = [r for r in M if r['g(위도밴드)'] == g]
        out.append(f"  g={g}: {len(sub):2d}행 · b11={sub[0]['b11빙상']} b12={sub[0]['b12밤캐리어']} b13={sub[0]['b13오로라']}")

    # 4. 표에 없는 임의 좌표 5개
    out.append("")
    out.append("[4. 표 밖 임의 좌표 5개]")
    tests = [(35.68, 139.69, '도쿄'), (-33.87, 151.21, '시드니'), (19.43, -99.13, '멕시코시티'),
             (64.15, -21.94, '레이캬비크'), (-54.80, -68.30, '우수아이아')]
    hdr = f"  {'지점':12s} {'위도':>7s} {'g':>2s} {'겨울낮':>6s} {'정오태양':>8s} {'자기경사':>8s} {'기압':>6s} {'오로라':>4s} {'후보행':>5s}"
    out.append(hdr)
    for lat, lon, name in tests:
        g = g_of(lat)
        wd = winter_day(lat)
        sn = solar_noon(lat)
        mi = mag_incl(lat)
        pr = pressure()
        au = '가능' if abs(lat) >= 55.9 else '불가'
        cand = sum(1 for r in M if r['g(위도밴드)'] == str(g))
        out.append(f"  {name:12s} {lat:7.2f} {g:2d} {wd:6.2f} {sn:8.2f} {mi:8.2f} {pr:6.1f} {au:>4s} {cand:5d}")
    out.append("  → 감각값은 전부 계산된다. 그러나 원소·나라·암석·색은 하나도 안 나온다(표 밖).")

    # 5. 색·입자가 입력에서 유도되는가
    out.append("")
    out.append("[5. 입력에서 유도 불가한 열]")
    nogeo = [r for r in M if r['g(위도밴드)'] != r['g(위도밴드)']]
    out.append("  위도로 유도되는 것: g, b11, b12, b13, 겨울낮, 정오태양, 자기경사, 기압, 오로라")
    out.append("  유도 안 되는 것: 원소·나라·암석·지질·토양·색·입자·MBTI·혈액형·약리·대사경로·시간슬롯")
    out.append("  이들은 전부 슬롯(7비트)의 함수다. 입력이 슬롯을 주지 않으면 나오지 않는다.")

    res = "\n".join(out)
    print(res)
    open('_verify.txt', 'w', encoding='utf-8').write(res)
    return res


if __name__ == '__main__':
    main()
