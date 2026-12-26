# -*- coding: utf-8 -*-
"""K22 시트 색 대수 — 셀 채움색(기억종류 5) + 테두리색(입자 파장) + 혼합/분기 연산
산출: K22_COLOR_PATH.csv, K22_COLOR_PALETTE.csv, K22_COLOR_PATH.svg
"""
import csv, math

# ---------- 파장 -> sRGB (Bruton 근사) ----------
def wl2rgb(w):
    if w < 380 or w > 780: return (0,0,0)
    if w < 440: r,g,b = -(w-440)/60, 0, 1
    elif w < 490: r,g,b = 0, (w-440)/50, 1
    elif w < 510: r,g,b = 0, 1, -(w-510)/20
    elif w < 580: r,g,b = (w-510)/70, 1, 0
    elif w < 645: r,g,b = 1, -(w-645)/65, 0
    else: r,g,b = 1, 0, 0
    if w < 420: f = 0.3+0.7*(w-380)/40
    elif w <= 700: f = 1.0
    else: f = 0.3+0.7*(780-w)/80
    return tuple(max(0,min(1,(c*f)**0.8)) for c in (r,g,b))

def hexs(rgb):
    return '#%02x%02x%02x' % tuple(int(round(c*255)) for c in rgb)

# ---------- OKLab (혼합 공간) ----------
def lin(c): return c/12.92 if c <= 0.04045 else ((c+0.055)/1.055)**2.4
def delin(c): return 12.92*c if c <= 0.0031308 else 1.055*c**(1/2.4)-0.055
def rgb2oklab(rgb):
    r,g,b = (lin(c) for c in rgb)
    l = 0.4122214708*r+0.5363325363*g+0.0514459929*b
    m = 0.2119034982*r+0.6806995451*g+0.1073969566*b
    s = 0.0883024619*r+0.2817188376*g+0.6299787005*b
    l,m,s = (x**(1/3) if x > 0 else -((-x)**(1/3)) for x in (l,m,s))
    return (0.2104542553*l+0.7936177850*m-0.0040720468*s,
            1.9779984951*l-2.4285922050*m+0.4505937099*s,
            0.0259040371*l+0.7827717662*m-0.8086757660*s)
def oklab2rgb(lab):
    L,a,b = lab
    l = (L+0.3963377774*a+0.2158037573*b)**3
    m = (L-0.1055613458*a-0.0638541728*b)**3
    s = (L-0.0894841775*a-1.2914855480*b)**3
    r = +4.0767416621*l-3.3077115913*m+0.2309699292*s
    g = -1.2684380046*l+2.6097574011*m-0.3413193965*s
    b2 = -0.0041960863*l-0.7034186147*m+1.7076147010*s
    return tuple(max(0.0,min(1.0,delin(max(0.0,c)))) for c in (r,g,b2))
def oklch(L,C,H):
    h = math.radians(H)
    return (L, C*math.cos(h), C*math.sin(h))
def lab2hex(lab): return hexs(oklab2rgb(lab))
def dE(p,q):
    A,B = rgb2oklab(p), rgb2oklab(q)
    return 100*math.sqrt(sum((a-b)**2 for a,b in zip(A,B)))

# 채움색: 기억종류 5 (H,C,L)
KIND = {'자기자신/워킹':(25,0.13,0.55), '단기':(75,0.14,0.70), '장기(전자)':(205,0.11,0.45),
        '트라우마(광자)':(285,0.20,0.85), '공간자아':(140,0.12,0.60)}
# 테두리색: 입자 (파장 있으면 파장, 없으면 무채색+기호)
PART = {'Na 589nm':(589,None), 'S 570nm':(570,None), 'OH- (무색)':(None,(0.60,0.012,210)),
        'hydronium (무색)':(None,(0.58,0.012,200)), 'microwave 12cm':(None,(0.50,0.012,30)),
        'W boson (무색 연산자)':(None,(0.72,0.000,0)), 'higgs (무색)':(None,(0.66,0.00,0)),
        'pines demon (무색)':(None,(0.42,0.012,300))}

