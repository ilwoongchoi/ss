# -*- coding: utf-8 -*-
"""K22 개체 벡터 글리프: 19 독립축 방사형 + 게이트 3개 외곽 눈금.
축 = b1..b7(K10), b8..b10(g), b14..b18(h), b19..b21(m), b22(c)
게이트 b11(g>=4) b12(g>=3) b13(g>=7) 는 파생값이라 축이 아니라 외곽 눈금으로만 표시."""
import csv, math

FIELDS = [('K10',7,'#2f6fed'),('g',3,'#1a9e5f'),('h',5,'#8b5cf6'),('m',3,'#e5811f'),('c',1,'#d63b3b')]
AXES=[]
for name,n,col in FIELDS:
    for i in range(n): AXES.append((f'{name}{i+1}',col))
N=len(AXES)  # 19

def bits(r):
    k10=int(r['K10']); g=int(r['g(위도밴드)']); h=int(r['h']); m=int(r['m']); c=int(r['c'])
    out=[]
    for i in range(7): out.append((k10>>(6-i))&1)
    for i in range(3): out.append((g>>(2-i))&1)
    for i in range(5): out.append((h>>(4-i))&1)
    for i in range(3): out.append((m>>(2-i))&1)
    out.append(c)
    return out,g

def glyph(cx,cy,R,bs,gates,label=None,sub=None):
    s=[]
    ang=lambda i: -math.pi/2 + 2*math.pi*i/N
    # spokes + polygon
    pts=[]
    for i,(nm,col) in enumerate(AXES):
        a=ang(i); L=R if bs[i] else R*0.14
        x=cx+L*math.cos(a); y=cy+L*math.sin(a)
        w=2.2 if bs[i] else 0.7
        s.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="{w}" opacity="{0.95 if bs[i] else 0.30}"/>')
        if bs[i]: pts.append(f'{x:.1f},{y:.1f}')
    if len(pts)>=3:
        s.append(f'<polygon points="{" ".join(pts)}" fill="none" stroke="#111" stroke-width="0.6" opacity="0.35"/>')
    # gate ticks (outer dashed)
    for j,on in enumerate(gates):
        a=ang(0)+2*math.pi*(j+1)/3  # rough placement outside
        x1=cx+(R+6)*math.cos(a); y1=cy+(R+6)*math.sin(a)
        x2=cx+(R+12)*math.cos(a); y2=cy+(R+12)*math.sin(a)
        s.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#555" stroke-width="{2.4 if on else 0.8}" opacity="{0.9 if on else 0.25}"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{R*0.07:.1f}" fill="#111"/>')
    if label: s.append(f'<text x="{cx}" y="{cy+R+26}" font-size="11" text-anchor="middle" fill="#111">{label}</text>')
    if sub:   s.append(f'<text x="{cx}" y="{cy+R+39}" font-size="9" text-anchor="middle" fill="#666">{sub}</text>')
    return s

def gate_bits(g): return [g>=4, g>=3, g>=7]

rows=list(csv.DictReader(open('K22_MASTER_FULL_128.csv',encoding='utf-8')))

# 1) 전체 128 그리드
COLS,RW=16,8; CW,CH=126,132; R=46
W,H=COLS*CW, RW*CH+40
p=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/>']
p.append(f'<text x="12" y="20" font-size="13" font-family="sans-serif">K22 128개체 19축 글리프 — 파랑 b1-7 K10 / 초록 b8-10 g / 보라 b14-18 h / 주황 b19-21 m / 빨강 b22 c · 외곽 3눈금 = 게이트 b11,b12,b13</text>')
for i,r in enumerate(rows):
    bs,g=bits(r); cx=(i%COLS)*CW+CW/2; cy=(i//COLS)*CH+CH/2+30
    p+=glyph(cx,cy,R,bs,gate_bits(g),f"{r['슬롯']} {r['나라'][:9]}",f"{r['벡터그룹']}")
p.append('</svg>')
open('K22_VEC22_GLYPHS.svg','w',encoding='utf-8').write('\n'.join(p))
print('그리드 저장', len('\n'.join(p)),'바이트')

# 2) 낙하선 6행 확대
sel=['113','4','126','28','29','43','49']
by={r['슬롯']:r for r in rows}
K=[by[s] for s in sel]
CW2,CH2=200,215; R2=74
W2=len(K)*CW2; H2=CH2+30
q=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W2}" height="{H2}" viewBox="0 0 {W2} {H2}"><rect width="{W2}" height="{H2}" fill="#fff"/>']
q.append(f'<text x="12" y="18" font-size="12" font-family="sans-serif">낙하선 + 엔진 7행 — 같은 축 배치, 점등 위치가 다르면 다른 개체</text>')
for i,r in enumerate(K):
    bs,g=bits(r); cx=i*CW2+CW2/2; cy=CH2/2+14
    q+=glyph(cx,cy,R2,bs,gate_bits(g),f"{r['슬롯']} {r['나라']} {r['시간']}",f"벡터 {r['벡터그룹']} · K22 {r['K22']}")
q.append('</svg>')
open('K22_VEC22_DROPLINE.svg','w',encoding='utf-8').write('\n'.join(q))
print('낙하선 저장', len('\n'.join(q)),'바이트')
