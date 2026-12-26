# -*- coding: utf-8 -*-
"""K22 단면 공간 생성기
1) 원소 기하층: Z=1..118 전자배치(Madelung) → 블록/주기/족/최외각 (n,l) + 구면조화 단면
2) 물 층: Grotthuss 사슬 (H3O+ ⇄ H2O ⇄ OH-, D+/OD-) + ortho/para 스핀 표식
3) 캐리어 층: b5-b7 8조합 → 입자 → 8D 차원 링
4) 운반 동사 층: 폐기역할 5값(수면·운반·처리·배출·암흑저장) = 벡터가 공간에서 하는 일
출력: K22_ELEMENT_GEOM.csv, K22_CROSSSECTION.svg
"""
import csv, math, cmath

SYM = ("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn "
       "Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd "
       "Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th "
       "Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og").split()
assert len(SYM) == 118

ORDER = [('1s',2),('2s',2),('2p',6),('3s',2),('3p',6),('4s',2),('3d',10),('4p',6),('5s',2),('4d',10),
         ('5p',6),('6s',2),('4f',14),('5d',10),('6p',6),('7s',2),('5f',14),('6d',10),('7p',6)]
NR = {'s':0,'p':1,'d':2,'f':3}

def config(z):
    left, out = z, []
    for orb, cap in ORDER:
        if left <= 0: break
        take = min(cap, left); left -= take
        out.append((orb, take))
    return out

def geom(z):
    cfg = config(z)
    last_orb = cfg[-1][0]
    n = int(last_orb[0]); l = NR[last_orb[1]]
    blk = last_orb[1]
    # 주기 = 마지막으로 채워진 껍질의 n (f블록은 n-1 껍질이 최외각이므로 n-2가 주기)
    period = {'s': n, 'p': n, 'd': n + 1, 'f': n + 2}[blk]
    # 족: 최외각 s+p 전자수(1-2, 13-18), d블록은 (n-1)d + ns, f블록은 란타넘족 3 / 악티넘족 3
    if blk in 'sp':
        v = 0
        for orb, c in cfg:
            if orb[0] == str(period) and orb[1] in 'sp': v += c
        group = v if v <= 2 else v + 10
    elif blk == 'd':
        d = sum(c for orb, c in cfg if orb == f'{period-1}d')
        s = sum(c for orb, c in cfg if orb == f'{period}s')
        group = d + s if d + s < 10 else 10 + (s if d >= 10 else 0)
        group = d + s
    else:
        group = 3
    return dict(Z=z, sym=SYM[z-1], block=blk, period=period, n=n, l=l, group=group,
                valence=f'{n}{"spdf"[l]}', config=' '.join(f'{o}{c}' for o, c in cfg))

# 구면조화 실함수 (l<=3) — 단면(|Y|) 극좌표
def real_Y(l, m, theta, phi):
    ct, st = math.cos(theta), math.sin(theta)
    if l == 0:
        return 0.28209
    if l == 1:
        return {0: 0.4886*ct, 1: -0.4886*st*math.cos(phi), -1: -0.4886*st*math.sin(phi)}[m]
    if l == 2:
        return {-2: 0.5463*st*st*math.sin(2*phi), -1: -1.0925*st*ct*math.cos(phi),
                0: 0.6308*(3*ct*ct-1), 1: -1.0925*st*ct*math.sin(phi),
                2: 0.5463*st*st*math.cos(2*phi)}[m]
    return {0: 0.3732*ct*(5*ct*ct-3), 1: -0.4570*st*(5*ct*ct-1)*math.cos(phi),
            -1: -0.4570*st*(5*ct*ct-1)*math.sin(phi), 2: 0.3862*st*st*ct*math.cos(2*phi),
            -2: 0.3862*st*st*ct*math.sin(2*phi), 3: -0.5900*st**3*math.cos(3*phi),
            -3: -0.5900*st**3*math.sin(3*phi)}[m]

def polar_path(l, m, cx, cy, R, rot=0.0, steps=360):
    pts = []
    mx = 0.0
    for i in range(steps):
        th = math.pi*i/steps; ph = 0.0
        v = abs(real_Y(l, m, th, ph)); mx = max(mx, v)
    mx = mx or 1.0
    for i in range(steps):
        th = 2*math.pi*i/steps
        v = abs(real_Y(l, m, th, 0.0))/mx
        r = R*v
        x = cx + r*math.sin(th)*math.cos(rot) - r*math.cos(th)*math.sin(rot)
        y = cy - (r*math.cos(th)*math.cos(rot) + r*math.sin(th)*math.sin(rot))
        pts.append(f'{x:.1f},{y:.1f}')
    return 'M' + ' L'.join(pts) + ' Z'

