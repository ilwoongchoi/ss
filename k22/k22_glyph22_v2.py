# -*- coding: utf-8 -*-
"""22비트 물리 글리프 — UNIVERSE_22BIT_STRUCTURE_FINAL.md §2-§9 규칙 그대로.
b1-b4 = 양자수(n,l,m,s) → 오비탈 실루엣 | b5-b7 = 캐리어 입자(색) | b8 = w성별(W±/Z0)
b9 = 수크로스 게이트 | b10 = 과거/현재(실선=광자, 점선=중성미자)
b11-b13 = 지질 게이트 3호 | b14-b18 = 부계 하플로 32틱 | b19-b21 = 모계 8분절 | b22 = 지각(실선=대륙, 점선=해양)"""
import csv, math

PCOL={'gluon':'#8b5cf6','muon':'#7c3aed','photon':'#f59e0b','w_boson':'#ec4899',
      'quark':'#3b82f6','tau':'#06b6d4','neutrino':'#10b981','higgs':'#ef4444'}
rows=list(csv.DictReader(open('K22_MASTER_FULL_128.csv',encoding='utf-8')))

def decode(r):
    mb=r['MBTI×혈액형×성별']            # e.g. ENTP×AB×M
    letters=mb.split('×')[0]
    # §2: 비트=1 if E,S,T,J else 0 — 자리별 명시 매핑(문자 포함검사 금지: 'N'이 'ENTJ'에 들어있어 반전됨)
    b1,b2,b3,b4=(1 if letters[0]=='E' else 0, 1 if letters[1]=='S' else 0,
                 1 if letters[2]=='T' else 0, 1 if letters[3]=='J' else 0)
    blood,sex=mb.split('×')[1],mb.split('×')[2]
    b5b7=(blood,sex)
    carrier=r['캐리어(b5-b7)'].strip()
    pname=carrier.split('→')[-1].strip().lower()
    col=PCOL[pname]  # 8종 전부 정의됨, 미정의면 KeyError로 즉시 실패
    g=int(r['g(위도밴드)']); h=int(r['h']); m=int(r['m']); c=int(r['c'])
    gates=[int(r['b11빙상']),int(r['b12밤캐리어']),int(r['b13오로라'])]
    deceit=1 if r['self-deceit'].strip().lower() in ('yes','y','1') else 0
    past=1 if '과거' in r['과거/현재'] else 0
    w=r['w성별'].strip()
    return dict(mb=letters,blood=blood,sex=sex,b1=b1,b2=b2,b3=b3,b4=b4,col=col,carrier=carrier,
                g=g,h=h,m=m,c=c,gates=gates,deceit=deceit,past=past,w=w)

def orbit_path(cx,cy,R,d):
    """b1=n(크기), b2=l(0=구, 1=중오비탈), b3=m_l(방향), b10(실선/점선)"""
    size=R*(0.72 if d['b1']==0 else 1.0)
    dash=' stroke-dasharray="5,4"' if d['past']==1 else ''
    p=[]
    if d['b2']==0:  # s: 구
        p.append(f'<circle cx="{cx}" cy="{cy}" r="{size:.1f}" fill="{d["col"]}" fill-opacity="0.16" stroke="{d["col"]}" stroke-width="2"{dash}/>')
    else:           # p: 중오비탈, b3로 방향
        orient=0 if d['b3']==0 else math.pi/2
        pts=[]
        for i in range(181):
            th=2*math.pi*i/180
            rr=size*abs(math.cos(th-orient))
            pts.append(f'{cx+rr*math.cos(th):.1f},{cy+rr*math.sin(th):.1f}')
        p.append(f'<polygon points="{" ".join(pts)}" fill="{d["col"]}" fill-opacity="0.16" stroke="{d["col"]}" stroke-width="2"{dash}/>')
    # b4 스핀 화살
    ax,ay=cx-size*0.62,cy-size*0.62
    dirn=-1 if d['b4']==0 else 1
    p.append(f'<path d="M {ax} {ay+8*dirn} L {ax} {ay-8*dirn} M {ax-4} {ay-3*dirn} L {ax} {ay-8*dirn} L {ax+4} {ay-3*dirn}" stroke="#111" stroke-width="1.6" fill="none"/>')
    return p

