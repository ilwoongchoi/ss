# -*- coding: utf-8 -*-
"""K22 문서가 주장하는 수치를 표에서 다시 계산해 대조한다. 불일치만 보고.
산출: K22_CLAIM_CHECK.md
"""
import csv, collections, re

rows=list(csv.DictReader(open('K22_MASTER_FULL_128.csv',encoding='utf-8')))
H=list(rows[0].keys())
ok, bad = [], []
def chk(name, got, want):
    (ok if got==want else bad).append((name, got, want))

chk('행 수', len(rows), 128)
chk('열 수', len(H), 61)
chk('슬롯 1..128 유일', sorted(int(r['슬롯']) for r in rows)==list(range(1,129)), True)
chk('K22 유일', len({r['K22'] for r in rows}), 128)
chk('원소 유일', len({r['원소'] for r in rows}), 128)
chk('암석 유일', len({r['암석'] for r in rows}), 128)
chk('토양 유일', len({r['토양(L4)'] for r in rows}), 128)
chk('나라 유일', len({r['나라'] for r in rows}), 128)
chk('시간 유일', len({r['시간'] for r in rows}), 120)
chk('시간×랩 유일', len({(r['시간'],r['랩']) for r in rows}), 128)

v=collections.Counter(r['벡터구분'] for r in rows)
chk('15벡터 행', v['15벡터'], 109); chk('비벡터 행', v['비벡터'], 19)
fam=collections.Counter(r['벡터계열'] for r in rows if r['벡터구분']=='15벡터')
chk('계열 R1b', fam['R1b'], 32); chk('계열 R1a-I1', fam['R1a-I1'], 27)
chk('계열 J1-J2', fam['J1-J2'], 39); chk('계열 E1b1b-G2a', fam['E1b1b-G2a'], 11)
chk('벡터그룹 15', len({r['벡터그룹'] for r in rows if r['벡터구분']=='15벡터'}), 15)
nv=collections.Counter(r['벡터태그'].strip().lower() for r in rows if r['벡터구분']=='비벡터')
chk('비벡터 women', nv['women']+nv['woman'], 8)
chk('비벡터 subsaharan', nv['subsaharan'], 4)
chk('비벡터 sucrose', nv['sucrose'], 4)
chk('비벡터 redhead', nv['redhead'], 1)
chk('비벡터 빈칸', nv[''], 2)

car=collections.Counter(r['캐리어(b5-b7)'].split('→')[-1].strip() for r in rows)
chk('캐리어 8종', len(car), 8); chk('캐리어 각 16', sorted(car.values()), [16]*8)
w=collections.Counter(r['w성별'].strip() for r in rows)
chk('w성별 Z0', w['Z0'], 120); chk('w성별 W+', w['W+'], 4); chk('w성별 W-', w['W-'], 4)
chk('과거 행', sum(1 for r in rows if '과거' in r['과거/현재']), 16)
chk('self-deceit yes', sum(1 for r in rows if r['self-deceit'].strip().lower()=='yes'), 2)

g=collections.Counter(int(r['g(위도밴드)']) for r in rows)
chk('g분포', [g[i] for i in range(8)], [80,5,5,21,3,2,3,9])

# K22 산술 = 4096*K10 + 512*g + 16*h + 2*m + c
arith=sum(1 for r in rows if 4096*int(r['K10'])+512*int(r['g(위도밴드)'])+16*int(r['h'])+2*int(r['m'])+int(r['c'])==int(r['K22']))
chk('K22 산술 128/128', arith, 128)

# 입자 축: 입자(L1) + 폐기입자 합쳐 유일
part=[(r['폐기입자'].strip() or r['입자(L1)'].strip()) for r in rows]
chk('입자축 유일', len(set(part)), 128)

# 낙하선 5정류장 시간 단조 + 엔진 벡터 조인
def mins(t):
    hh,mm=t.split(':'); return int(hh)*60+int(mm)
stops=[(int(r['슬롯']),r) for r in rows if re.match(r'낙하선 [1-5]/5',r['낙하선'].strip())]
stops.sort(key=lambda x:int(x[1]['낙하선'].split()[1].split('/')[0]))
seq=[mins(r['시간']) for _,r in stops]
unwrap=[]; day=0; prev=None
for m in seq:
    if prev is not None and m<prev: day+=1
    unwrap.append(m+1440*day); prev=m
