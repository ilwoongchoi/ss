import pandas as pd, numpy as np, math, itertools, html, json
df = pd.read_csv('/home/user/tool-results/tt/thetable_master_128_v6_geo.csv', dtype=str).fillna('-')
n=len(df); cols=list(df.columns)
def H(s):
    p=s.value_counts(normalize=True).values; p=p[p>0]; return float(-(p*np.log2(p)).sum())
def Hcond(a,b):
    tab=pd.crosstab(a,b); p=tab.values/tab.values.sum(); pb=p.sum(axis=0)
    return float(-np.sum(p[p>0]*np.log2(p[p>0]))+np.sum(pb[pb>0]*np.log2(pb[pb>0])))
slot=df['슬롯']
# --- domain table (independent classes) ---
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
doms=[]
for g,members in groups.items():
    rep=members[0]; vc=df[rep].value_counts()
    k=len(vc); h=H(df[rep]); mx=int(vc.iloc[0]); top=str(vc.index[0])[:28]
    h8=Hcond(df[rep],df['8D차원'])
    share=mx/n
    if h>=6.999: feat='전단사(128값). 슬롯의 순열 복사본'
    elif h>=4: feat=f'부분 분할 {k}값. H={h:.3f}'
    elif k==1: feat='상수. 정보 0'
    else: feat=f'{k}값 분할. H={h:.3f}'
    if h8<1e-9: leak='8D 섹터에 완전 종속'
    elif h8>3: leak=f'섹터를 거의 무시. 교차 H={h8:.3f}'
    else: leak=f'섹터와 부분 겹침. 교차 H={h8:.3f}'
    extra=[]
    if share>0.5: extra.append(f'{top}이 {mx}칸({share*100:.0f}%)')
    singles=int((vc==1).sum())
    if singles>=8: extra.append(f'1칸짜리 값 {singles}개')
    doms.append(dict(name=rep,members=members,k=k,h=h,mx=mx,top=top,h8=h8,feat=feat,leak=leak,extra=', '.join(extra)))
doms.sort(key=lambda d:(-d['h'],-len(d['members'])))
# --- layout ---
W,Hh=2480,1780
cx,cy=780,850
sectors=df['8D차원'].astype(str).tolist()
order=[]
snames=sorted(set(sectors), key=lambda s:['r (neutrino)','g (muon)','h (gluon)','s (quark)','d (tau)','nu (w_boson)','gamma (photon)','p (higgs)'].index(s) if s in ['r (neutrino)','g (muon)','h (gluon)','s (quark)','d (tau)','nu (w_boson)','gamma (photon)','p (higgs)'] else 99)
pos={}
R_out=600; R_hub=300
perc=['#2563eb','#dc2626','#059669','#7c3aed']
bloods=sorted(df['혈액형캐리어'].unique())
bcol={b:perc[i%4] for i,b in enumerate(bloods)}
role_ring={'수면':1,'운반':2,'처리':3,'배출':4,'암흑 저장':5}
node_svg=[]; edge_svg=[]; lab_svg=[]
core=f'<circle cx="{cx}" cy="{cy}" r="96" fill="#0f172a"/><text x="{cx}" y="{cy-14}" text-anchor="middle" font-size="17" font-weight="700" fill="#fff">128 슬롯</text><text x="{cx}" y="{cy+8}" text-anchor="middle" font-size="15" fill="#93c5fd">H = 7.000 비트</text><text x="{cx}" y="{cy+32}" text-anchor="middle" font-size="11" fill="#cbd5e1">전체 표 정보량도 7.000</text>'
for si,sname in enumerate(snames):
    idx=[i for i,s in enumerate(sectors) if s==sname]
    a0=si*45.0
    hubx=cx+R_hub*math.cos(math.radians(a0)); huby=cy+R_hub*math.sin(math.radians(a0))
    edge_svg.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{hubx:.1f}" y2="{huby:.1f}" stroke="#94a3b8" stroke-width="2"/>')
    lx=cx+(R_out+95)*math.cos(math.radians(a0)); ly=cy+(R_out+95)*math.sin(math.radians(a0))
    lab_svg.append(f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="middle" font-size="19" font-weight="700" fill="#0f172a">{html.escape(sname)}</text>')
    lab_svg.append(f'<text x="{lx:.1f}" y="{ly+22:.1f}" text-anchor="middle" font-size="13" fill="#64748b">{len(idx)}칸</text>')
    prev=None
    for j,i in enumerate(idx):
        ang=a0-20+40*(j/(len(idx)-1)) if len(idx)>1 else a0
        x=cx+R_out*math.cos(math.radians(ang)); y=cy+R_out*math.sin(math.radians(ang))
        pos[i]=(x,y,ang)
        edge_svg.append(f'<line x1="{hubx:.1f}" y1="{huby:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="#e2e8f0" stroke-width="1"/>')
        if prev: edge_svg.append(f'<line x1="{prev[0]:.1f}" y1="{prev[1]:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="#cbd5e1" stroke-width="1.5"/>')
        prev=(x,y)
    edge_svg.append(f'<circle cx="{hubx:.1f}" cy="{huby:.1f}" r="26" fill="#0f172a"/><text x="{hubx:.1f}" y="{huby+4:.1f}" text-anchor="middle" font-size="10" fill="#fff">{html.escape(sname.split(" ")[0])}</text>')
# nodes
for i,row in df.iterrows():
    x,y,ang=pos[i]
    b=row['혈액형캐리어']; col=bcol[b]
    role=row['폐기역할']; rw=role_ring.get(role,2)+1
    phon = row['포논8모드']!='-'
    if phon:
        edge_svg.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{cx}" y2="{cy}" stroke="#f59e0b" stroke-width="2" stroke-dasharray="6 5" opacity=".85"/>')
    r=11 if phon else 8
    node_svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}" stroke="{"#f59e0b" if phon else "#fff"}" stroke-width="{rw}"/>')
    tx=cx+(R_out+22)*math.cos(math.radians(ang)); ty=cy+(R_out+22)*math.sin(math.radians(ang))
    anchor='middle'
    node_svg.append(f'<text x="{tx:.1f}" y="{ty+3:.1f}" text-anchor="{anchor}" font-size="9" fill="#334155">{html.escape(str(row["슬롯"]))} {html.escape(str(row["원소"]).split("(")[0])}</text>')