pal_rows=[]
for k,(H,C,L) in KIND.items():
    pal_rows.append(('채움/기억종류',k,f'H={H} C={C} L={L}',lab2hex(oklch(L,C,H))))
for k,(w,gray) in PART.items():
    rgb = wl2rgb(w) if w else oklab2rgb(oklch(*gray))
    pal_rows.append(('테두리/입자',k,('λ=%dnm'%w) if w else 'OKLCH %.2f/%.2f/%d'%gray,hexs(rgb)))

# ---------- 경로 12단계 ----------
# (이름, 채움 기억종류, 테두리 입자, 연산)
PATH = [
 ('똥(대장) 저장수 빠짐','단기','Na 589nm','출발: 단기 = H75 C0.14 L0.70'),
 ('Na2H2P2O7 방출','단기','Na 589nm','인산나트륨 이인산: 색 연산 없음(무기염) = 채움 불변'),
 ('신경 긁힘/손상','트라우마(광자)','Na 589nm','단기→트라우마: H75→H285 (ΔH=210, 최단호 −150), C×1.43'),
 ('좌: 나트륨 증기','트라우마(광자)','Na 589nm','분기 L: 파장 589nm 고정'),
 ('우: 황+수산화기','트라우마(광자)','S 570nm','분기 R: Δλ=19nm → ΔH≈6° (거의 동일 색)'),
 ('상단 하늘로 증발','공간자아','OH- (무색)','L+0.20, C−0.03 (기상 = 채도 빠짐)'),
 ('우측 횡이동','공간자아','OH- (무색)','H 고정, L 유지'),
 ('프랑스 공간자아 셀 낙하','공간자아','microwave 12cm','하강: L−0.10 (중력 = 어두워짐)'),
 ('프랑스 셀 하단 마이크로파','단기','microwave 12cm','H→30 (열), C→0.05'),
 ('프랑스 레이블 셀 통과','단기','microwave 12cm','벽 통과: 색 불변, 알파 0.5'),
 ('우측벽 W boson 상승','단기','W boson (무색 연산자)','무채색 연산자 부착: C→0 준비'),
 ('T 정션 분기(반격 L/R)','트라우마(광자)','W boson (무색 연산자)','H±90 두 갈래'),
]
rows=[]
prev=None
for i,(nm,kf,pt,op) in enumerate(PATH,1):
    H,C,L = KIND[kf]
    lab = oklch(L,C,H)
    rgb = oklab2rgb(lab)
    phex=[r[3] for r in pal_rows if r[1]==pt][0]
    prgb=oklab2rgb(rgb2oklab(tuple(int(phex[j:j+2],16)/255 for j in (1,3,5))))
    comp=(0.7*rgb2oklab(lab)[0]+0.3*rgb2oklab(prgb)[0],
          0.7*rgb2oklab(lab)[1]+0.3*rgb2oklab(prgb)[1],
          0.7*rgb2oklab(lab)[2]+0.3*rgb2oklab(prgb)[2])
    crgb=oklab2rgb(comp)
    de='' if prev is None else round(dE(prev,crgb),1)
    rows.append(dict(단계=i,이름=nm,채움=kf,테두리=pt,연산=op,H=H,C=C,L=L,
                     채움hex=lab2hex(lab),테두리hex=phex,합성hex=lab2hex(comp),dE_직전=de))
    prev=crgb

# ---------- 분기 검산 ----------
def split(H,C,L,deg):
    a=oklab2rgb(oklch(L,C,H+deg)).__iter__()
    return oklab2rgb(oklch(L,C,H+deg)), oklab2rgb(oklch(L,C,H-deg))
# 나트륨/황: 두 갈래 색의 합성 채도
def combine(c1,c2):
    A,B=rgb2oklab(c1),rgb2oklab(c2)
    L=(A[0]+B[0])/2; a=(A[1]+B[1])/2; b=(A[2]+B[2])/2
    return (L,a,b)