chk('낙하선 정류장 수', len(stops), 5)
chk('낙하선 시간 단조', unwrap==sorted(unwrap), True)
chk('낙하선 종점=29', stops[-1][0] if stops else None, 29)
by_slot={int(r['슬롯']):r for r in rows}
chk('3/5 차드 벡터=두바이 엔진 벡터', by_slot[126]['벡터그룹']==by_slot[49]['벡터그룹'], True)
chk('5/5 마다가스카르 벡터=이라크 엔진 벡터', by_slot[29]['벡터그룹']==by_slot[43]['벡터그룹'], True)

# XYZ 유일
xyz=list(csv.DictReader(open('K22_XYZ_128.csv',encoding='utf-8')))
xyzH=list(xyz[0].keys())
zcols=[k for k in xyzH if k.strip().lower() in ('x','y','z','x_km','y_km','z_km')]
if len(zcols)!=3: raise SystemExit('XYZ 좌표 열 인식 실패: %s'%xyzH)
keys=[tuple(round(float(x[k]),3) for k in zcols) for x in xyz]
chk('XYZ 행', len(xyz), 128); chk('XYZ 유일', len(set(keys)), 128)
chk('g=위도역산 128/128', sum(1 for x in xyz if x['g일치'].strip() in ('O','o','Y','y','True','1','○')), 128)

# 앵커 ↔ 마스터 22비트 필드 (앵커는 5비트·3비트 이진 표기, 마스터는 10진)
anc=list(csv.DictReader(open('K22_22BIT_ANCHOR.csv',encoding='utf-8')))
ms={r['슬롯']:r for r in rows}
def b(x,w):
    x=x.strip()
    return int(x,2) if x and set(x)<=set('01') and len(x)==w else None
pairs=[('K22(10진수)',lambda v:int(float(v)),'K22',lambda v:int(float(v))),
       ('g(위도체제)',lambda v:int(float(v)),'g(위도밴드)',lambda v:int(float(v))),
       ('b14-18',lambda v:b(v,5),'h',lambda v:int(float(v))),
       ('b19-21',lambda v:b(v,3),'m',lambda v:int(float(v))),
       ('b22지각',lambda v:int(float(v)),'c',lambda v:int(float(v)))]
same=0; blank=0; diff=[]
for r in anc:
    for ka,fa,km,fm in pairs:
        if r[ka].strip()=='' : blank+=1; continue
        if fa(r[ka])==fm(ms[r['슬롯']][km]): same+=1
        else: diff.append((r['슬롯'],ka,r[ka].strip(),ms[r['슬롯']][km].strip()))
chk('앵커 22비트 필드 일치(공백 제외)', same, len(anc)*5-blank)
chk('앵커 공백 셀', blank, 45)
chk('앵커 불일치 셀', len(diff), 0)
# 축 라우팅·코드북
chk('MBTI키 유일', len({r['MBTI×혈액형×성별'] for r in rows}), 128)
chk('회로노드 유일', len({r['회로노드'] for r in rows}), 128)
h2l=collections.defaultdict(set); l2h=collections.defaultdict(set)
m2l=collections.defaultdict(set); l2m=collections.defaultdict(set)
for r in rows:
    h2l[r['h']].add(r['부계하플로'].strip()); l2h[r['부계하플로'].strip()].add(r['h'])
    m2l[r['m']].add(r['모계mtDNA'].strip()); l2m[r['모계mtDNA'].strip()].add(r['m'])
chk('부계 h 사용 코드', len(h2l), 28)
chk('부계 h↔라벨 1:1', all(len(v)==1 for v in h2l.values()) and all(len(v)==1 for v in l2h.values()), True)
chk('모계 m 코드', len(m2l), 8)
chk('모계 m↔라벨 1:1', all(len(v)==1 for v in m2l.values()) and all(len(v)==1 for v in l2m.values()), True)
axes=[len({(r['시간'],r['랩']) for r in rows}), len({r['원소'] for r in rows}), len(set(part)),
      len({r['MBTI×혈액형×성별'] for r in rows}), len({r['회로노드'] for r in rows}), len({r['K22'] for r in rows})]