def glyph(cx,cy,R,r):
    d=decode(r); s=[]
    # b22 지각 고리
    dash=' stroke-dasharray="4,5"' if d['c']==1 else ''
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{R+10:.0f}" fill="none" stroke="#334" stroke-width="1.2" opacity="0.6"{dash}/>')
    # b14-18 h 32틱
    for i in range(32):
        a=-math.pi/2+2*math.pi*i/32; on=(i==d['h'])
        r1,r2=(R+14,R+22) if on else (R+14,R+17)
        s.append(f'<line x1="{cx+r1*math.cos(a):.1f}" y1="{cy+r1*math.sin(a):.1f}" x2="{cx+r2*math.cos(a):.1f}" y2="{cy+r2*math.sin(a):.1f}" stroke="#7c3aed" stroke-width="{2.2 if on else 0.6}" opacity="{0.95 if on else 0.3}"/>')
    # b19-21 m 8분절
    for i in range(8):
        a0=-math.pi/2+2*math.pi*i/8; on=(i==d['m'])
        a1=a0+2*math.pi/8*(0.75 if on else 0.55)
        s.append(f'<path d="M {cx+(R+27)*math.cos(a0):.1f} {cy+(R+27)*math.sin(a0):.1f} A {R+27} {R+27} 0 0 1 {cx+(R+27)*math.cos(a1):.1f} {cy+(R+27)*math.sin(a1):.1f}" stroke="#e5811f" stroke-width="{3 if on else 1}" fill="none" opacity="{0.95 if on else 0.3}"/>')
    # b11-13 지질 게이트 3호
    for i,on in enumerate(d['gates']):
        a=-math.pi/2+2*math.pi*(i+1)/3
        s.append(f'<line x1="{cx+(R+33)*math.cos(a):.1f}" y1="{cy+(R+33)*math.sin(a):.1f}" x2="{cx+(R+41)*math.cos(a):.1f}" y2="{cy+(R+41)*math.sin(a):.1f}" stroke="#1a9e5f" stroke-width="{3 if on else 1}" opacity="{0.95 if on else 0.3}"/>')
    # b8 w성별
    wt={'W+':'W+','W-':'W-','Z0':'Z0'}.get(d['w'],d['w'][:2])
    s.append(f'<text x="{cx}" y="{cy-R-16:.0f}" font-size="10" text-anchor="middle" font-family="sans-serif" fill="#555">{wt}</text>')
    # b9 수크로스 게이트
    s.append(f'<circle cx="{cx+R*0.7:.1f}" cy="{cy-R*0.7:.1f}" r="4.5" fill="{"#111" if d["deceit"] else "none"}" stroke="#111" stroke-width="1.4"/>')
    # 오비탈
    s+=orbit_path(cx,cy,R,d)
    s.append(f'<text x="{cx}" y="{cy+R+56}" font-size="11" text-anchor="middle" font-family="sans-serif">{r["시간"]} {r["나라"]}</text>')
    s.append(f'<text x="{cx}" y="{cy+R+68}" font-size="9.5" text-anchor="middle" fill="#666" font-family="sans-serif">{d["mb"]}×{d["blood"]}×{d["sex"]} · {d["carrier"]} · 벡터 {r["벡터그룹"]}</text>')
    s.append(f'<text x="{cx}" y="{cy+R+78}" font-size="9.5" text-anchor="middle" fill="#999" font-family="sans-serif">g{d["g"]} h{d["h"]} m{d["m"]} c{d["c"]} · K22 {r["K22"]}</text>')
    return s

# 유일성 검증 (물리 22비트 전체)
pats=set()
for r in rows:
    d=decode(r)
    pats.add((d['b1'],d['b2'],d['b3'],d['b4'],d['blood'],d['sex'],d['w'],d['deceit'],d['past'],tuple(d['gates']),d['h'],d['m'],d['c']))
print('22비트 물리 패턴 고유:',len(pats),'/128')

COLS,RW=16,8; CW,CH=200,256; R=46
p=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{COLS*CW}" height="{RW*CH+46}" viewBox="0 0 {COLS*CW} {RW*CH+46}"><rect width="{COLS*CW}" height="{RW*CH+46}" fill="#fff"/>']
p.append('<text x="10" y="18" font-size="12.5" font-family="sans-serif">K22 128개체 22비트 물리 글리프: 중심=오비탈(b1 n크기·b2 l모양·b3 방향·b4 스핀, 색=b5-b7 캐리어) · 가는점선 실루엣=과거(중성미자) · 점선외곽고리=해양(b22) · 보라32틱=b14-18 · 주황8분절=b19-21 · 초록3호=b11-13 게이트 · W±/Z0=b8 · 검은점=b9 수크로스</text>')
for i,r in enumerate(rows):
    p+=glyph((i%COLS)*CW+CW/2,(i//COLS)*CH+CH/2,R,r)
p.append('</svg>')
open('K22_ORBITAL_GLYPHS.svg','w',encoding='utf-8').write('\n'.join(p)); print('128 그리드',len('\n'.join(p)))

sel=['113','4','126','28','29','43','49']; by={r['슬롯']:r for r in rows}
CW2,CH2=230,250; R2=64
q=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{len(sel)*CW2}" height="{CH2+30}" viewBox="0 0 {len(sel)*CW2} {CH2+30}"><rect width="{len(sel)*CW2}" height="{CH2+30}" fill="#fff"/>']
q.append('<text x="10" y="18" font-size="12" font-family="sans-serif">낙하선 5정류장 + 외핵대류 엔진 2행 — 같은 규칙</text>')
for i,sl in enumerate(sel):
    q+=glyph(i*CW2+CW2/2,CH2/2+10,R2,by[sl])
q.append('</svg>')
open('K22_ORBITAL_DROPLINE.svg','w',encoding='utf-8').write('\n'.join(q)); print('낙하선',len('\n'.join(q)))
