# -*- coding: utf-8 -*-
"""K22 지각 채널 배정 — notes3 3624-3641 블록을 수치로 닫는다.
각 개체 = 하나의 지각 좌표(채널)를 소유한다: 휘도/명도/암도/검정도/whiteness/그레이스케일/
크로마/채도/색감/색차/색상/빨간도/연보라도/투명/탁도/선명함/두께/광량/광도/그레이디언트
산출: K22_APPEARANCE_CHANNELS.csv, K22_APPEARANCE.svg
"""
import csv, math

def lin(c): return c/12.92 if c <= 0.04045 else ((c+0.055)/1.055)**2.4
def delin(c): return 12.92*c if c <= 0.0031308 else 1.055*c**(1/2.4)-0.055
def rgb2oklab(rgb):
    r,g,b=(lin(c) for c in rgb)
    l=0.4122214708*r+0.5363325363*g+0.0514459929*b
    m=0.2119034982*r+0.6806995451*g+0.1073969566*b
    s=0.0883024619*r+0.2817188376*g+0.6299787005*b
    l,m,s=(x**(1/3) if x>=0 else -((-x)**(1/3)) for x in (l,m,s))
    return (0.2104542553*l+0.7936177850*m-0.0040720468*s,
            1.9779984951*l-2.4285922050*m+0.4505937099*s,
            0.0259040371*l+0.7827717662*m-0.8086757660*s)
def oklab2rgb(L,a,b):
    l=(L+0.3963377774*a+0.2158037573*b)**3
    m=(L-0.1055613458*a-0.0638541728*b)**3
    s=(L-0.0894841775*a-1.2914855480*b)**3
    return tuple(max(0.0,min(1.0,delin(max(0.0,c)))) for c in
        (4.0767416621*l-3.3077115913*m+0.2309699292*s,
        -1.2684380046*l+2.6097574011*m-0.3413193965*s,
        -0.0041960863*l-0.7034186147*m+1.7076147010*s))
def lch(L,C,H):
    h=math.radians(H); return (L,C*math.cos(h),C*math.sin(h))
def hexs(rgb): return '#%02x%02x%02x'%tuple(int(round(c*255)) for c in rgb)

def metrics(L,C,H):
    """채널 값을 전부 재는 함수. 색은 OKLCH에서 만들고, 지각 좌표는 CIELAB/NCS/HSV로 환산."""
    rgb=oklab2rgb(*lch(L,C,H))
    X=rgb2oklab(rgb); Cst=math.hypot(X[1],X[2]); h=math.degrees(math.atan2(X[2],X[1]))%360
    mx,mn=max(rgb),min(rgb)
    # CIELAB (OKLab -> Lab 근사: L*=100L, a*=125a, b*=125b 스케일)
    ast,bst=X[1]*125, X[2]*125
    Y=0.2126*lin(rgb[0])+0.7152*lin(rgb[1])+0.0722*lin(rgb[2])   # 상대휘도
    return dict(rgb=rgb, hex=hexs(rgb), Cst=Cst, hue=h, ast=ast, Lst=X[0]*100,
                Y=Y, V=mx, K=1-mx, W=mn, sat=(Cst/X[0] if X[0] else 0),
                dE=100*math.sqrt(X[0]**2+X[1]**2+X[2]**2))

# 개체 = (이름, 소유 채널, 근거행, L, C, H, alpha, 두께px, blur)
ENT=[
 ('양성자','탁도 haze',3626,0.62,0.020,250,0.72,2,3.0),
 ('protium','투명→암도',3627,0.25,0.010,160,0.28,1,1.5),
 ('음성 파이온','brightness',3629,0.90,0.030,240,1.00,2,0.5),
 ('타우','크로마',3630,0.60,0.280,330,1.00,3,0.0),
 ('뮤온','색감 tone',3631,0.55,0.140,15,1.00,3,0.0),
 ('뮤온 뉴트리노','검정도',3631,0.12,0.000,0,1.00,2,0.0),
 ('전자','그레이스케일',3632,0.50,0.000,0,1.00,1,0.0),
 ('광자','크로마(고)',3633,0.88,0.300,90,1.00,1,0.0),
 ('수산화기','빨간도',3633,0.55,0.200,30,1.00,2,0.0),
 ('sodium diphosphate','선명함+레몬노랑',3635,0.90,0.240,60,1.00,4,0.0),
 ('lghq','광량',3636,0.95,0.020,80,1.00,2,0.0),
 ('수증기 polariton','크로마(저)',3637,0.75,0.220,200,0.85,2,1.0),
 ('포논','채도+연보라도',3639,0.85,0.160,295,1.00,2,0.0),
 ('양성 파이온','색차 ΔE',3640,0.70,0.060,45,1.00,2,1.0),
 ('오메가바리온','색상+휘도+whiteness',3641,0.97,0.010,100,1.00,5,0.0),
]
rows=[]
for nm,ch,ln,L,C,H,al,wd,bl in ENT:
    m=metrics(L,C,H)
    rows.append(dict(이름=nm,소유채널=ch,근거행=ln,L=L,C=C,H=H,alpha=al,두께=wd,blur=bl,
                     hex=m['hex'],휘도Y=round(m['Y'],4),명도V=round(m['V'],3),암도K=round(m['K'],3),
                     whitenessW=round(m['W'],3),그레이스케일=('예' if m['Cst']<0.005 else '아니오'),
                     크로마C=round(m['Cst'],3),채도s=round(m['sat'],3),색상h=round(m['hue'],1),
                     빨간도a=round(m['ast'],1),ΔE중성=round(m['dE'],1)))