# g band deviation ticks (g!=0) as outer markers
for i,row in df.iterrows():
    if str(row['g(위도밴드)'])!='0':
        x,y,ang=pos[i]
        x1=cx+(R_out-16)*math.cos(math.radians(ang)); y1=cy+(R_out-16)*math.sin(math.radians(ang))
        x2=cx+(R_out+16)*math.cos(math.radians(ang)); y2=cy+(R_out+16)*math.sin(math.radians(ang))
        edge_svg.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#dc2626" stroke-width="3"/>')
# legend
leg=[('노드 색 = 혈액형 캐리어 4종','#64748b')]+[(b,bcol[b]) for b in bloods]
leg_lines=[]
y0=170
for t,c in leg:
    leg_lines.append(f'<circle cx="120" cy="{y0-4}" r="7" fill="{c}"/><text x="138" y="{y0}" font-size="14" fill="#334155">{html.escape(t)}</text>')
    y0+=28
leg_lines.append(f'<line x1="105" y1="{y0-10}" x2="135" y2="{y0-10}" stroke="#f59e0b" stroke-width="2" stroke-dasharray="6 5"/><text x="145" y="{y0-5}" font-size="14" fill="#334155">점선 = 포논 8모드 (8칸만 값 있음)</text>')
y0+=28
leg_lines.append(f'<line x1="105" y1="{y0-10}" x2="135" y2="{y0-10}" stroke="#dc2626" stroke-width="3"/><text x="145" y="{y0-5}" font-size="14" fill="#334155">빨간 눈금 = g 밴드 이탈 48칸 (나머지 80칸은 0)</text>')
y0+=28
leg_lines.append(f'<text x="120" y="{y0-5}" font-size="14" fill="#334155">노드 테두리 두께 = 폐기역할 5종 (수면·운반·처리·배출·암흑저장)</text>')
y0+=34
leg_lines.append(f'<text x="120" y="{y0-5}" font-size="13" fill="#64748b">바깥 고리 = 8D차원 8섹터 × 16칸. 허브 = 섹터 중심.</text>')
# panel
px=1560; py=90
panel=[f'<rect x="{px-30}" y="60" width="880" height="1660" fill="#fff" stroke="#e2e8f0" rx="14"/>',
       f'<text x="{px}" y="{py+18}" font-size="22" font-weight="700" fill="#0f172a">도메인 46개: 기하 특징과 리키지</text>',
       f'<text x="{px}" y="{py+44}" font-size="13" fill="#64748b">표 76열 중 서로 독립인 46개. 리키지 = 8D 섹터 구조에서 벗어난 지점.</text>']
yy=py+78
col_i=0
per_col=23
for di,d in enumerate(doms):
    if di>=46: break
    cx2=px+ (0 if di<per_col else 445)
    if di==per_col: yy=py+78
    nm=d['name'] if len(d['name'])<=14 else d['name'][:13]+'…'
    extra=f" · {d['extra']}" if d['extra'] else ''
    extra_lab = f" · 21열 복사" if len(d['members'])>3 else ''
    panel.append(f'<text x="{cx2}" y="{yy}" font-size="13.5" font-weight="700" fill="#0f172a">{di+1}. {html.escape(nm)} <tspan fill="#94a3b8" font-weight="400">H={d["h"]:.2f}</tspan></text>')
    panel.append(f'<text x="{cx2}" y="{yy+15}" font-size="11.5" fill="#334155">{html.escape(d["feat"])}</text>')
    panel.append(f'<text x="{cx2}" y="{yy+29}" font-size="11.5" fill="#b91c1c">리키지: {html.escape(d["leak"])}{html.escape(extra_lab)}</text>')
    panel.append(f'<text x="{cx2}" y="{yy+42}" font-size="10.5" fill="#64748b">{html.escape(extra)}</text>')
    yy+=62
panel.append(f'<text x="{px}" y="1700" font-size="11" fill="#94a3b8">자료: thetable_master_128_v6_geo.csv 128행 76열. 엔트로피는 실측.</text>')
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}" font-family="Noto Sans KR, Apple SD Gothic Neo, Malgun Gothic, sans-serif">',
     '<rect width="100%" height="100%" fill="#f8fafc"/>',
     f'<text x="90" y="70" font-size="30" font-weight="800" fill="#0f172a">전우주 도표: 128칸 노드맵</text>',
     f'<text x="90" y="100" font-size="14" fill="#475569">8D차원 8섹터 × 16칸 = 128. 각 칸이 도메인 하나를 대표하고, 간선은 같은 섹터 소속을 뜻한다.</text>',
     '<g>',''.join(edge_svg),'</g>',
     core,
     '<g>',''.join(node_svg),'</g>',
     '<g>',''.join(lab_svg),'</g>',
     '<g>',''.join(leg_lines),'</g>',
     '<g>',''.join(panel),'</g>',
     '</svg>']
open('/home/user/tool-results/um/universe_map.svg','w',encoding='utf-8').write('\n'.join(svg))
print('bytes', len('\n'.join(svg)))
print('domains', len(doms))
for d in doms[:12]: print(d['name'], d['h'], d['k'], d['leak'], d['extra'])
