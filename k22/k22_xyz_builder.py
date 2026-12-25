# -*- coding: utf-8 -*-
import csv, sys, math
sys.path.insert(0,'/tmp/k22')
from geo import G

SRC='/home/user/current-chat/k22/K22_MASTER_FULL_128.csv'
# 5행은 국가 중심점이 아니라 수도 좌표로 g가 맞는다 (경계값)
CAPITAL={'greece':('Athens',37.98,23.73),'portuguese':('Lisbon',38.72,-9.14),
         'korean':('Seoul',37.57,126.98),'dane':('Copenhagen',55.68,12.57),
         'Russia':('Moscow',55.75,37.62)}

def band(lat):
    lo=[37,39,41,51.75,53.2,54.4,55.9]
    if lat<lo[0]: return 0
    for i in range(len(lo)-1):
        if lo[i]<=lat<lo[i+1]: return i+1
    return 7

rows=list(csv.DictReader(open(SRC,encoding='utf-8')))
out=[]; ok=0; R=6371.0
for r in rows:
    nm=r['나라']
    if nm in CAPITAL: ref,la,lo=CAPITAL[nm]; src='수도'
    else: la,lo=G[nm]; ref='국가중심'; src='중심'
    g=int(r['g(위도밴드)']); pred=band(la)
    match = (pred==g)
    ok += match
    # 지구중심 직교좌표 (km)
    phi=math.radians(la); lam=math.radians(lo)
    X=R*math.cos(phi)*math.cos(lam); Y=R*math.cos(phi)*math.sin(lam); Z=R*math.sin(phi)
    # 시간 -> 자전 위상
    hh,mm=r['시간'].split(':'); minutes=int(hh)*60+int(mm)
    phase=round(minutes/1440*360,2)
    out.append({
      '슬롯':r['슬롯'],'나라':nm,'기준점':ref,'기준점출처':src,
      '위도':la,'경도':lo,'자전위상deg':phase,'시간':r['시간'],
      'g(원본)':g,'g(위도역산)':pred,'g일치':int(match),
      'X_km':round(X,1),'Y_km':round(Y,1),'Z_km':round(Z,1),
      '격자x_h':int(r['h']),'격자y_m':int(r['m']),'격자z_g':g,'스핀c':int(r['c']),
      'K10':int(r['K10']),'K22':int(r['K22']),
    })
cols=list(out[0].keys())
with open('/home/user/current-chat/k22/K22_XYZ_128.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=cols); w.writeheader(); w.writerows(out)
print('행',len(out),'| g 위도역산 일치',f'{ok}/128')
# 유일성 검사
import collections
for k in [('격자x_h','격자y_m','격자z_g','스핀c'),('격자x_h','격자y_m','격자z_g'),('X_km','Y_km','Z_km')]:
    c=collections.Counter(tuple(o[x] for x in k) for o in out)
    print(k,'고유점',len(c),'최대중복',max(c.values()))