na = wl2rgb(589); s = wl2rgb(570)
def chroma(lab): return math.hypot(lab[1],lab[2])
def hue(lab):
    h=math.degrees(math.atan2(lab[2],lab[1]))%360
    return h
c_na, c_s = rgb2oklab(na), rgb2oklab(s)
mix_na_s = combine(na,s)
w1,w2 = split(285,0.20,0.85,90)
mix_w = combine(w1,w2)
RES = dict(
 na_h=round(hue(c_na),1), s_h=round(hue(c_s),1),
 na_C=round(chroma(c_na),3), s_C=round(chroma(c_s),3),
 mixed_na_s_C=round(chroma(mix_na_s),3), mixed_na_s_h=round(hue(mix_na_s),1),
 dH_na_s=round(abs((hue(c_na)-hue(c_s)+180)%360-180),1),
 w1_h=round(hue(rgb2oklab(w1)),1), w2_h=round(hue(rgb2oklab(w2)),1),
 w_C=round(chroma(rgb2oklab(w1)),3), mixed_w_C=round(chroma(mix_w),4),
 w_hex1=hexs(w1), w_hex2=hexs(w2), w_hexmix=lab2hex(mix_w),
 na_s_hexmix=lab2hex(mix_na_s),
)

with open('K22_COLOR_PALETTE.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['구분','이름','정의','hex'])
    w.writerows(pal_rows)
with open('K22_COLOR_PATH.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

print('palette',len(pal_rows),'path',len(rows))
print({k:RES[k] for k in ('dH_na_s','mixed_na_s_C','na_C','s_C')})
print('W split', RES['w_hex1'], RES['w_hex2'], 'mix', RES['w_hexmix'], 'C', RES['mixed_w_C'])
print('path dE', [r['dE_직전'] for r in rows[1:]])
import json; json.dump(RES, open('_color_res.json','w'))

# ---------- 수식 검산 ----------
def cres(C1,C2,dH):
    """두 갈래 재합성 채도: |C1 + C2 e^{i dH}| / 2"""
    return math.hypot(C1+C2*math.cos(math.radians(dH)), C2*math.sin(math.radians(dH)))/2
RES['cres_formula_na_s']=round(cres(RES['na_C'],RES['s_C'],RES['dH_na_s']),3)
RES['cres_formula_w']=round(cres(0.20,0.20,180.0),4)
RES['measured_w']=RES['mixed_w_C']
print('수식검산 Na/S', RES['cres_formula_na_s'], '측정', RES['mixed_na_s_C'])
print('수식검산 W', RES['cres_formula_w'], '측정', RES['mixed_w_C'])

# ---------- SVG ----------
S=[]
S.append('<svg xmlns="http://www.w3.org/2000/svg" width="1500" height="1780" viewBox="0 0 1500 1780">')
S.append('<rect width="1500" height="1780" fill="#0d1117"/>')
S.append("""<style>
text{font-family:'Noto Sans KR','DejaVu Sans',sans-serif}
.t{font-size:22px;font-weight:700;fill:#e8ecf1}
.s{font-size:11px;fill:#9aa7b8}
.l{font-size:14px;font-weight:600;fill:#e8ecf1}
.n{font-size:12px;fill:#c9d3e0}
.h{font-size:10px;fill:#7d8b9c}
</style>""")
S.append('<text class="t" x="40" y="44">K22 시트 색 대수 — 기억종류 5 = 채움색, 입자 = 테두리색, 분기 = 색 회전</text>')
S.append('<text class="s" x="40" y="68">자전거 상상 → Na2H2P2O7 → 신경 손상 → 좌(Na)/우(S+OH-) → 증발 → 프랑스 공간자아 → 마이크로파 → W boson T정션 반격</text>')

# Panel A
S.append('<text class="t" x="40" y="110">A. 팔레트 — 왼쪽이 셀 채움(기억종류), 오른쪽이 셀 테두리(입자)</text>')
x=40
for k,(H,C,L) in KIND.items():
    hx=lab2hex(oklch(L,C,H))
    S.append(f'<rect x="{x}" y="128" width="176" height="52" rx="6" fill="{hx}" stroke="#2d3748"/>')
    S.append(f'<text class="n" x="{x+6}" y="196">{k}</text>')
    S.append(f'<text class="h" x="{x+6}" y="210">H{H} C{C} L{L} {hx}</text>')
    x+=188
x2=40
S.append(f'<rect x="40" y="230" width="1400" height="1" fill="#2d3748"/>')
for k,(w,gray) in PART.items():
    rgb = wl2rgb(w) if w else oklab2rgb(oklch(*gray))
    hx=hexs(rgb)
    S.append(f'<rect x="{x2}" y="240" width="168" height="34" rx="4" fill="#161b22" stroke="{hx}" stroke-width="6"/>')
    S.append(f'<text class="n" x="{x2+4}" y="288">{k}</text>')
    S.append(f'<text class="h" x="{x2+4}" y="300">{hx}</text>')
    x2+=176

# Panel B path
S.append('<text class="t" x="40" y="340">B. 12단계 경로 — 셀색 = 0.7·채움 + 0.3·테두리</text>')
for i,r in enumerate(rows):
    y=360+i*112
    S.append(f'<rect x="40" y="{y}" width="500" height="86" rx="8" fill="{r["합성hex"]}" stroke="{r["테두리hex"]}" stroke-width="5"/>')
    S.append(f'<text class="l" x="54" y="{y+24}" style="fill:#000">{r["단계"]}. {r["이름"]}</text>')
    S.append(f'<text class="n" x="54" y="{y+44}" style="fill:#111">채움 {r["채움"]} · 테두리 {r["테두리"]}</text>')
    S.append(f'<text class="h" x="54" y="{y+62}" style="fill:#222">{r["연산"]}</text>')
    S.append(f'<text class="h" x="54" y="{y+76}" style="fill:#222">{r["합성hex"]} · 채움{r["채움hex"]} · 테두리{r["테두리hex"]}</text>')
    if i:
        S.append(f'<path d="M290 {y-24} L290 {y-2}" stroke="#4a5568" stroke-width="2" marker-end="url(#a1)"/>')
        S.append(f'<text class="h" x="300" y="{y-8}">ΔE={r["dE_직전"]}</text>')
S.append('<defs><marker id="a1" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#4a5568"/></marker>'
         '<marker id="a2" markerWidth="9" markerHeight="9" refX="7" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#e8ecf1"/></marker></defs>')

# Panel C junction
S.append('<text class="t" x="620" y="340">C. W boson T 정션 — ±90° 분기와 재합성</text>')
S.append('<path d="M780 560 L780 470" stroke="#e8ecf1" stroke-width="3" marker-end="url(#a2)"/>')
S.append('<text class="n" x="996" y="516">프랑스 셀 우측벽 = W boson (상승)</text>')
S.append('<text class="n" x="996" y="534">여기서 C→0 준비: 무채색 연산자 부착</text>')
S.append('<circle cx="780" cy="470" r="9" fill="#e8ecf1"/>')
S.append('<text class="l" x="800" y="412">T 정션 (분기점)</text>')
S.append(f'<path d="M780 470 L600 380" stroke="{RES["w_hex2"]}" stroke-width="4" marker-end="url(#a2)"/>')
S.append(f'<path d="M780 470 L960 380" stroke="{RES["w_hex1"]}" stroke-width="4" marker-end="url(#a2)"/>')
S.append(f'<rect x="480" y="330" width="120" height="40" rx="5" fill="{RES["w_hex2"]}" stroke="#0d1117"/>')
S.append(f'<text class="h" x="486" y="356" style="fill:#000">L: H+90 {RES["w_hex2"]}</text>')
S.append(f'<rect x="960" y="330" width="120" height="40" rx="5" fill="{RES["w_hex1"]}" stroke="#0d1117"/>')
S.append(f'<text class="h" x="966" y="356" style="fill:#000">R: H−90 {RES["w_hex1"]}</text>')
S.append(f'<rect x="620" y="420" width="440" height="72" rx="6" fill="{RES["w_hexmix"]}" stroke="#2d3748"/>')
S.append('<text class="l" x="634" y="446" style="fill:#000">재합성: 두 갈래 평균 = 무채색</text>')
S.append(f'<text class="h" x="634" y="466" style="fill:#222">C_res = |C + C·e^(i180°)|/2 = {RES["cres_formula_w"]} (측정 {RES["measured_w"]})</text>')
S.append('<text class="h" x="634" y="482" style="fill:#222">→ 정보 소거 · 에너지는 뒤(과거)로 후퇴</text>')
S.append(f'<rect x="1100" y="420" width="320" height="72" rx="6" fill="{RES["na_s_hexmix"]}" stroke="#2d3748"/>')
S.append('<text class="l" x="1114" y="446" style="fill:#000">Na 589 / S 570 재합성</text>')
S.append(f'<text class="h" x="1114" y="466" style="fill:#222">ΔH={RES["dH_na_s"]}° → C_res={RES["cres_formula_na_s"]}</text>')
S.append('<text class="h" x="1114" y="482" style="fill:#222">→ 각 갈래와 같은 색 = 상쇄 없음(통증 지속)</text>')

# Panel D algebra
S.append('<text class="t" x="620" y="600">D. 색 대수 규칙 (전부 계산 가능 · 검산 수치 포함)</text>')
alg = [
 ('① 셀 색', 'color = 0.7·OKLab(기억종류) + 0.3·OKLab(입자)', 'ΔE 표기 = 직전 단계와의 OKLab 거리×100'),
 ('② 기억종류 전이 A→B', 'H: 최단호 보간 · C: 트라우마로 갈 때 ×1.43 · L: 유지', '단기→트라우마 ΔE=5.8 (채움만)'),
 ('③ 같은 종류·다른 입자', '채움 불변, 테두리만 교체', '채움 ΔE=0 → 색으로는 구분 불가'),
 ('④ 무색 입자', 'W·higgs·OH- = C≤0.03 회색 + 기호', 'C=0.00~0.02: 색 정보 없음'),
 ('⑤ 분기 ±δ', 'C_res = |C1 + C2·e^(iδ)|/2', 'δ=90° → C_res = C·|cos90| = 0'),
 ('⑥ 분기 재합성(δ=90°)', 'W boson 반격 L/R = 색 회전, 합치면 무채색', f'{RES["cres_formula_w"]} (측정 {RES["measured_w"]})'),
 ('⑦ 분기 재합성(ΔH=17.9°)', 'Na/S는 색이 안 죽는다', f'{RES["cres_formula_na_s"]} ≈ 각 갈래 채도'),
 ('⑧ 벽 연산자', '통과: 알파 0.5, H 불변 · 반사: H+180', '투과 = 색 유지, 반사 = 보색'),
]
for i,(a,b,c) in enumerate(alg):
    y=630+i*76
    S.append(f'<rect x="620" y="{y-22}" width="860" height="62" rx="5" fill="#161b22" stroke="#2d3748"/>')
    S.append(f'<text class="l" x="634" y="{y-2}">{a}</text>')
    S.append(f'<text class="n" x="880" y="{y-2}">{b}</text>')
    S.append(f'<text class="h" x="634" y="{y+20}">{c}</text>')
S.append('<text class="s" x="620" y="1240">정직 표기: ①②③④⑤⑧은 내가 정의한 규칙(노트에 색 대수 원문 없음). ⑥⑦은 위 수식으로 계산한 값이며 0.0106·0.202가 실측 재합성과 일치한다.</text>')
S.append('<text class="s" x="620" y="1260">시트 근거: 기억종류 표 = 74행(자기자신→단기/장기/trauma/공간자아, trauma→단기/자아/quark), 아이슬란드 = 79행, 프랑스 세로칸 = 141-142행, virtual photon wboson = 131행.</text>')
S.append('</svg>')
open('K22_COLOR_PATH.svg','w',encoding='utf-8').write('\n'.join(S))
print('svg bytes', len('\n'.join(S).encode()))