chk('6축 라우팅 768/768(폐기입자 축)', sum(axes), 6*128)
chk('입자(L1) 단사 아님(119)', len({r['입자(L1)'] for r in rows}), 119)
_ov=[r['슬롯'] for r in rows if abs(float(r['g(위도밴드)'] or -1))>=0]
_g532=[r['g(위도밴드)'].strip() for r in rows if r['나라'].strip()=='ireland']
chk('g=5 표본(아일랜드 53.2+)', _g532, ['5'])
clean=lambda n: re.sub(r'\s*\([^)]*\)\s*$','',n).strip()
soils={clean(r['토양(L4)']) for r in rows}
chk('토양 이름 유일(주석 제거)', len(soils), 128)
chk('주석 붙은 토양 셀', sum(1 for r in rows if clean(r['토양(L4)'])!=r['토양(L4)'].strip()), 10)
chk('토양 기본졸 종류', len({s.split()[-1] for s in soils}), 34)
# filled 원장 ↔ 마스터
fl=list(csv.DictReader(open('K22-master-128-filled.csv',encoding='utf-8-sig')))
def bb(x,w):
    x=x.strip(); return int(x,2) if x and set(x)<=set('01') and len(x)==w else None
fp=[('K22(10진수)',int,'K22',int),('g(위도체제)',int,'g(위도밴드)',int),
    ('b14-18',lambda v:bb(v,5),'h',int),('b19-21',lambda v:bb(v,3),'m',int),('b22지각',int,'c',int)]
fsame=sum(1 for r in fl for ka,fa,km,fm in fp if fa(r[ka].strip())==fm(ms[r['슬롯']][km].strip()))
chk('filled원장↔마스터 640/640', fsame, 640)
# 특수 10행 원소 자리표시자
ph=[r for r in rows if r['입자(L1)'].strip()=='원문 PDF에 별도 매핑 없음']
chk('입자 플레이스홀더 행', len(ph), 10)
chk('그 10행 원소도 자리표시자', sum(1 for r in ph if 'placeholder' in r['원소'] or r['원소'].split('_')[-1].isdigit()), 10)
chk('슬롯51 원소', by_slot[51]['원소'], 'Ca(20)')
# 원소 축: Z 1..118 전부 한 번씩
Zs=[]
for r in rows:
    m=re.match(r'[A-Za-z_0-9 ]+\((\d+)\)', r['원소'].strip())
    Zs.append(int(m.group(1)) if m else None)
chk('원소 실값 행', sum(1 for z in Zs if z), 118)
chk('원소 Z 전부 고유', len({z for z in Zs if z}), 118)
chk('원소 Z 범위 1-118', (min(z for z in Zs if z), max(z for z in Zs if z)), (1, 118))
# 미국 행
ame=[r for r in rows if r['나라'].strip().lower()=='america']
chk('america 행 수', len(ame), 1)
chk('america 슬롯', ame[0]['슬롯'], '41')
chk('america 원소·시간', (ame[0]['원소'], ame[0]['시간']), ('Fe(26)', '07:30'))
chk('america L2', ame[0]['음식생화학분자(L2)'].strip().upper(), 'SODIUM DIPHOSPHATE')
leb=[r for r in rows if r['벡터그룹']=='lebanon']
chk('lebanon 그룹 과거 행', [r['슬롯'] for r in leb if '과거' in r['과거/현재']], ['41'])
# 폐기입자 축 전수 확인
chk('원소 열 고유 문자열', len({r['원소'].strip() for r in rows}), 128)
_bl={}
for r in rows:
    mm=re.match(r'[A-Za-z_0-9 ]+×([ABO]+)×([MF])', r['MBTI×혈액형×성별'].strip())
    if mm: _bl[mm.group(1)+mm.group(2)]=_bl.get(mm.group(1)+mm.group(2),0)+1
chk('혈액×성별 조합 균등', sorted(_bl.values()), [16]*8)
chk('폐기입자 고유', len({r['폐기입자'].strip() for r in rows}), 128)
chk('입자(L1) 고유', len({r['입자(L1)'].strip() for r in rows}), 119)
chk('빈칸 총수', sum(1 for r in rows for v in r.values() if not str(v).strip()), 581)
chk('폐기입자 공란', sum(1 for r in rows if not r['폐기입자'].strip()), 0)
chk('폐기역할 공란', sum(1 for r in rows if not r['폐기역할'].strip()), 0)
def sl(n): return [r for r in rows if r['슬롯']==str(n)][0]
chk('america 폐기입자', sl(41)['폐기입자'], 'anticharm quark')
chk('australia(124) 폐기입자', sl(124)['폐기입자'], 'higgsino')
chk('폐기입자↔L2 중복', [r['슬롯'] for r in rows if r['폐기입자'].strip() and any(r['폐기입자'].strip().lower() in o['음식생화학분자(L2)'].strip().lower() for o in rows if o is not r)], [])

