#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K22 §39 — 알파센타우리 근처 성간물질의 금 생성 연산.
요청: 임의의 물리 상황을 실제로 계산하라.
1) 실제 핵합성 계산 (r-process, 희석, 혼합 시간)
2) K22 계에 그대로 넣었을 때 기계가 내놓는 답
산출: _stellar.txt
"""
import math

# ── 상수
u = 1.66053907e-24          # g
Msun = 1.98892e33           # g
pc = 3.0856775814913673e18  # cm
ly = 9.4607304725808e17     # cm
G = 6.67430e-8              # cgs
year = 3.15576e7            # s

# ── 태양계 금 존재도 (Asplund et al. 2009 광구값)
A_Au = 0.91                 # log eps, A(H)=12
Au_H_number = 10 ** (A_Au - 12)      # 원자수비
Au_massfrac_solar = Au_H_number * 197 / 1.4
Au_meteoritic = 1.87e-7     # CI 콘드라이트 질량분율 (0.187 µg/g)

# ── 알파센타우리
RA_h, RA_m = 14, 39.6
Dec = -60.83                # 도
d_pc = 1.339                # pc (4.37 ly)
d_cm = d_pc * pc

# ── r-process 조건 (NS 합병 킬로노바)
Ye = 0.20                   # 전자분율 (중성자 과잉)
T_rp = 1.0e9                # K, freeze-out 온도
t_rp = 1.0                  # s
M_ej = 0.05                 # M_sun, 총 r-process 분출량 (GW170817 급)
Au_frac_ej = 1.0e-4         # 분출물 중 금 질량분율 (A~197 대표)


def band_g(lat):
    a = abs(lat)
    for g, hi in [(0, 37), (1, 39), (2, 41), (3, 51.75), (4, 53.2), (5, 54.4), (6, 55.9), (7, 999)]:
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


def main():
    out = []
    out.append("=" * 62)
    out.append("1부. 실제 계산: 알파센타우리 근처 성간물질의 금")
    out.append("=" * 62)

    out.append("")
    out.append("[A. 지금 거기 있는 금의 양]")
    out.append(f"  태양 광구 금 존재도 A(Au) = {A_Au}")
    out.append(f"  원자수비 Au/H = 10^({A_Au}-12) = {Au_H_number:.2e}")
    out.append(f"  질량분율(광구) = {Au_massfrac_solar:.2e} · 운석값 = {Au_meteoritic:.2e} (약 100배 차이, 광구값 불확실)")
    nH = 0.1
    out.append(f"  국부 성간물질 밀도 n_H = {nH} cm^-3 (국부거품 내부)")
    nAu = Au_H_number * nH
    rho_Au = nAu * 197 * u
    out.append(f"  → n(Au) = {nAu:.1e} cm^-3")
    out.append(f"  → ρ(Au) = {rho_Au:.2e} g/cm^3")
    V_sphere = 4 / 3 * math.pi * (1.0 * pc) ** 3
    out.append(f"  반경 1 pc 구 안의 금 질량 = {rho_Au * V_sphere:.2e} g = {rho_Au * V_sphere/1e3:.2e} kg")

    out.append("")
    out.append("[B. 한 번의 NS 합병이 만드는 금]")
    M_Au = M_ej * Au_frac_ej
    out.append(f"  분출량 {M_ej} M_sun × 금 질량분율 {Au_frac_ej:.0e} = {M_Au:.1e} M_sun")
    out.append(f"  = {M_Au * Msun:.2e} g = {M_Au * Msun / 5.972e27:.1f} 지구질량")
    out.append(f"  조건: Ye={Ye} (중성자 과잉), T_freeze={T_rp:.0e} K, 지속 {t_rp} s")
    out.append("  경로: (n,γ) 연쇄로 A~197까지 올라간 뒤 β-붕괴로 안정 Au-197에 정지")
    out.append(f"  A=197 안정 동위체 비율: Au-197 100% (Au-198은 t1/2 2.7일)")

    out.append("")
    out.append("[C. 거리별 희석 농도]")
    out.append(f"  {'거리':>8s} {'부피cm^3':>11s} {'ρ(Au) g/cm^3':>14s} {'국부 대비':>10s}")
    for dd in [1, 10, 100]:
        V = 4 / 3 * math.pi * (dd * pc) ** 3
        rho = M_Au * Msun / V
        out.append(f"  {dd:>6d}pc {V:11.2e} {rho:14.2e} {rho/rho_Au:10.1f}x")

    out.append("")
    out.append("[D. 혼합 시간]")
    for v in [1, 10]:
        t = 10 * pc / (v * 1e5)
        out.append(f"  10 pc를 {v} km/s로 섞는 시간 = {t:.2e} s = {t/year/1e6:.1f} Myr")
    out.append("  → 국부거품 규모(100 pc) 혼합은 100 Myr 급. 금은 '지금 만들어지는' 게 아니라 축적된 것")

    out.append("")
    out.append("[E. 알파센타우리 위치]")
    out.append(f"  RA {RA_h}h{RA_m}m · Dec {Dec}° · 거리 {d_pc} pc ({d_pc*3.2616:.2f} ly)")
    out.append(f"  분광형 G2V + K1V + M5.5V")

    out.append("")
    out.append("=" * 62)
    out.append("2부. K22 계에 그대로 넣으면 무슨 답이 나오나")
    out.append("=" * 62)

    out.append("")
    out.append("[F. 좌표 변환 시도]")
    out.append(f"  K22의 위치 축 = 지구 위도(g) + 24시간(시간). 별 좌표를 넣을 자리가 없다.")
    out.append(f"  억지로 적경/적위를 위도로 넣으면:")
    g = band_g(Dec)
    out.append(f"    Dec {Dec}° → |위도| 60.83 → g = {g}")
    out.append(f"    겨울낮 길이 = {winter_day(Dec):.2f}h · 정오 태양 = {90-abs(Dec)-23.44:.1f}°")
    out.append(f"    b13 오로라 = 1 (55.9° 이상)")
    out.append(f"  → 기계는 '오로라타원권, 겨울낮 {winter_day(Dec):.1f}시간'이라고 답한다.")
    out.append("  → 알파센타우리에 오로라도 겨울낮도 없다. 이것은 계산이 아니라 범주 오류다.")

    out.append("")
    out.append("[G. 이 입력에 대해 K22가 내놓는 행 수]")
    out.append("  0행. 원소·암석·색·입자·시간슬롯 전부 없음.")
    out.append("  이유: 128행은 지구 표면 128지점이고, 그 주소는 지구 위도 + 24시간이다.")
    out.append("  알파센타우리는 그 주소공간 밖이다. 표에 없으니 답이 없다.")

    out.append("")
    out.append("[H. 결론]")
    out.append("  금 생성은 위 [A]-[E]로 계산된다. 이건 물리이고, 입력이 무엇이든 계산된다.")
    out.append("  K22는 이 계산을 하지 않는다. K22가 하는 것은 '지구 표면 128지점의 라벨 조회'다.")
    out.append("  둘은 다른 계다. K22에 금 핵합성을 물으면 답은 0행이다.")

    res = "\n".join(out)
    print(res)
    open('_stellar.txt', 'w', encoding='utf-8').write(res)
    return res


if __name__ == '__main__':
    main()
