import pandas as pd, numpy as np, math, itertools, html
df = pd.read_csv('/home/user/tool-results/tt/thetable_master_128_v6_geo.csv', dtype=str).fillna('-')
cols=list(df.columns); n=len(df)
def H(s):
    p=s.value_counts(normalize=True).values; p=p[p>0]; return float(-(p*np.log2(p)).sum())
def Hcond(a,b):
    tab=pd.crosstab(a,b); p=tab.values/tab.values.sum(); pb=p.sum(axis=0)
    return float(-np.sum(p[p>0]*np.log2(p[p>0]))+np.sum(pb[pb>0]*np.log2(pb[pb>0])))
par={c:c for c in cols}
def f(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
def u(a,b):
    ra,rb=f(a),f(b)
    if ra!=rb: par[ra]=rb
for a,b in itertools.combinations(cols,2):
    if Hcond(df[a],df[b])<1e-9 and Hcond(df[b],df[a])<1e-9: u(a,b)
groups={}
for c in cols: groups.setdefault(f(c),[]).append(c)
HAND={
 'g(위도밴드)':'위도 밴드 8개인데 0번이 80칸. 균등 분할이 아니다',
 '폐기역할':'수면·운반·처리 32칸씩, 배출·암흑저장 16칸씩. 3:2 비율',
 '포논8모드':'8칸만 값이 있고 120칸 공백. 채움률 6.25%',
 '혈액형캐리어':'4값 × 32칸. 정확히 4등분',
 't윈도우':'5값인데 32/32/32/24/8. 마지막만 8칸',
 '토양군':'42값으로 잘게 쪼개짐. 1칸짜리 13개',
 '시간':'120값. 128칸을 거의 다 다르게 부름',
 '암석':'128값 전단사. 암석명과 1:1',
 '원소':'128값 전단사. 원소기호와 1:1',
 '입자(L1)':'119값. 9칸이 중복',
 '길항제':'123값',
 '8D차원':'8섹터 × 16칸. 유일하게 정확한 8등분',
}
doms=[]
for g,members in groups.items():
    rep=members[0]; vc=df[rep].value_counts(); k=len(vc); h=H(df[rep])
    h8=Hcond(df[rep],df['8D차원'])
    sizes=[int(x) for x in vc.values[:6]]
    sig='·'.join(str(s) for s in sizes)
    if h>=6.999: feat=f'128값 전단사. H=7.000'
    elif k==1: feat='상수. 정보 0'
    else: feat=f'{k}값 분할 H={h:.2f}. 셀 크기 {sig}'
    note=HAND.get(rep)
    leak = note if note else ('8D 섹터에 종속' if h8<1e-9 else f'8D 섹터와 독립 (교차 H={h8:.2f})')
    if len(members)>3: leak += f' · {len(members)}열 복사'
    doms.append(dict(name=rep,h=h,k=k,feat=feat,leak=leak))
doms.sort(key=lambda d:(-d['h'],-d['k']))
W,Hh=2600,1800
cx,cy=980,900
snames=['r (neutrino)','g (muon)','h (gluon)','s (quark)','d (tau)','nu (w_boson)','gamma (photon)','p (higgs)']
bcol={'양전자+중성자':'#2563eb','양전자=공간':'#dc2626','중성자=물질':'#059669','중성자=공간':'#7c3aed'}
rw={'수면':1.5,'운반':2.5,'처리':3.5,'배출':4.5,'암흑 저장':5.5}
edge=[]; node=[]; lab=[]
core=(f'<circle cx="{cx}" cy="{cy}" r="104" fill="#0f172a"/>'
      f'<text x="{cx}" y="{cy-22}" text-anchor="middle" font-size="18" font-weight="700" fill="#fff">128칸</text>'
      f'<text x="{cx}" y="{cy+2}" text-anchor="middle" font-size="16" fill="#93c5fd">H=7.000</text>'
      f'<text x="{cx}" y="{cy+24}" text-anchor="middle" font-size="11" fill="#cbd5e1">표 전체 정보량도 7.000</text>'
      f'<text x="{cx}" y="{cy+44}" text-anchor="middle" font-size="11" fill="#f59e0b">새 정보 0</text>')
for si,sname in enumerate(snames):
    idx=[i for i in range(n) if df.loc[i,'8D차원']==sname]
    ang=math.radians(-90+si*45)
    ex,ey=math.cos(ang),math.sin(ang)
    right = ex>0.2
    left = ex<-0.2
    hx,hy=cx+150*ex, cy+150*ey
    edge.append(f'<line x1="{cx}" y1="{cy}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="#94a3b8" stroke-width="2.5"/>')
    edge.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="30" fill="#1e293b"/>')
    edge.append(f'<text x="{hx:.1f}" y="{hy+5:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">{html.escape(sname.split(" ")[0])}</text>')
    lx,ly=cx+150*ex*1.0, cy+150*ey*1.0
    off = -40 if True else 40
    tx,ty=(hx+ (0 if abs(ex)<0.2 else (-46 if ex<0 else 46)), hy + (-38 if abs(ey)>0.5 else -38))
    ax='middle' if abs(ex)<0.2 else ('end' if ex<0 else 'start')
    lab.append(f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{ax}" font-size="17" font-weight="800" fill="#0f172a">{html.escape(sname)}</text>')
    lab.append(f'<text x="{tx:.1f}" y="{ty+20:.1f}" text-anchor="{ax}" font-size="12" fill="#64748b">16칸</text>')
    prev=None
    for j,i in enumerate(idx):
        r=260+j*24
        x,y=cx+r*ex, cy+r*ey
        row=df.loc[i]
        phon=row['포논8모드']!='-'
        col=bcol.get(row['혈액형캐리어'],'#64748b')
        if prev: edge.append(f'<line x1="{prev[0]:.1f}" y1="{prev[1]:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="#cbd5e1" stroke-width="1.4"/>')
        else: edge.append(f'<line x1="{hx:.1f}" y1="{hy:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="#cbd5e1" stroke-width="1.4"/>')
        if phon: edge.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{cx}" y2="{cy}" stroke="#f59e0b" stroke-width="2" stroke-dasharray="7 6" opacity=".9"/>')
        rr=10 if phon else 7
        node.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr}" fill="{col}" stroke="{"#f59e0b" if phon else "#fff"}" stroke-width="{rw.get(row["폐기역할"],2)}"/>')
        if str(row['g(위도밴드)'])!='0':
            gx1,gy1=cx+(r-15)*ex, cy+(r-15)*ey; gx2,gy2=cx+(r+15)*ex, cy+(r+15)*ey
            edge.append(f'<line x1="{gx1:.1f}" y1="{gy1:.1f}" x2="{gx2:.1f}" y2="{gy2:.1f}" stroke="#dc2626" stroke-width="3.5"/>')
        lx2,ly2=(x-16 if left else x+16), y+3
        an='end' if left else 'start'
        node.append(f'<text x="{lx2:.1f}" y="{ly2:.1f}" text-anchor="{an}" font-size="10" fill="#334155">{html.escape(str(row["슬롯"]))} {html.escape(str(row["원소"]).split("(")[0])}</text>')
        prev=(x,y)
# legend bottom-left
leg=[f'<text x="80" y="1520" font-size="16" font-weight="700" fill="#0f172a">읽는 법</text>']
yy=1550
for t,c,extra in [('노드 색 = 혈액형 캐리어','#2563eb','양전자+중성자 / 양전자=공간 / 중성자=물질 / 중성자=공간'),
                  ('노드 테두리 두께 = 폐기역할','#334155','수면 → 암흑저장 5단계'),
                  ('점선 = 포논 8모드','#f59e0b','128칸 중 8칸만 값이 있다'),
                  ('빨간 눈금 = g 밴드 이탈','#dc2626','48칸. 나머지 80칸은 밴드 0')]:
    leg.append(f'<circle cx="92" cy="{yy-4}" r="7" fill="{c}"/>')
    leg.append(f'<text x="110" y="{yy}" font-size="13" font-weight="600" fill="#0f172a">{html.escape(t)}</text>')
    leg.append(f'<text x="330" y="{yy}" font-size="12" fill="#64748b">{html.escape(extra)}</text>')
    yy+=30
leg.append('<text x="80" y="1700" font-size="12" fill="#94a3b8">자료: thetable_master_128_v6_geo.csv 128행 76열. 엔트로피는 실측. 8섹터 = 8D차원.</text>')
# panel right
px=1720; py=90
panel=[f'<rect x="{px-40}" y="60" width="880" height="1660" fill="#fff" stroke="#e2e8f0" rx="14"/>',
       f'<text x="{px}" y="{py+16}" font-size="22" font-weight="700" fill="#0f172a">도메인 46개: 기하와 리키지</text>',
       f'<text x="{px}" y="{py+42}" font-size="12.5" fill="#64748b">표 76열 중 서로 독립인 46개. 리키지 = 구조에서 벗어난 지점.</text>']
yy=py+80; per=23
for di,d in enumerate(doms):
    if di>=46: break
    x2=px+(0 if di<per else 440)
    if di==per: yy=py+80
    nm=d['name'] if len(d['name'])<=15 else d['name'][:14]+'…'
    panel.append(f'<text x="{x2}" y="{yy}" font-size="13" font-weight="700" fill="#0f172a">{di+1}. {html.escape(nm)}<tspan fill="#94a3b8" font-weight="400"> H={d["h"]:.2f}</tspan></text>')
    panel.append(f'<text x="{x2}" y="{yy+14}" font-size="10.5" fill="#334155">{html.escape(d["feat"])}</text>')
    panel.append(f'<text x="{x2}" y="{yy+27}" font-size="10.5" fill="#b91c1c">리키지: {html.escape(d["leak"])}</text>')
    yy+=60
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}" font-family="Noto Sans KR, Apple SD Gothic Neo, Malgun Gothic, sans-serif">',
     '<rect width="100%" height="100%" fill="#f8fafc"/>',
     f'<text x="80" y="62" font-size="30" font-weight="800" fill="#0f172a">전우주 도표: 128칸 노드맵</text>',
     f'<text x="80" y="92" font-size="14" fill="#475569">중심 128칸에서 8개 섹터(8D차원)가 뻗고, 섹터마다 16칸이 사슬로 이어진다. 칸 하나가 도메인 하나를 대표한다.</text>',
     '<g>',''.join(edge),'</g>', core, '<g>',''.join(node),'</g>', '<g>',''.join(lab),'</g>', '<g>',''.join(leg),'</g>', '<g>',''.join(panel),'</g>','</svg>']
out='\n'.join(svg)
open('/home/user/tool-results/um/universe_map.svg','w',encoding='utf-8').write(out)
print('bytes',len(out))
import xml.dom.minidom as m; m.parseString(out.encode()); print('xml ok')
for d in doms[:8]: print(d['name'],'|',d['feat'],'|',d['leak'])