# §25: 원소 축 독립성 — 슬롯 순서와 Z 상관, 원소 블록과 비트 축 상호정보량
import math as _math, collections as _coll
_pairs=[]
for r in rows:
    mm=re.match(r'[A-Za-z]+\((\d+)\)', r['원소'].strip())
    if mm: _pairs.append((int(r['슬롯']), int(mm.group(1))))
def _rank(v):
    s=sorted(range(len(v)), key=lambda i: v[i]); rk=[0]*len(v)
    for pos,i in enumerate(s): rk[i]=pos+1
    return rk
_xs=[a for a,_ in _pairs]; _ys=[b for _,b in _pairs]; _n=len(_xs)
_rx,_ry=_rank(_xs),_rank(_ys); _mx=sum(_rx)/_n; _my=sum(_ry)/_n
_sp=(sum((a-_mx)*(b-_my) for a,b in zip(_rx,_ry))/( _math.sqrt(sum((a-_mx)**2 for a in _rx))*_math.sqrt(sum((b-_my)**2 for b in _ry)) ))
chk('슬롯-Z 스피어만(2자리)', round(_sp,2), 0.09)
def _block(z):
    if z in (1,2) or 3<=z<=4 or 11<=z<=12 or 19<=z<=20 or 37<=z<=38 or 55<=z<=56 or 87<=z<=88: return 's'
    if 5<=z<=10 or 13<=z<=18 or 31<=z<=36 or 49<=z<=54 or 81<=z<=86 or 113<=z<=118: return 'p'
    if 21<=z<=30 or 39<=z<=48 or 72<=z<=80 or 104<=z<=112: return 'd'
    return 'f'
_s2={int(r['슬롯']):r for r in rows}
_sub=[_s2[s] for s,_ in _pairs]; _az=[_block(z) for _,z in _pairs]
def _mi(a,b):
    N=len(a); pa=_coll.Counter(a); pb=_coll.Counter(b); pab=_coll.Counter(zip(a,b)); v=0.0
    for (x,y),cnt in pab.items(): v += cnt/N*_math.log2((cnt/N)/((pa[x]/N)*(pb[y]/N)))
    return v
chk('MI(원소블록,벡터그룹)(3자리)', round(_mi(_az,[r['벡터그룹'].strip() for r in _sub]),3), 0.385)
chk('MI(원소블록,과거/현재)(3자리)', round(_mi(_az,[r['과거/현재'].strip() for r in _sub]),3), 0.012)
# --- 원소 기하층(K22_ELEMENT_GEOM.csv) 대조: 블록 정의를 두 관례로 모두 검증 ---
import os
if os.path.exists('K22_ELEMENT_GEOM.csv'):
    _g=list(csv.DictReader(open('K22_ELEMENT_GEOM.csv',encoding='utf-8')))
    _gz={int(r['Z']):r for r in _g}
    chk('기하 원소 행', len(_g), 118)
    chk('기하 Z 전집합', sorted(int(r['Z']) for r in _g)==list(range(1,119)), True)
    _cb=collections.Counter(r['block'] for r in _g)
    chk('Madelung 블록 s', _cb['s'], 14); chk('Madelung 블록 p', _cb['p'], 36)
    chk('Madelung 블록 d', _cb['d'], 40); chk('Madelung 블록 f', _cb['f'], 28)
    chk('Madelung Lu=d', _gz[71]['block'], 'd'); chk('Madelung Lr=d', _gz[103]['block'], 'd')
    chk('Fe 배치', _gz[26]['config'], '1s2 2s2 2p6 3s2 3p6 4s2 3d6')
    chk('Fe 주기/족', (_gz[26]['period'], _gz[26]['group']), ('4', '8'))
    chk('U 배치', _gz[92]['config'], '1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d10 5p6 6s2 4f14 5d10 6p6 7s2 5f4')
    chk('Og 블록/주기/족', (_gz[118]['block'], _gz[118]['period'], _gz[118]['group']), ('p', '7', '18'))
    chk('기하 블록=표 원소 일치', all(_block(z)==_gz[z]['block'] for _,z in _pairs if z not in (71,103)), True)
    chk('기하 블록 불일치 원소', sorted(z for _,z in _pairs if _block(z)!=_gz[z]['block']), [71,103])
    _am=[_gz[z]['block'] for _,z in _pairs]
    chk('MI(Madelung블록,벡터그룹)(3자리)', round(_mi(_am,[r['벡터그룹'].strip() for r in _sub]),3), 0.374)
    chk('MI(Madelung블록,과거/현재)(3자리)', round(_mi(_am,[r['과거/현재'].strip() for r in _sub]),3), 0.009)