with open('K22_APPEARANCE_CHANNELS.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

# --- 채널 충돌 검사 ---
from collections import Counter
own=Counter(r['소유채널'] for r in rows)
dup={k:v for k,v in own.items() if v>1}
print('개체',len(rows),'고유 소유채널',len(own),'중복',dup)

# --- 최소 지각 거리: 채널 배정 vs 색상만 15분할 ---
def dist(a,b):
    A=rgb2oklab(oklab2rgb(*lch(a['L'],a['C'],a['H']))); B=rgb2oklab(oklab2rgb(*lch(b['L'],b['C'],b['H'])))
    de=100*math.sqrt(sum((x-y)**2 for x,y in zip(A,B)))
    return de, de+30*abs(a['alpha']-b['alpha'])+8*abs(a['두께']-b['두께'])/4+6*abs(a['blur']-b['blur'])/3
def minpair(es):
    best=(1e9,None); bestC=(1e9,None)
    for i in range(len(es)):
        for j in range(i+1,len(es)):
            de,dc=dist(es[i],es[j])
            if de<best[0]: best=(de,(es[i]['이름'],es[j]['이름']))
            if dc<bestC[0]: bestC=(dc,(es[i]['이름'],es[j]['이름']))
    return best,bestC
es=[dict(L=r['L'],C=r['C'],H=r['H'],alpha=r['alpha'],두께=r['두께'],blur=r['blur'],이름=r['이름']) for r in rows]
mine,minc=minpair(es)
hue_only=[dict(L=0.65,C=0.15,H=i*24,alpha=1.0,두께=2,blur=0,이름='slot%d'%i) for i in range(15)]
h,b=minpair(hue_only)
print('채널배정 최소색차 %.1f (%s)'%(mine[0],mine[1]),'최소종합거리 %.1f (%s)'%(minc[0],minc[1]))
print('색상만15분할 최소색차 %.1f (%s)'%(h[0],h[1]),'최소종합거리 %.1f (%s)'%(b[0],b[1]))


# ---------- 채널 접기: 20개 이름 -> 6개 독립축 ----------
import statistics as st
def corr(a,b):
    ma,mb=st.mean(a),st.mean(b)
    num=sum((x-ma)*(y-mb) for x,y in zip(a,b))
    den=math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
    return round(num/den,3) if den else 0
_Y=[r['휘도Y'] for r in rows]; _V=[r['명도V'] for r in rows]; _K=[r['암도K'] for r in rows]
_W=[r['whitenessW'] for r in rows]; _C=[r['크로마C'] for r in rows]; _S=[r['채도s'] for r in rows]
RC=dict(r_YV=corr(_Y,_V), r_VK=corr(_V,_K), r_YW=corr(_Y,_W), r_Cs=corr(_C,_S))
AXES=[('Y 휘도축','휘도·광도·광량·명도·brightness·whiteness·검정도·암도·그레이스케일',9,'Y(luminance) 하나. V=1-K 정의상 같은 축'),
      ('C 크로마축','크로마·채도·색감·색조·색도',5,'CIELAB C*. s=C/L이라 r=%.3f'%RC['r_Cs']),
      ('h 색상축','색상',1,'hue angle. C*와 직교'),
      ('α 투명축','투명·탁도',2,'알파. 색 아님'),
      ('w 두께축','두께·thickness',1,'stroke width'),
      ('blur 선명축','선명함',1,'edge blur')]
with open('K22_APPEARANCE_FOLD.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['독립축','묶이는 이름 수','묶이는 이름','근거'])
    for a in AXES: w.writerow([a[0],a[2],a[1],a[3]])
print('축',len(AXES),'이름 총',sum(a[2] for a in AXES))
print(RC)
# ---------- 제안 배정: Y계열 L 계단 + 같은 축 쌍은 비색으로 분리 ----------
LADDER={'lghq':0.98,'오메가바리온':0.90,'음성 파이온':0.80,'양성자':0.66,'뮤온':0.52,
        '전자':0.40,'protium':0.22,'뮤온 뉴트리노':0.10,'양성 파이온':0.72}
EXTRA={('음성 파이온'):dict(alpha=1.0,두께=1,blur=0.0),('lghq'):dict(alpha=1.0,두께=6,blur=0.0)}
prop=[]
for r in rows:
    nm=r['이름']; L=LADDER.get(nm, r['L']); ex=EXTRA.get(nm,{})
    al=ex.get('alpha',r['alpha']); wd=ex.get('두께',r['두께']); bl=ex.get('blur',r['blur'])
    m=metrics(L,float(r['C']),float(r['H']))
    prop.append(dict(원본=r['이름'],소유채널=r['소유채널'],축=(r['소유채널'].split()[0]),L제안=L,
                     alpha제안=al,두께제안=wd,hex제안=m['hex'],Y제안=round(m['Y'],4),ΔE제안중성=round(m['dE'],1)))
with open('K22_APPEARANCE_PROPOSAL.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(prop[0].keys())); w.writeheader(); w.writerows(prop)
def _lab(r,L=None):
    L2=r.get('_L', r['L']) if L is None else L
    return rgb2oklab(oklab2rgb(*lch(L2,float(r['C']),float(r['H']))))
def _cmp(e1,e2):
    A,B=_lab(e1), _lab(e2)
    de=100*math.sqrt(sum((x-y)**2 for x,y in zip(A,B)))
    return de, de+30*abs(e1['alpha']-e2['alpha'])+2*abs(e1['두께']-e2['두께'])+2*abs(e1['blur']-e2['blur'])
P=[dict(r, _L=LADDER.get(r['이름'],r['L']), alpha=EXTRA.get(r['이름'],{}).get('alpha',r['alpha']),
        두께=EXTRA.get(r['이름'],{}).get('두께',r['두께']), blur=EXTRA.get(r['이름'],{}).get('blur',r['blur'])) for r in rows]
def _score(E, mode):
    m=1e9; pr=None
    for i in range(len(E)):
        for j in range(i+1,len(E)):
            de,c=_cmp(dict(E[i]),dict(E[j])); v=de if mode=='color' else c
            if v<m: m,pr=v,(E[i]['이름'],E[j]['이름'])
    return round(m,2),pr
print('제안 배정 color',_score(P,'color'),'comp',_score(P,'comp'))

# --- SVG ---
S=['<svg xmlns="http://www.w3.org/2000/svg" width="1500" height="1620" viewBox="0 0 1500 1620">',
   '<rect width="1500" height="1620" fill="#0d1117"/>',
   """<style>text{font-family:'Noto Sans KR','DejaVu Sans',sans-serif}
.t{font-size:22px;font-weight:700;fill:#e8ecf1}.s{font-size:11px;fill:#9aa7b8}
.l{font-size:13px;font-weight:600;fill:#e8ecf1}.n{font-size:11px;fill:#c9d3e0}.h{font-size:10px;fill:#7d8b9c}</style>"""]
S.append('<text class="t" x="40" y="44">K22 지각 채널 배정 — notes3 3624-3641 원문 그대로</text>')
S.append('<text class="s" x="40" y="66">개체마다 다른 좌표 하나를 준다: 휘도·명도·암도·검정도·whiteness·그레이스케일·크로마·채도·색감·색차·색상·빨간도·연보라도·투명·탁도·선명함·두께·광량</text>')
S.append('<text class="t" x="40" y="112">A. 15개체 스와치 — 채움=색, 테두리 두께=thickness, 알파=투명, blur=탁도</text>')
x0,y0=40,130
for i,r in enumerate(rows):
    cx=x0+(i%5)*290; cy=y0+(i//5)*118
    S.append(f'<rect x="{cx}" y="{cy}" width="270" height="100" rx="6" fill="#161b22" stroke="#2d3748"/>')
    S.append(f'<rect x="{cx+10}" y="{cy+10}" width="80" height="80" rx="4" fill="{r["hex"]}" fill-opacity="{r["alpha"]}" stroke="#000" stroke-width="{r["두께"]}"/>')
    S.append(f'<text class="l" x="{cx+100}" y="{cy+28}">{r["이름"][:18]}</text>')
    S.append(f'<text class="n" x="{cx+100}" y="{cy+46}">{r["소유채널"]}</text>')
    S.append(f'<text class="h" x="{cx+100}" y="{cy+62}">Y{r["휘도Y"]} V{r["명도V"]} K{r["암도K"]} W{r["whitenessW"]}</text>')
    S.append(f'<text class="h" x="{cx+100}" y="{cy+76}">C{r["크로마C"]} s{r["채도s"]} h{r["색상h"]} a{r["빨간도a"]}</text>')
    S.append(f'<text class="h" x="{cx+100}" y="{cy+90}">{r["근거행"]}행</text>')
# 채널 소유권 격자
CH=['휘도Y','명도V','암도K','whitenessW','그레이스케일','크로마C','채도s','색상h','빨간도a','투명α','두께w']
S.append('<text class="t" x="40" y="530">B. 채널 소유권 — 한 개체가 한 열을 점유한다 (충돌 2건: 크로마 3중, 색감 2중)</text>')
S.append('<text class="h" x="290" y="556">'+'</text><text class="h" x="290" y="556">'.join([])+'</text>')
for j,c in enumerate(CH):
    S.append(f'<text class="h" x="{300+j*72}" y="556" text-anchor="middle">{c}</text>')
CHMAP={'휘도Y':['오메가바리온'],'명도V':['lghq'],'암도K':['protium'],'whitenessW':['오메가바리온'],
       '그레이스케일':['전자','뮤온 뉴트리노'],'크로마C':['타우','광자','수증기 polariton'],'채도s':['포논'],
       '색상h':['오메가바리온'],'빨간도a':['수산화기'],'투명α':['양성자','protium'],'두께w':['sodium diphosphate']}
for i,r in enumerate(rows):
    yy=572+i*44
    S.append(f'<text class="n" x="44" y="{yy+18}">{i+1}. {r["이름"][:16]}</text>')
    for j,c in enumerate(CH):
        on = r['이름'] in CHMAP.get(c,[])
        S.append(f'<rect x="{272+j*72}" y="{yy}" width="66" height="36" rx="3" fill="{"#4fd1c5" if on else "#161b22"}" stroke="#2d3748"/>')
        if on:
            S.append(f'<text class="h" x="{272+j*72+33}" y="{yy+23}" text-anchor="middle" style="fill:#000">●</text>')
S.append('<text class="s" x="40" y="1250">검산(원문 배정 그대로): 채널배정 최소색차 %.1f (%s) / 종합거리 %.1f (%s) · 색상만15분할 최소색차 %.1f (%s) / 종합거리 %.1f (%s)</text>'
         %(mine[0],'·'.join(mine[1]),minc[0],'·'.join(minc[1]),h[0],'·'.join(h[1]),b[0],'·'.join(b[1])))
S.append('<text class="s" x="40" y="1272">색감(타우·뮤온)·크로마(타우·광자·polariton)는 이 블록에서 중복 배정이다. 나머지 11채널은 1개체=1채널.</text>')
S.append('<text class="s" x="40" y="1292">제안 배정(Y계열 L 사다리 + 비색 분리): 최소색차 %.1f (%s) · 최소종합거리 %.1f (%s) → 원문 배정보다 색 %.1f점, 종합 %.1f점 벌어진다</text>'
         %(_score(P,'color')[0],'·'.join(_score(P,'color')[1]),_score(P,'comp')[0],'·'.join(_score(P,'comp')[1]),
           _score(P,'color')[0]-mine[0],_score(P,'comp')[0]-minc[0]))

S.append('<text class="t" x="40" y="1320">C. 채널 접기 — 이름 20개는 독립축 6개다</text>')
for i,a in enumerate(AXES):
    yy=1344+i*42
    S.append(f'<rect x="40" y="{yy-20}" width="1420" height="34" rx="4" fill="#161b22" stroke="#2d3748"/>')
    S.append(f'<text class="l" x="54" y="{yy}">{a[0]}</text>')
    S.append(f'<text class="n" x="200" y="{yy}">{a[2]}개: {a[1]}</text>')
    S.append(f'<text class="h" x="1000" y="{yy}">{a[3]}</text>')
S.append('<text class="s" x="40" y="1600">상관 실측 r(명도,암도)=%.3f (정의상 −1) · r(크로마,채도)=%.3f · r(휘도,명도)=%.3f · r(휘도,whiteness)=%.3f</text>'%(RC['r_VK'],RC['r_Cs'],RC['r_YV'],RC['r_YW']))
S.append('</svg>')
open('K22_APPEARANCE.svg','w',encoding='utf-8').write('\n'.join(S))
print('svg bytes',len('\n'.join(S).encode()))