els = [geom(z) for z in range(1, 119)]
with open('K22_ELEMENT_GEOM.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['Z','sym','block','period','group','n','l','valence','config'])
    w.writeheader(); w.writerows(els)

# ---------- SVG ----------
W, H = 1500, 1080
P = []
P.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
P.append('<rect width="100%" height="100%" fill="#0b0d10"/>')
P.append('<style>text{font-family:ui-sans-serif,system-ui,sans-serif;fill:#e8ecf1}'
         '.t{font-size:22px;font-weight:700}.s{font-size:13px;fill:#9fb0c0}.l{font-size:12px;fill:#c8d4e0}'
         '.mono{font-family:ui-monospace,monospace}</style>')
P.append('<text class="t" x="40" y="44">K22 단면 공간 — 원소 기하 / 물 층 / 캐리어 층 / 운반 동사</text>')
P.append('<text class="s" x="40" y="68">L0 원소 오비탈 단면 (|Y_lm|, l=0..3) · L1 물 개체 사슬 · L2 캐리어 8채널 · L3 운반 동사 5값</text>')

# Panel A: orbitals
P.append('<text class="t" x="40" y="110">L0. 원소 기하 — 최외각 오비탈 단면</text>')
orb = [(0,'s (l=0)','구형'),(1,'p (l=1)','덤벨'),(2,'d (l=2)','네잎+도넛'),(3,'f (l=3)','여섯잎')]
for i,(l,name,shape) in enumerate(orb):
    cx, cy = 150+i*180, 230
    for m in range(-l, l+1):
        P.append(f'<path d="{polar_path(l,m,cx,cy,62,rot=m*0.35)}" fill="none" stroke="{"#4fd1c5" if m==0 else "#7aa2f7"}" stroke-width="1.4" opacity="0.9"/>')
    P.append(f'<text class="l" x="{cx}" y="318" text-anchor="middle">{name}</text>')
    P.append(f'<text class="s" x="{cx}" y="336" text-anchor="middle">{shape}</text>')

# 블록 분포 (실측)
from collections import Counter
cnt = Counter(e['block'] for e in els)
x0 = 940
P.append('<text class="t" x="940" y="110">118원소 블록 분포 (Madelung)</text>')
for i,(b,lab) in enumerate([('s','s 블록 (알칼리/알칼리토)'),('p','p 블록'),('d','d 블록 (전이)'),('f','f 블록 (란타/악티)')]):
    y = 145 + i*30
    P.append(f'<rect x="{x0}" y="{y-12}" width="{cnt[b]*4}" height="16" fill="#4fd1c5" opacity="{0.35+0.15*i}"/>')
    P.append(f'<text class="l" x="{x0+cnt[b]*4+8}" y="{y}">{lab} — {cnt[b]}종</text>')
P.append('<text class="s" x="940" y="286">Fe(26) = d블록 · 4주기 · 8족 · 3d6 4s2 · 최외각 l=2</text>')
P.append('<text class="s" x="940" y="304">H(1) = s블록 · 1주기 · 1s1 · l=0</text>')
P.append('<text class="s" x="940" y="322">U(92) = f블록 · 7주기 · 5f4(Madelung) · l=3</text>')
P.append('<text class="s" x="940" y="340">주의: 전자배치는 Madelung(n+l) 규칙 기준. Cr·Cu·Nb·Mo·Ru·Rh·Pd·Ag·Pt·Au·U 등 실제 예외는 미적용.</text>')

# Panel B: layered stack
P.append('<text class="t" x="40" y="390">L1. 단면 적층 — 벡터가 지나는 층서 (위=관측자, 아래=지각)</text>')
layers = [
 ('L3 운반 동사', '수면 32 · 운반 32 · 처리 32 · 배출 16 · 암흑저장 16', '#f6ad55'),
 ('L2 캐리어 8채널', 'photon·w_boson·quark·tau·neutrino·higgs·gluon·muon (각 16행)', '#7aa2f7'),
 ('L2 저장/막 단백질', 'L2 분자 128종 · L3 수용체 128종 (표 열)', '#9f7aea'),
 ('L1 물 개체', 'H₃O⁺(히드로늄) ⇄ H₂O ⇄ OH⁻ · D⁺ · ortho/para', '#4fd1c5'),
 ('L0 원소 기하', '118원소 · 블록 s14/p36/d40/f28 (Madelung: Lu·Lr=d) · 최외각 (n,l)', '#e8ecf1'),
 ('L4 토양/암석', '토양 128 · 암석 128 (g 위도밴드 8)', '#68d391'),
]
for i,(name, sub, col) in enumerate(layers):
    y = 410 + i*48
    P.append(f'<rect x="40" y="{y}" width="620" height="44" rx="6" fill="{col}" opacity="0.13" stroke="{col}" stroke-width="1.2"/>')
    P.append(f'<text class="l" x="54" y="{y+20}" fill="{col}">{name}</text>')
    P.append(f'<text class="s" x="54" y="{y+36}">{sub}</text>')
# 화살표 (위아래 왕복)
for i in range(len(layers)-1):
    y1 = 432 + i*48; y2 = y1 + 48
    P.append(f'<path d="M676 {y1} L676 {y2}" stroke="#e8ecf1" stroke-width="1.2" marker-end="url(#ar)"/>')
    P.append(f'<path d="M690 {y2} L690 {y1}" stroke="#f6ad55" stroke-width="1.2" marker-end="url(#ar2)"/>')
P.insert(1, '<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">'
            '<path d="M0,0 L6,3 L0,6 Z" fill="#e8ecf1"/></marker>'
            '<marker id="ar2" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">'
            '<path d="M0,0 L6,3 L0,6 Z" fill="#f6ad55"/></marker></defs>')

# Panel C: Grotthuss chain
P.append('<text class="t" x="790" y="390">L1-detail. Grotthuss 사슬 — 양성자 호핑과 반대격</text>')
chain = [('H₃O⁺','히드로늄/옥소늄\n양전하 운반', 880), ('H₂O','중간 완충\n사슬 매질', 1060), ('OH⁻','수산화기\n전자 환원측', 1240)]
for name, sub, cx in chain:
    P.append(f'<circle cx="{cx}" cy="470" r="42" fill="none" stroke="#4fd1c5" stroke-width="1.6"/>')
    P.append(f'<text class="l" x="{cx}" y="466" text-anchor="middle" style="font-size:16px">{name}</text>')
    for j,line in enumerate(sub.split('\n')):
        P.append(f'<text class="s" x="{cx}" y="{528+j*16}" text-anchor="middle">{line}</text>')
for x1,x2 in [(922,1018),(1102,1198)]:
    P.append(f'<path d="M{x1} 462 L{x2} 462" stroke="#4fd1c5" stroke-width="1.4" marker-end="url(#ar)"/>')
    P.append(f'<path d="M{x2} 486 L{x1} 486" stroke="#f6ad55" stroke-width="1.4" marker-end="url(#ar2)"/>')
P.append('<text class="s" x="790" y="574">정방향 = Grotthuss 호핑(전하가 사슬 타고 분산) · 역방향 = 수소 환원(양성자가 원자리로 복귀)</text>')
P.append('<text class="s" x="790" y="594">동위원소 치환: D⁺ / OD⁻ (중수소) — 같은 사슬, 스핀 질량만 2배</text>')
P.append('<text class="s" x="790" y="614">수증기(H₂O 기상)도 같은 사슬의 끝 상태다. 단 "수증기 반대격" 개체는 원문·표에 정의가 없다(임의로 만들지 않음)</text>')
P.append('<text class="s" x="790" y="634">ortho-H₂O = 두 양성자 스핀 평행(트리플렛, 기억 보존) · para-H₂O = 반평행(싱글렛, 스핀 0 = 기록 소거)</text>')

# Panel D: carrier ring
P.append('<text class="t" x="40" y="700">L2. 캐리어 8채널 링 — b5-b7 (3비트, 8/8 포화)</text>')
cars = [('AB여','gluon','h'),('AB남','muon','g'),('A여','photon','gamma'),('A남','w_boson','nu'),
        ('O여','quark','s'),('O남','tau','d'),('B여','neutrino','r'),('B남','higgs','p')]
cx0, cy0, R0 = 300, 850, 100
for i,(bl,pt,dim) in enumerate(cars):
    a = -math.pi/2 + i*math.pi/4
    x, y = cx0 + R0*math.cos(a), cy0 + R0*math.sin(a)
    P.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="34" fill="#7aa2f7" opacity="0.12" stroke="#7aa2f7"/>')
    P.append(f'<text class="l" x="{x:.0f}" y="{y-4:.0f}" text-anchor="middle">{bl}</text>')
    P.append(f'<text class="s" x="{x:.0f}" y="{y+14:.0f}" text-anchor="middle">{pt}/{dim}</text>')
P.append(f'<circle cx="{cx0}" cy="{cy0}" r="46" fill="none" stroke="#4fd1c5" stroke-dasharray="4 4"/>')
P.append(f'<text class="s" x="{cx0}" y="{cy0-2}" text-anchor="middle">K22</text>')
P.append(f'<text class="s" x="{cx0}" y="{cy0+16}" text-anchor="middle">주소 22비트</text>')

# Panel E: verbs
P.append('<text class="t" x="600" y="700">L3. 벡터가 공간에서 하는 일 — 폐기역할 5값 실측</text>')
verbs = [('채운다 / 쌓는다','수면','32','물질을 정지상에 눌러 앉힌다(침전·저장)'),
         ('옮긴다 / 교환한다','운반','32','층 사이를 통과시킨다(운반체)'),
         ('부순다 / 바꾼다','처리','32','국소 변환·소거(처리)'),
         ('내보낸다','배출','16','경계 밖으로 방출(배출)'),
         ('숨긴다','암흑 저장','16','관측자 프레임 밖 축적(암흑)')]
for i,(verb, role, n, desc) in enumerate(verbs):
    y = 740 + i*48
    P.append(f'<rect x="600" y="{y-18}" width="860" height="40" rx="5" fill="#f6ad55" opacity="0.10"/>')
    P.append(f'<text class="l" x="612" y="{y+2}">{verb}</text>')
    P.append(f'<text class="s" x="800" y="{y+2}">폐기역할 = {role} · {n}행</text>')
    P.append(f'<text class="s" x="1010" y="{y+2}">{desc}</text>')
P.append('<text class="s" x="600" y="1000">5값 합 = 128행. 이 5값이 벡터의 운동 동사 집합이고, 캐리어 8채널 × 원소 118 × 물 개체가 각 행에서 만난다.</text>')
P.append('<text class="s" x="600" y="1022">주의: 색-파장 밴드 열은 표에 없다(노트에 16색 논의만 존재). 이 단면은 원소·물·캐리어·동사 4층까지만 표 근거다.</text>')

# Panel F: 색-파장-원소 전이 층
P.append('<text class="t" x="40" y="1078">L0-색. 색 → 관측 실측 → 파장 → 원소 전이 (색은 원소 전이에서 나온다)</text>')
colors = [
 ('검정', 'π⁰→γγ 감마선(광자 부재에 가까움)', 'E→∞ (전 대역 흡수)', '전이 없음 = 들뜸 상태 소거'),
 ('dark red', 'JWST 마그네타 IR', '2-5 µm (중적외선)', '전자 재결합·자기 싸이클로트론'),
 ('밤색', '브라운카본(갠지스 분지)', '300-500 nm 흡수 꼬리', 'C(sp²) π→π* 전이'),
 ('노랑', 'Cl₂ 기체 연황록색', '330-450 nm 흡수 → 잔색 황록', 'Cl 3p→σ* 전이'),
 ('주황', '전하교환·오로라 방출', '589 nm (Na D) / 630 nm (O)', 'Na 3s→3p · O ¹D→³P'),
 ('초록', '오로라 산소선', '557.7 nm', 'O ¹S→¹D 금지 전이(준안정)'),
 ('파랑', '레일리 산란', '~450 nm, I∝λ⁻⁴', 'N₂·O₂ 가상 들뜸(전이 아님)'),
 ('X선', '퀘이사 X선(HLGQ)', '0.1-10 nm', '내각(K껍질) 전이·제동복사'),
]
for i,(c,obs,wl,tr) in enumerate(colors):
    y = 1104 + i*28
    P.append(f'<rect x="40" y="{y-18}" width="1420" height="26" rx="4" fill="#4fd1c5" opacity="0.07"/>')
    P.append(f'<text class="l" x="52" y="{y}">{c}</text>')
    P.append(f'<text class="s" x="170" y="{y}">{obs}</text>')
    P.append(f'<text class="s" x="640" y="{y}">{wl}</text>')
    P.append(f'<text class="s" x="900" y="{y}">{tr}</text>')
P.append('<text class="s" x="40" y="1330">출처: 55.txt L319-340(8색 표) · note4 L736·L892(16색 16/16 주장). 8색 ↔ 16색 개수 불일치 미해결(§26). 파장·전이는 물리 상수값이며 표 열이 아니다.</text>')

P.append('</svg>')
open('K22_CROSSSECTION.svg','w',encoding='utf-8').write('\n'.join(P))
print('elements', len(els), 'svg bytes', len('\n'.join(P).encode()))
for z in (1,26,92,110):
    e = els[z-1]; print(e['sym'], e['block'], e['period'], 'group', e['group'], e['config'])