_gl=[r for r in rows if 'gleysol' in r['토양(L4)'].lower()]
chk('Gleysol 행', len(_gl), 6)
chk('Gleysol 벡터그룹 종류', len({r['벡터그룹'].strip() for r in _gl}), 5)
chk('CoQ_연계 기입 행', sum(1 for r in rows if r['CoQ_연계'].strip()), 24)

# --- 색 대수(§27) 대조: 무색 입자에 색을 주지 않았는지 포함 ---
import os, colorsys, math
if os.path.exists('K22_COLOR_PALETTE.csv') and os.path.exists('K22_COLOR_PATH.csv'):
    _pal=list(csv.DictReader(open('K22_COLOR_PALETTE.csv',encoding='utf-8')))
    _path=list(csv.DictReader(open('K22_COLOR_PATH.csv',encoding='utf-8')))
    chk('색 팔레트 행', len(_pal), 13)
    chk('색 채움(기억종류) 수', sum(1 for r in _pal if r['구분']=='채움/기억종류'), 5)
    chk('색 테두리(입자) 수', sum(1 for r in _pal if r['구분']=='테두리/입자'), 8)
    chk('색 경로 단계', len(_path), 12)
    def _sat(h):
        r,g,b=(int(h[i:i+2],16)/255 for i in (1,3,5))
        return colorsys.rgb_to_hsv(r,g,b)[1]
    _gray=[r for r in _pal if r['구분']=='테두리/입자' and 'nm' not in r['정의']]
    chk('무색 입자 채도<0.15 (거짓 색 없음)', all(_sat(r['hex'])<0.15 for r in _gray), True)
    _spec=[r for r in _pal if 'nm' in r['정의']]
    chk('파장 입자 채도>0.5', all(_sat(r['hex'])>0.5 for r in _spec), True)
    chk('경로 ΔE 열', [r['dE_직전'] for r in _path[1:4]], ['0.0','24.0','0.0'])
    chk('경로 마지막 단계', _path[-1]['이름'], 'T 정션 분기(반격 L/R)')
    chk('W분기 재합성 채도(수식)', round(math.hypot(0.2+0.2*math.cos(math.pi),0.2*math.sin(math.pi))/2,4), 0.0)


# --- 지각 채널 대장(§28) 대조 ---
if os.path.exists('K22_APPEARANCE_CHANNELS.csv') and os.path.exists('K22_APPEARANCE_FOLD.csv'):
    _ap=list(csv.DictReader(open('K22_APPEARANCE_CHANNELS.csv',encoding='utf-8')))
    _fo=list(csv.DictReader(open('K22_APPEARANCE_FOLD.csv',encoding='utf-8')))
    chk('지각 채널 개체', len(_ap), 15)
    chk('개체별 소유채널 고유', len({r['소유채널'] for r in _ap}), 15)
    chk('독립축 수', len(_fo), 6)
    chk('접힌 이름 총수', sum(int(r['묶이는 이름 수']) for r in _fo), 19)
    chk('Y축 묶임 수', int([r for r in _fo if r['독립축'].startswith('Y')][0]['묶이는 이름 수']), 9)
    _g=[r for r in _ap if r['그레이스케일']=='예']
    chk('그레이스케일 개체', len(_g), 2)
    _d={r['이름']:r for r in _ap}
    chk('lghq/오메가 둘 다 명도>=0.95', all(float(_d[k]['명도V'])>=0.95 for k in ('lghq','오메가바리온')), True)
    chk('lghq/오메가 휘도차<0.06', abs(float(_d['lghq']['휘도Y'])-float(_d['오메가바리온']['휘도Y']))<0.06, True)
    chk('명도=1-암도', all(abs(float(r['명도V'])+float(r['암도K'])-1)<1e-9 for r in _ap), True)

print('통과 %d / 전체 %d'%(len(ok), len(ok)+len(bad)))
for b in bad: print('  불일치:',b)
lines=['# K22 문서 주장 수치 재계산 대조','',f'검증 {len(ok)+len(bad)}항목, 통과 {len(ok)}, 불일치 {len(bad)}.','','| 항목 | 재계산 | 문서/기대 | 판정 |','|---|---|---|---|']
lines+=[f'| {n} | {gv} | {wv} | {"통과" if (n,gv,wv) in ok else "**불일치**"} |' for n,gv,wv in ok+bad]
open('K22_CLAIM_CHECK.md','w',encoding='utf-8').write('\n'.join(lines)+'\n')
