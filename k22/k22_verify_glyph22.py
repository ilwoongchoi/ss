# -*- coding: utf-8 -*-
"""K22_ORBITAL_GLYPHS.svg 독립 검증: 128셀 전부 CSV 값과 그림 요소 대조.
검사: 실루엣 색(캐리어) / 점선(과거) / 크기(b1) / 모양(b2 원 vs 두엽) / h 큰틱 각도 / m 큰분절 각도 /
      게이트 켜진 수 / 지각고리 점선(c) / W±Z0 문자열 / 수크로스 점 채움 / 라벨(K22·시간·나라)"""
import csv, math, re, collections, xml.etree.ElementTree as ET
NS='{http://www.w3.org/2000/svg}'
INV={'#8b5cf6':'gluon','#7c3aed':'muon','#f59e0b':'photon','#ec4899':'w_boson',
     '#3b82f6':'quark','#06b6d4':'tau','#10b981':'neutrino','#ef4444':'higgs'}
rows=list(csv.DictReader(open('K22_MASTER_FULL_128.csv',encoding='utf-8')))
CW,CH,R=200,256,46
cells={((i%16)*CW+CW/2,(i//16)*CH+CH/2):r for i,r in enumerate(rows)}

def idx_of(x,y,cx,cy,n):
    a=(math.atan2(y-cy,x-cx)+math.pi/2)%(2*math.pi)
    return int(round(a/(2*math.pi)*n))%n

root=ET.parse('K22_ORBITAL_GLYPHS.svg').getroot()
by=collections.defaultdict(list)
for el in root.iter():
    a=el.attrib
    if el.tag==NS+'line': px,py=(float(a['x1'])+float(a['x2']))/2,(float(a['y1'])+float(a['y2']))/2
    elif el.tag==NS+'circle': px,py=float(a['cx']),float(a['cy'])
    elif el.tag==NS+'text': px,py=float(a['x']),float(a['y'])
    elif el.tag==NS+'path':
        m=re.match(r'M ([\d.\-]+) ([\d.\-]+)',a['d'])
        if not m: continue
        px,py=float(m.group(1)),float(m.group(2))
    elif el.tag==NS+'polygon':
        px,py=map(float,a['points'].split()[0].split(','))
    else: continue
    k=min(cells,key=lambda c:(c[0]-px)**2+(c[1]-py)**2)
    if abs(k[0]-px)<=CW/2 and abs(k[1]-py)<=CH/2: by[k].append((el.tag,a,el))

bad=[]
for (cx,cy),r in cells.items():
    els=by[(cx,cy)]; sid=r['슬롯']
    carrier=r['캐리어(b5-b7)'].split('→')[-1].strip().lower()
    past='과거' in r['과거/현재']; h=int(r['h']); mm=int(r['m']); c=int(r['c'])
    gates=sum(int(r[x]) for x in ('b11빙상','b12밤캐리어','b13오로라'))
    letters=r['MBTI×혈액형×성별'].split('×')[0]
    b1=1 if letters[0]=='E' else 0; b2=1 if letters[1]=='S' else 0
    sil=[(t,a) for t,a,_ in els if a.get('fill-opacity')=='0.16']
    if len(sil)!=1: bad.append((sid,'실루엣수',len(sil))); continue
    t,a=sil[0]
    if INV.get(a['fill'].lower())!=carrier: bad.append((sid,'색',a['fill'],carrier))
    if ('stroke-dasharray' in a)!=past: bad.append((sid,'과거점선',('stroke-dasharray' in a),past))
    if (t==NS+'polygon')!=bool(b2): bad.append((sid,'b2모양',t.split('}')[1],b2))
    if t==NS+'circle':
        exp=R*(0.72 if b1==0 else 1.0)
        if abs(float(a['r'])-exp)>0.15: bad.append((sid,'b1크기',a['r'],exp))
    bigt=[a2 for t2,a2,_ in els if t2==NS+'line' and a2.get('stroke')=='#7c3aed' and a2.get('stroke-width')=='2.2']
    if len(bigt)!=1: bad.append((sid,'h틱수',len(bigt)))
    elif idx_of(float(bigt[0]['x2']),float(bigt[0]['y2']),cx,cy,32)!=h: bad.append((sid,'h각도',idx_of(float(bigt[0]['x2']),float(bigt[0]['y2']),cx,cy,32),h))
    bigm=[a2 for t2,a2,_ in els if t2==NS+'path' and a2.get('stroke')=='#e5811f' and a2.get('stroke-width')=='3']
    if len(bigm)!=1: bad.append((sid,'m분절수',len(bigm)))
    else:
        m2=re.match(r'M ([\d.\-]+) ([\d.\-]+)',bigm[0]['d'])
        got=idx_of(float(m2.group(1)),float(m2.group(2)),cx,cy,8)
        if got!=mm: bad.append((sid,'m각도',got,mm))
    on=sum(1 for t2,a2,_ in els if t2==NS+'line' and a2.get('stroke')=='#1a9e5f' and a2.get('stroke-width')=='3')
    if on!=gates: bad.append((sid,'게이트',on,gates))
    crust=[a2 for t2,a2,_ in els if t2==NS+'circle' and abs(float(a2.get('r',-1))-(R+10))<0.5]
    if len(crust)!=1: bad.append((sid,'지각고리수',len(crust)))
    elif ('stroke-dasharray' in crust[0])!=bool(c): bad.append((sid,'c점선',('stroke-dasharray' in crust[0]),c))
    wt=[e.text for t2,a2,e in els if t2==NS+'text' and a2.get('fill')=='#555']
    w=r['w성별'].strip()
    if len(wt)!=1 or wt[0]!=w: bad.append((sid,'W문자',wt,w))
    dot=[a2 for t2,a2,_ in els if t2==NS+'circle' and abs(float(a2.get('r',-1))-4.5)<0.01]
    if len(dot)!=1: bad.append((sid,'수크로스점',len(dot)))
    else:
        filled = dot[0].get('fill')=='#111'
        if filled != (r['self-deceit'].strip().lower()=='yes'): bad.append((sid,'수크로스채움',filled,r['self-deceit']))
    lab=[e.text or '' for t2,a2,e in els if t2==NS+'text']
    if not any(r['나라'] in x and r['시간'] in x for x in lab): bad.append((sid,'나라/시간라벨',lab[:2],r['나라'],r['시간']))
    if not any('K22 '+r['K22'] in x for x in lab): bad.append((sid,'K22라벨',r['K22']))

print('검증 셀:',len(cells),' 요소 배정 총',sum(len(v) for v in by.values()))
print('불일치:',len(bad))
for b in bad[:25]: print('  ',b)
