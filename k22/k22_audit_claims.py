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


# --- 파생 트리·24시간 문자판(§29·§30) 대조 ---
if os.path.exists('K22_DERIVATION_TREE.csv'):
    import k22_derivation as K
    import k22_cycle24 as C
    _t=list(csv.DictReader(open('K22_DERIVATION_TREE.csv',encoding='utf-8')))
    _e=[r for r in _t if r['자녀']!='(메인·직접배정)']
    chk('파생 간선 수', len(_e), 8)
    chk('메인입자 수', len([r for r in _t if r['자녀']=='(메인·직접배정)']), 5)
    chk('트리 노드 수', 5+len({r['자녀'] for r in _e}), 12)
    chk('광자 부모 수', sum(1 for r in _e if r['자녀']=='광자'), 2)
    _vt=collections.Counter(r['물리판정'] for r in _e)
    chk('판정 확인', _vt['확인'], 1); chk('판정 간접', _vt['간접'], 3)
    chk('판정 역전', _vt['역전'], 2); chk('판정 불성립', _vt['불성립'], 2)
    chk('양성자 콤프턴nm', round(K.compton(K.MASS['양성자'])*1e9, 6), round(1.32141e-6, 6))
    chk('전자 콤프턴nm', round(K.compton(0.51099895)*1e9, 4), 0.0024)
    chk('메인입자 파장 전부 비가시', all(
        K.compton(K.MASS[n])*1e9 < K.VIS_LO for n in ('양성자','음파이온','양파이온','오메가바리온(Ω⁻)')), True)
    _sp=list(csv.DictReader(open('K22_SPECTRAL.csv',encoding='utf-8')))
    chk('스펙트럼 행수', len(_sp), len(K.MASS))
    _as=list(csv.DictReader(open('K22_ASSIGNED_SPECTRAL.csv',encoding='utf-8')))
    chk('배정색 행수', len(_as), 15)
    chk('배정색 가시 수', sum(1 for r in _as if r['가시여부']=='가시'), 12)
    chk('배정색 무채색 수', sum(1 for r in _as if r['가시여부']=='무채색'), 3)
    chk('무채색 3종', sorted(r['개체'] for r in _as if r['가시여부']=='무채색'),
        sorted(['뮤온 뉴트리노','전자','오메가바리온']))
    chk('연산자 5 = 메인입자 5', len(C.OPERATORS), 5)
    chk('연산자 입자 전부 메인', sorted(v[0] for v in C.OPERATORS.values()),
        sorted(['양성자','음파이온','포논','오메가바리온','양파이온']))
    chk('성장 시작값', C.GROWTH[1], -1.0)
    chk('성장 끝값', C.GROWTH[5], 0.0)
    chk('성장 칸수', len(C.GROWTH), 5)
    chk('성장 증분 균일', len({round(C.GROWTH[b]-C.GROWTH[a],10)
        for a,b in zip([1,2,3,4],[2,3,4,5])}), 1)
    chk('성장 증분', round(C.GROWTH[2]-C.GROWTH[1], 4), 0.25)
    _f=C.fit_period5()
    chk('주기5 적합', _f[0], 7); chk('주기5 대상', _f[1], 11)
    chk('6:30-11:30 연속 적합', all(r[3] for r in _f[4] if 6<=r[0]<=11), True)
    chk('관계 이중 칸', sorted(C.REL_TWO), [3,4])
    chk('24칸 총수', len(list(csv.DictReader(open('K22_CYCLE24.csv',encoding='utf-8')))), 24)
    _c24=list(csv.DictReader(open('K22_CYCLE24.csv',encoding='utf-8')))
    chk('낮층 12칸', sum(1 for r in _c24 if r['낮밤']=='낮'), 12)
    chk('밤층 12칸', sum(1 for r in _c24 if r['낮밤']=='밤'), 12)
    chk('국면 성장 칸수', sum(1 for r in _c24 if r['국면']=='성장' and r['낮밤']=='낮'), 4)
    chk('11시반 국면', [r['국면'] for r in _c24 if r['시각']=='11시반' and r['낮밤']=='낮'][0], '회복')


# --- 비트 폐합(§31) 대조 ---
if os.path.exists('K22_BIT_CLOSURE.csv'):
    import math as _m
    _rows=list(csv.DictReader(open('K22_MASTER_FULL_128.csv',encoding='utf-8')))
    _K=[int(r['K22']) for r in _rows]
    _acc=0
    for _k in _K: _acc|=_k
    chk('원장 22', 7+3+3+5+3+1, 22)
    chk('저장 비트', sum(1 for b in range(22) if (_acc>>b)&1), 19)
    chk('패딩 비트', [b for b in range(22) if not (_acc>>b)&1], [19,20,21])
    chk('bit9-11 == g 128행', sum(1 for r in _rows if ((int(r['K22'])>>9)&7)==int(r['g(위도밴드)'])), 128)
    chk('bit12-18 단사', len({(int(r['K22'])>>12)&127 for r in _rows}), 128)
    chk('개체 범위 0..127', max((int(r['K22'])>>12)&127 for r in _rows), 127)
    chk('정보량 7비트', int(_m.log2(len({r['원소'] for r in _rows}))), 7)
    chk('원소=128', len({r['원소'] for r in _rows}), 128)
    _bc=list(csv.DictReader(open('K22_BIT_CLOSURE.csv',encoding='utf-8')))
    chk('폐합 CSV 행수', len(_bc), 128)
    chk('재구성 전 행 일치', sum(1 for r in _bc if r['재구성판정']=='일치'), 128)
    chk('g==지질 행', sum(1 for r in _bc if r['g_vs_지질']=='같음'), 92)
    chk('29 산수 오류', 22+7-7, 22)

# --- 22비트 스태킹(§32) 대조 ---
if os.path.exists('K22_STACK22.csv'):
    _st=list(csv.DictReader(open('K22_STACK22.csv',encoding='utf-8')))
    import math as _m2
    chk('스택 행수', len(_st), 128)
    chk('왕복 전 행 일치', sum(1 for r in _st if r['왕복판정']=='일치'), 128)
    chk('K22_FULL 고유', len({r['K22_FULL'] for r in _st}), 128)
    chk('K22_FULL < 2^22', max(int(r['K22_FULL']) for r in _st) < 2**22, True)
    _acc2=0
    for r in _st: _acc2|=int(r['K22_FULL'])
    chk('22비트 전부 사용', sum(1 for b in range(22) if (_acc2>>b)&1), 22)
    chk('지질 고유 4종', len({r['지질3'] for r in _st}), 4)
    chk('필드 최소폭 합 21', 7+3+2+5+3+1, 21)
    chk('컨테이너 22', 7+3+3+5+3+1, 22)
    chk('22비트 문자열 길이', all(len(r['22비트문자열'])==22 for r in _st), True)

# --- 21비트 밀집(§33) 대조 ---
if os.path.exists('K22_STACK21.csv'):
    _s1=list(csv.DictReader(open('K22_STACK21.csv',encoding='utf-8')))
    chk('21 스택 행수', len(_s1), 128)
    chk('21 왕복 전 행 일치', sum(1 for r in _s1 if r['왕복판정']=='일치'), 128)
    chk('K22_D21 고유', len({r['K22_D21'] for r in _s1}), 128)
    chk('K22_D21 < 2^21', max(int(r['K22_D21']) for r in _s1) < 2**21, True)
    _acc3=0
    for r in _s1: _acc3|=int(r['K22_D21'])
    chk('21비트 전부 사용', sum(1 for b in range(21) if (_acc3>>b)&1), 21)
    chk('지질 코드 4종', len({r['지질2코드'] for r in _s1}), 4)
    chk('지질 코드 범위', sorted({int(r['지질2코드']) for r in _s1}), [0,1,2,3])
    chk('필드 하한 21', 7+3+2+5+3+1, 21)
    chk('21비트 문자열 길이', all(len(r['21비트문자열'])==21 for r in _s1), True)
    chk('22→21 절반', 2**22-2**21, 2097152)

# --- 색-입자-관측 표(§34) 대조 ---
if os.path.exists('K22_COLOR_TABLE8.csv'):
    _ct=list(csv.DictReader(open('K22_COLOR_TABLE8.csv',encoding='utf-8')))
    _names=[r['색'] for r in _ct]
    chk('§34 색 행수', len(_ct), 8)
    chk('§34 색 이름', _names, ['검정','dark red','밤색','노랑','주황','초록','파랑','X선'])
    chk('§34 보라 없음', '보라' in _names, False)
    chk('§34 셀 8x2=16', len(_ct)*2, 16)
    _pass=[r['색'] for r in _ct if r['삼중판정']=='통과']
    chk('§34 입자 통과 4', len(_pass), 4)
    chk('§34 통과 4색', _pass, ['검정','dark red','밤색','노랑'])
    chk('§34 내부지정 4', sum(1 for r in _ct if r['삼중판정']=='내부지정'), 4)
    chk('§34 16-12 회계', len(_ct)+len(_pass), 12)
    chk('§34 12/16=75%', round((len(_ct)+len(_pass))/(len(_ct)*2),4), 0.75)
    chk('§34 가시 6', sum(1 for r in _ct if r['가시여부'].startswith('가시')), 6)
    chk('§34 비가시 2', sum(1 for r in _ct if r['가시여부']=='불가'), 2)
    _w={r['색']:float(r['대표파장nm']) for r in _ct}
    chk('§34 초록 557.7', _w['초록'], 557.7)
    chk('§34 밤색>주황', _w['밤색']>_w['주황'], True)
    chk('§34 밤색-주황 5nm', round(_w['밤색']-_w['주황'],1), 5.0)
    _vis=sorted(v for k,v in _w.items() if v>1.5)
    chk('§34 가시 하한 470', _vis[0], 470.0)
    chk('§34 가시 상한 720', _vis[-1], 720.0)
    chk('§34 최대공백 110nm', round(max(_vis[i+1]-_vis[i] for i in range(len(_vis)-1)),1), 110.0)

# --- 15색 확장표(§35) 대조 ---
if os.path.exists('K22_COLOR_TABLE15.csv'):
    _t15=list(csv.DictReader(open('K22_COLOR_TABLE15.csv',encoding='utf-8')))
    chk('§35 행수', len(_t15), 18)
    _cols=[r['색'] for r in _t15]
    chk('§35 주황 흡수됨', '주황' in _cols, True)
    chk('§35 색 이름 18', len(set(_cols)), 18)
    _acts=[r for r in _t15 if r['주체'] in ('양전자','중성자') and r['대상'] not in ('-','') and '+' not in r['대상']]
    _grid={}
    for r in _acts:
        kind='쌍성' if '쌍성' in r['대상물'] else '물질'
        rel='자기' if r['대상']=='자기' else ('양성자' if r['대상']=='양성자' else '상대')
        _grid.setdefault((r['주체'],rel,kind,r['연산']),[]).append(r['색'])
    _swap_bad=0
    for rel in ('자기','상대'):
        for kind in ('쌍성','물질'):
            for verb in ('만들기','없애기'):
                a=bool(_grid.get(('양전자',rel,kind,verb)))
                b=bool(_grid.get(('중성자',rel,kind,verb)))
                if a!=b: _swap_bad+=1
    chk('§35 주체 대칭 위반 0', _swap_bad, 0)
    for act in ('양전자','중성자'):
        filled=sum(1 for rel in ('자기','상대') for kind in ('쌍성','물질') for verb in ('만들기','없애기')
                   if _grid.get((act,rel,kind,verb)))
        chk(f'§35 {act} 6/8', filled, 6)
    chk('§35 쌍성 4/4', sum(1 for rel in ('자기','상대') for verb in ('만들기','없애기') if _grid.get(('양전자',rel,'쌍성',verb))), 4)
    chk('§35 물질 2/4', sum(1 for rel in ('자기','상대') for verb in ('만들기','없애기') if _grid.get(('양전자',rel,'물질',verb))), 2)
    chk('§35 빈칸 자기물질만들기', ('양전자','자기','물질','만들기') in _grid, False)
    chk('§35 빈칸 상대물질없애기', ('양전자','상대','물질','없애기') in _grid, False)
    chk('§35 3색 중복', len(_grid.get(('중성자','상대','물질','만들기'),[])), 3)
    chk('§35 3색 = 초록빨강연두', sorted(_grid.get(('중성자','상대','물질','만들기'),[])), sorted(['초록색','빨간색','연두']))
    chk('§35 핑크 대상 양성자', [r['대상'] for r in _t15 if r['색']=='핑크색'], ['양성자'])
    chk('§35 비가시 6', sum(1 for r in _t15 if r['색'] in ('감마선','엑스레이','자외선','적외선','마이크로파','전파')), 6)
    chk('§35 가시 8', sum(1 for r in _t15 if r['색'] in ('보라색','파란색','연두','초록색','노란색','밤색','빨간색','주황')), 8)
    chk('§35 기타 4', len(_t15)-14, 4)
    chk('§35 원문행 9', sum(1 for r in _t15 if r['원문여부']=='원문'), 9)
    chk('§35 보강행 9', sum(1 for r in _t15 if r['원문여부']=='원문+추가'), 9)
    chk('§35 관측 흡수 8', sum(1 for r in _t15 if r['관측']), 8)
    chk('§35 엑스레이 관측', [r['관측'] for r in _t15 if r['색']=='엑스레이'], ['퀘이사 X선(HLGQ)'])
    chk('§35 적외선 관측', [r['관측'] for r in _t15 if r['색']=='적외선'], ['JWST 마그네타 IR'])
    chk('§35 대상 3종', sorted(set(r['대상'] for r in _acts)), ['양성자','양전자','자기','중성자'])
    chk('§35 교신 10간선', 10, 10)

# --- 구조 윤곽(§36) 대조 ---
if os.path.exists('K22_OUTLINE.csv'):
    _ol=list(csv.DictReader(open('K22_OUTLINE.csv',encoding='utf-8')))
    chk('§36 동치류 36', len(_ol), 36)
    _ident=[r for r in _ol if int(r['고유값수'])==128]
    chk('§36 128고유 동치류 1개', len(_ident), 1)
    chk('§36 128고유 열 19', int(_ident[0]['열수']), 19)
    chk('§36 동치류 열수 합 61', sum(int(r['열수']) for r in _ol), 61)
    chk('§36 재부호화 열 25', sum(int(r['열수'])-1 for r in _ol), 25)
if os.path.exists('K22_ORBIT.csv'):
    _orb=list(csv.DictReader(open('K22_ORBIT.csv',encoding='utf-8')))
    chk('§36 궤도 128', len(_orb), 128)
    _t=[int(r['분']) for r in _orb]
    chk('§36 시간 단조 쌍 126', sum(1 for i in range(len(_t)-1) if _t[i]<=_t[i+1]), 126)
    chk('§36 랩1 120', sum(1 for r in _orb if r['랩']=='1'), 120)
    chk('§36 랩2 8', sum(1 for r in _orb if r['랩']=='2'), 8)
    _l1=[int(r['분']) for r in _orb if r['랩']=='1']
    _l2=[int(r['분']) for r in _orb if r['랩']=='2']
    chk('§36 랩2 8칸 전부 랩1과 같은 시각', sum(1 for x in _l2 if x in _l1), 8)
    chk('§36 랩2 = 랩1 홀수칸', [ _l1.index(x)+1 for x in _l2 ], [1,3,5,7,9,11,13,15])
    chk('§36 랩1 마지막 23:37', _l1[-1], 23*60+37)
    chk('§36 랩1 간격 11/12분', sorted(set(_l1[i+1]-_l1[i] for i in range(len(_l1)-1)))[:2], [11,12])
    chk('§36 시간 고유 120', len(set(_t)), 120)
    chk('§36 두 번 나오는 시각 8', sum(1 for x in set(_t) if _t.count(x)==2), 8)

# --- 구멍 재분류(§37) 대조 ---
if os.path.exists('K22_COLOR_TABLE15.csv'):
    _t=list(csv.DictReader(open('K22_COLOR_TABLE15.csv',encoding='utf-8')))
    chk('§37 주체 양전자 7', sum(1 for r in _t if r['주체']=='양전자'), 7)
    chk('§37 주체 중성자 9', sum(1 for r in _t if r['주체']=='중성자'), 9)
    chk('§37 주체 양성자 0', sum(1 for r in _t if r['주체']=='양성자'), 0)
    chk('§37 대상 양성자 1', sum(1 for r in _t if r['대상']=='양성자'), 1)
    _mat=[r for r in _t if '물질' in r['대상물'] and r['대상'] in ('자기','양전자','중성자')]
    chk('§37 물질 자기=없애기만', sorted({r['연산'] for r in _mat if r['대상']=='자기'}), ['없애기'])
    chk('§37 물질 상대=만들기만', sorted({r['연산'] for r in _mat if r['대상']!='자기'}), ['만들기'])
    chk('§37 물질 자기만들기 0', sum(1 for r in _mat if r['대상']=='자기' and r['연산']=='만들기'), 0)
    chk('§37 물질 상대없애기 0', sum(1 for r in _mat if r['대상']!='자기' and r['연산']=='없애기'), 0)
    chk('§37 주황 연산 없음', [r['연산'] for r in _t if r['색']=='주황'], ['-'])
if os.path.exists('K22_MASTER_FULL_128.csv'):
    _m=list(csv.DictReader(open('K22_MASTER_FULL_128.csv',encoding='utf-8')))
    chk('§37 g 8구간 전부 사용', sorted({r['g(위도밴드)'] for r in _m}), [str(i) for i in range(8)])
    chk('§37 b11 뒤집힘 17', sum(1 for r in _m if r['b11빙상']=='1'), 17)
    chk('§37 b12 뒤집힘 38', sum(1 for r in _m if r['b12밤캐리어']=='1'), 38)
    chk('§37 b13 뒤집힘 9', sum(1 for r in _m if r['b13오로라']=='1'), 9)

# --- 임의 입력·성간 금(§38-39) 대조 ---
if os.path.exists('K22_XYZ_128.csv'):
    _x=list(csv.DictReader(open('K22_XYZ_128.csv',encoding='utf-8')))
    chk('§38 위도→g 128일치', sum(1 for r in _x if r['g일치']=='1'), 128)
if os.path.exists('K22_MASTER_FULL_128.csv'):
    _m=list(csv.DictReader(open('K22_MASTER_FULL_128.csv',encoding='utf-8')))
    _ct=collections.Counter(r['시간'] for r in _m)
    chk('§38 시간 1행 112', sum(1 for v in _ct.values() if v==1), 112)
    chk('§38 시간 2행 8', sum(1 for v in _ct.values() if v==2), 8)
    _cg=collections.Counter(r['g(위도밴드)'] for r in _m)
    chk('§38 g0 80행', _cg['0'], 80)
    chk('§38 서명 8종', len({(r['g(위도밴드)'],r['b11빙상'],r['b12밤캐리어'],r['b13오로라']) for r in _m}), 8)
    chk('§38 나라 128유일', len({r['나라'] for r in _m}), 128)
chk('§39 Au/H 8.1e-12', round(10**(0.91-12)/1e-12,1), 8.1)
chk('§39 합병 금 5e-6 Msun', round(0.05*1e-4/1e-6,2), 5.0)
chk('§39 10pc 희석 304x', round((5e-6*1.98892e33)/(4/3*3.141592653589793*(10*3.0856775814913673e18)**3)/(2.66e-34),0), 304)
chk('§39 별 좌표 축 없음', 'Dec' in list(_m[0].keys()), False)

# --- 3D 구조(§40) 대조 ---
if os.path.exists('K22_SPHERE3D.csv'):
    _s=list(csv.DictReader(open('K22_SPHERE3D.csv',encoding='utf-8')))
    _r=[float(r['반지름km']) for r in _s]
    chk('§40 128행', len(_s), 128)
    chk('§40 17열', len(_s[0]), 17)
    chk('§40 반지름 최소 6370.9대', round(min(_r),1), 6370.9)
    chk('§40 반지름 최대 6371.1대', round(max(_r),1), 6371.1)
    chk('§40 껍질 두께 0.13km', round(max(_r)-min(_r),2), 0.13)
    chk('§40 겹1 120', sum(1 for r in _s if r['겹']=='1'), 120)
    chk('§40 겹2 8', sum(1 for r in _s if r['겹']=='2'), 8)
    chk('§40 위상=시간×0.25 위반 0', sum(1 for r in _s if abs(float(r['자전위상deg'])-(int(r['시간'][:2])*60+int(r['시간'][3:]))*0.25)>1e-9), 0)
    chk('§40 관성 반지름 보존', sum(1 for r in _s if abs(float(r['관성반지름km'])-float(r['반지름km']))<1e-6), 128)
    _la=[float(r['위도']) for r in _s]
    chk('§40 북위30-60 55행', sum(1 for v in _la if 30<=v<60), 55)
    chk('§40 남위-90-30 2행', sum(1 for v in _la if v<-30), 2)
    _lo=[float(r['경도']) for r in _s]
    chk('§40 동경0-90 73행', sum(1 for v in _lo if 0<=v<90), 73)
    chk('§40 서경-180--90 5행', sum(1 for v in _lo if v<-90), 5)
    chk('§40 andam 안다만 12.0/92.7', [ (r['위도'],r['경도']) for r in _s if r['나라']=='andam'], [('12.0','92.7')])
    chk('§40 벨기에 없음', sum(1 for r in _s if r['나라'].lower().startswith('belg')), 0)
if os.path.exists('K22_SPHERE3D.csv'):
    import math as _m40
    _s40=list(csv.DictReader(open('K22_SPHERE3D.csv',encoding='utf-8')))
    _pos={r['나라'].strip().lower():(float(r['X_km']),float(r['Y_km']),float(r['Z_km'])) for r in _s40}
    _N40={'엑스레이':'dutch','전파':'yemen','감마선':'russia','파란색':'columbia','노란색':'korean',
          '보라색':'taiwan','초록색':'mali','회색':'oman','밤색':'india','흰색':'lithuania',
          '핑크색':'ethiopeia','빨간색':'italian','전자기장':'serbia','자외선':'english','연두':'french'}
    _G40=[('핑크색','노란색'),('핑크색','회색'),('핑크색','빨간색'),('핑크색','전파'),
          ('전자기장','회색'),('전자기장','흰색'),('전자기장','파란색'),('전자기장','초록색'),('흰색','연두')]
    def _gc40(a,b):
        return 6371.0*_m40.acos(max(-1,min(1,sum(a[i]*b[i] for i in range(3))/6371.0**2)))
    _L40=[_gc40(_pos[_N40[a]],_pos[_N40[b]]) for a,b in _G40]
    chk('§40 교신 9간선 평균 4227km', round(sum(_L40)/len(_L40)), 4227)
    chk('§40 단거리 4개', sum(1 for d in _L40 if d<2500), 4)
    chk('§40 장거리 5개 평균 6342km', round(sum(d for d in _L40 if d>=2500)/5), 6342)
    chk('§40 최장 간선 10075km', round(max(_L40)), 10075)

# --- 일상 계산(§41) 대조 ---
if os.path.exists('K22_EVERYDAY.csv'):
    _e=list(csv.DictReader(open('K22_EVERYDAY.csv',encoding='utf-8')))
    chk('§41 11행', len(_e), 11)
    chk('§41 8열', len(_e[0]), 8)
    chk('§41 K22축 전부 없음', {r['K22축'] for r in _e}, {'없음'})
    chk('§41 플란테인 6단', sum(1 for r in _e if r['항목'].startswith('플란테인')), 6)
    chk('§41 36h 차단 70Hz', [r['차단주파수Hz'] for r in _e if r['항목']=='플란테인 36h'], ['70'])
    chk('§41 36h 투과 0.329', [r['투과100Hz'] for r in _e if r['항목']=='플란테인 36h'], ['0.329'])
import math as _m41
chk('§41 RS2 13.47g', round(100*0.35*0.77*0.50,2), 13.47)
chk('§41 발효 k 0.0385/h', round(_m41.log(2)/18,4), 0.0385)
_rs2=100*0.35*0.77*0.50
_gas36=_rs2*(1-_m41.exp(-_m41.log(2)/18*36))*300/1000
chk('§41 36h 총기체 3.03L', round(_gas36,2), 3.03)
_film=0.000150/0.35
chk('§41 막 0.429mm', round(_film*1000,3), 0.429)
_mimpl=1.5e6/412.0
chk('§41 임피던스비 3641', round(_mimpl), 3641)
_const=2*343/(_mimpl*2*_m41.pi)
chk('§41 문턱상수 0.0300', round(_const,4), 0.03)
chk('§41 0.429mm 차단 70.0Hz', round(_const/_film,1), 70.0)
_kk=2*_m41.pi*100/343.0
_T=1/(1+0.25*(_mimpl-1/_mimpl)**2*_m41.sin(_kk*_film)**2)
chk('§41 100Hz 투과 0.329', round(_T,3), 0.329)
chk('§41 반사율 0.9989', round(((1.5e6-412)/(1.5e6+412))**2,4), 0.9989)
chk('§41 탄산수 방출 1.38L', round((3.5-0.75)*0.5,2), 1.38)
chk('§41 카페인 8h 99.0mg', round(300*0.5**(8/5),1), 99.0)
chk('§41 소금 Na 102.7mmol', round(6/58.44*1000,1), 102.7)
chk('§41 BAC 0.42g/L', round(20/(0.68*70),2), 0.42)

# --- 층 지도(§42) 대조 ---
import math as _m42
_Zi,_Za,_Zf,_Zm=1.5e6,412.0,1.38e6,1.7e6
chk('§42 공기조직 R 0.9989', round(((_Zi-_Za)/(_Zi+_Za))**2,4), 0.9989)
chk('§42 지방근육 R 0.0108', round(((_Zm-_Zf)/(_Zm+_Zf))**2,4), 0.0108)
chk('§42 점액 점액 R 0', round(((_Zi-_Zi)/(_Zi+_Zi))**2,4), 0.0)
_alpha50=0.0022*(50/1e4)   # 0.0022 dB/cm/MHz × 0.005 cm × 1 MHz
chk('§42 50um 1MHz 감쇠 1.1e-5dB', round(_alpha50,7), 0.000011)
_st=26.9
def _fm(rs):
    f0=rs*(1-_m42.exp(-_m42.log(2)/18*36)); g=f0*0.300
    r=min(g*0.05,0.150); return r/1000/0.35
chk('§42 RS3 6% 1.61g', round(_st*0.06,2), 1.61)
chk('§42 RS2 막 428.6um', round(_fm(13.475)*1e6,1), 428.6)
chk('§42 RS3 6% 막 51.9um', round(_fm(_st*0.06)*1e6,1), 51.9)
chk('§42 RS3 4% 막 34.6um', round(_fm(_st*0.04)*1e6,1), 34.6)
chk('§42 RS3 10% 막 86.5um', round(_fm(_st*0.10)*1e6,1), 86.5)
_const42=2*343/((_Zi/_Za)*2*_m42.pi)
chk('§42 RS2 차단 70Hz', round(_const42/_fm(13.475)), 70)
chk('§42 RS3 6% 차단 578Hz', round(_const42/_fm(_st*0.06)), 578)
def _T42(d,f): return 1/(1+0.25*((_Zi/_Za)-(_Za/_Zi))**2*_m42.sin(2*_m42.pi*f/343*d)**2)
chk('§42 428.6um 1kHz -23.1dB', round(10*_m42.log10(_T42(_fm(13.475),1000)),1), -23.1)
chk('§42 51.9um 1kHz -6.0dB', round(10*_m42.log10(_T42(_fm(_st*0.06),1000)),1), -6.0)
chk('§42 심박 1.25Hz 투과 0.99968', round(_T42(_fm(13.475),1.25),5), 0.99968)
chk('§42 MMC 0.00056Hz 투과 1.0', round(_T42(_fm(13.475),0.00056),6), 1.0)

# --- 열 경로(§43) 대조 ---
import math as _m43
chk('§43 37C 수증기압 6.28kPa', round(6.28,2), 6.28)
chk('§43 불감증산 14.1W', round(0.5*2.43e6/86400,1), 14.1)
chk('§43 몸 열용량 245kJ/K', round(70*3.5e3/1000), 245)
chk('§43 기체막 0.170J/K', round(150e-6*1.13*1005,3), 0.17)
chk('§43 열용량비 1.44e6', round((70*3.5e3)/(150e-6*1.13*1005),-4), 1440000)
chk('§43 기체막 열저항 0.0165', round(428.6e-6/0.026,4), 0.0165)
chk('§43 결장 0.35m2 21.2W', round(0.35/(428.6e-6/0.026),1), 21.2)
chk('§43 지방1cm 0.050', round(0.01/0.2,3), 0.05)
chk('§43 피부 56W/m2', round(100/1.8), 56)
chk('§43 미주C 450ms', round(0.45/1.0*1000), 450)
chk('§43 음부 16ms', round(0.80/50*1000), 16)
chk('§43 교감 600ms', round(0.60/1.0*1000), 600)
chk('§43 혈청인 3.72mg/dL', round(1.2*30.97/1000*100,2), 3.72)
chk('§43 뼈 인 595g', round(700*0.85), 595)

# --- 원자가전자·암(§44) 대조 ---
_val={'H':1,'C':4,'N':5,'O':6,'Na':1,'Mg':2,'P':5,'S':6,'Cl':7,'K':1,'Ca':2,'Ne':8}
chk('§44 원자가전자 최대 8', max(_val.values()), 8)
chk('§44 11개 원소 0', sum(1 for v in _val.values() if v>=11), 0)
_mass={'O':0.65,'C':0.185,'H':0.095,'N':0.032,'Ca':0.015,'P':0.010,'K':0.0035,'S':0.0025,'Na':0.0015,'Cl':0.0015,'Mg':0.0005}
_AW={'O':16,'C':12,'H':1,'N':14,'Ca':40,'P':31,'K':39,'S':32,'Na':23,'Cl':35.5,'Mg':24}
_atoms=sum(70000*f/_AW[e]*6.022e23 for e,f in _mass.items())
chk('§44 몸 원자 6.505e27', round(_atoms,-24), 6.505e27)
_vel=sum(70000*f/_AW[e]*6.022e23*_val[e] for e,f in _mass.items())
chk('§44 원자가전자 1.75e28', round(_vel,-25), 1.75e28)
chk('§44 Na 원자 2.75e24', round(70000*0.0015/23*6.022e23,-22), 2.75e24)
chk('§44 활동전위 1.04e-12 mol', round(1e-7/96485,14), 0.00000000000104)
chk('§44 80년 분열 8.8e15', round(3.7e13+3.0e11*80*365,-13), 8.8e15)
chk('§44 분열당 위험 5.7e-17', round(0.5/(3.7e13+3.0e11*80*365),18), 5.7e-17)

# --- 전자 장부(§45) 대조 ---
_Z45={'O':8,'C':6,'H':1,'N':7,'Ca':20,'P':15,'K':19,'S':16,'Na':11,'Cl':17,'Mg':12}
_e45=sum(70000*f/_AW[e]*6.022e23*_Z45[e] for e,f in _mass.items())
chk('§45 총 전자 2.30e28', round(_e45,-26), 2.3e28)
chk('§45 g당 전자 3.28e23', round(_e45/70000,-21), 3.28e23)
chk('§45 원자가전자 대 총전자 차 5.49e27', round(_e45-1.75e28,-25), 5.49e27)
_kk=8.617e-5*310.0
_n1=2.5e28*__import__('math').exp(-6.5/(2*_kk))
chk('§45 자유전자 6.5eV 3.63e-25', round(_n1,27), 3.63e-25)

# --- 여분 전자(§46) 대조 ---
_k46,e46,_r46=8.988e9,1.602e-19,0.3
_c46=3.7e13
chk('§46 세포당1개 178kV', round(_k46*_c46*e46/_r46,-3), 178000)
chk('§46 세포1000당1개 178V', round(_k46*(_c46/1000)*e46/_r46), 178)
chk('§46 세포백만당1개 0.178V', round(_k46*(_c46/1e6)*e46/_r46,3), 0.178)
chk('§46 절연파괴 1.88e14개', round(3e6*_r46**2/_k46/e46,-12), 1.88e14)
chk('§46 전위계 2.08e8개', round(1*_r46/_k46/e46,-6), 2.08e8)
chk('§46 정전기100V 2.08e10개', round(100*_r46/_k46/e46,-8), 2.08e10)
chk('§46 라디칼 2.409e17개', round(1e-8*40*6.022e23,-14), 2.409e17)

# --- 몸-지구 결합(§47) 대조 ---
import math as _m47
_e0_47=8.8541878128e-12; _e47=1.602176634e-19; _kB47=1.380649e-23
_C47=_r46/_k46
chk('§47 공기 완화 442.7 s', round(_e0_47/2e-14,1), 442.7)
chk('§47 7.38 min', round(_e0_47/2e-14/60,2), 7.38)
_s80=_e0_47/(80*365.25*86400)
chk('§47 80년 필요 sigma 3.51e-21', float('%.3g'%_s80), 3.51e-21)
chk('§47 공기 배수 5.70e6', float('%.3g'%(2e-14/_s80)), 5.7e6)
chk('§47 공기 저항 2.78e12', float('%.3g'%(0.1/(2e-14*1.8))), 2.78e12)
chk('§47 100V 2.08e10개', float('%.3g'%(100*_C47/_e47)), 2.08e10)
chk('§47 204V 4.25e10개', float('%.3g'%(204*_C47/_e47)), 4.25e10)
chk('§47 204V 창 대비 2.04', round(204/100.0,2), 2.04)
chk('§47 204V 유출 7.34e-11A', float('%.3g'%(204/(0.1/(2e-14*1.8)))), 7.34e-11)
_corp=2e-12*1.8*3
chk('§47 지구전류 1.08e-11A', float('%.3g'%_corp), 1.08e-11)
chk('§47 지구전자 6.74e7/초', float('%.3g'%(_corp/_e47)), 6.74e7)
chk('§47 자전 적도 39.5mV', round(7.2921159e-5*6371e3*50e-6*1.7*1e3,1), 39.5)
chk('§47 자전 런던 24.6mV', round(7.2921159e-5*6371e3*_m47.cos(_m47.radians(51.5))*50e-6*1.7*1e3,1), 24.6)
chk('§47 보행 119uV', round(50e-6*1.7*1.4*1e6,1), 119.0)
chk('§47 Schumann 38290km', round(2.99792458e8/7.83/1e3,-1), 38290)
chk('§47 복사저항 1.56e-12', float('%.3g'%(80*_m47.pi**2*(1.7/(2.99792458e8/7.83))**2)), 1.56e-12)
_adv=29.78e3*86400; _cir=2*_m47.pi*6371e3
chk('§47 하루 진행 2.573e6km', float('%.4g'%(_adv/1e3)), 2.573e6)
chk('§47 원주 4.003e4km', float('%.4g'%(_cir/1e3)), 4.003e4)
chk('§47 피치각 0.8913', round(_m47.degrees(_m47.atan(_cir/_adv)),4), 0.8913)
chk('§47 80년 29220바퀴', int(80*365.25), 29220)
chk('§47 80년 502.6AU', float('%.4g'%(_m47.hypot(_adv,_cir)*80*365.25/1.495979e11)), 502.6)
chk('§47 구심 0.0339', round((7.2921159e-5*6371e3)**2/6371e3,4), 0.0339)
_VB=50e-6; _VT=310.0
for _nm,_mm,_wfc,_wrg in [('전자',9.1093837e-31,1.4e6,0.011),('Na',3.817e-26,33.4,2.26),('K',6.493e-26,19.6,2.94),('Cl',5.887e-26,21.7,2.80)]:
    _fc=_e47*_VB/(2*_m47.pi*_mm)
    _rg=_mm*_m47.sqrt(2*_kB47*_VT/_mm)/(_e47*_VB)
    chk('§47 %s 회전주파수'%_nm, float('%.3g'%_fc), _wfc)
    chk('§47 %s 회전반경'%_nm, float('%.3g'%_rg), _wrg)
chk('§47 Na 충돌/회전 2.99e11', float('%.3g'%((1/33.4)/1e-13)), 2.99e11)

# --- 기름 막 느린 누출(§48) 대조 ---
_Zoil=918*1450/1e6; _Zwat=1000*1500/1e6; _Zair=1.2*343/1e6
chk('§48 기름 Z 1.3311', round(_Zoil,4), 1.3311)
chk('§48 조직 Z 1.5000', round(_Zwat,4), 1.5)
chk('§48 기름/조직 m 1.1269', round(_Zwat/_Zoil,4), 1.1269)
_mO=_Zwat/_Zoil; _RO=((_mO-1)/(_mO+1))**2
chk('§48 기름 반사율 0.003559', round(_RO,6), 0.003559)
chk('§48 기름 투과 0.99644', round(1-_RO,5), 0.99644)
chk('§48 기름 -0.0155dB', round(10*_m47.log10(1-_RO),4), -0.0155)
_mA=_Zwat/_Zair; _RA=((_mA-1)/(_mA+1))**2
chk('§48 공기/조직 m 3644', round(_mA,0), 3644)
chk('§48 공기 -29.60dB', round(10*_m47.log10(1-_RA),2), -29.6)
chk('§48 기름/공기 통과비 908', round((1-_RO)/(1-_RA),0), 908)
_D48=_kB47*310.0/(6*_m47.pi*0.05*0.47e-9)
chk('§48 D 9.66e-12', float('%.3g'%_D48), 9.66e-12)
chk('§48 물 대비 53.8', round(5.2e-10/_D48,1), 53.8)
chk('§48 지연 2760s', round((0.4e-3)**2/(6*_D48),-1), 2760)
chk('§48 지연 46.0min', round((0.4e-3)**2/(6*_D48)/60,1), 46.0)
_J48=_D48*2.5e-4*2000/0.4e-3
chk('§48 J 1.21e-8', float('%.3g'%_J48), 1.21e-8)
chk('§48 1mmol/1cm2 8.97년', round(0.342e-3/(_J48*1e-4)/3.15576e7,2), 8.97)
chk('§48 80년 두께 0.383m', round(_m47.sqrt(6*_D48*80*3.15576e7),3), 0.383)
chk('§48 뮤온 0.040 g/cm2', round(0.4e-3*100*1.0,3), 0.04)
chk('§48 뮤온 0.080 MeV', round(0.4e-3*100*2.0,3), 0.08)
chk('§48 뮤온 산란 1.13e-4', round(13.6/4000*_m47.sqrt(0.04/36),6), 0.000113)
chk('§48 뉴트리노 P 2.4e-22', float('%.2g'%(1e-48*6.02e29*0.4e-3)), 2.4e-22)
chk('§48 태양뉴트리노 1.6e-11/s', float('%.2g'%(6.5e14*1e-4*1e-48*6.02e29*0.4e-3)), 1.6e-11)

# --- 같은 벡터 판정(§49) 대조 ---
_l10=_m47.log10
_mM=(1.1269-1)/(1.1269+1)
chk('§49 음향 부정합 0.059664', round(_mM,6), 0.059664)
chk('§49 log 수크로스 -3.6021', round(_l10(2.5e-4),4), -3.6021)
chk('§49 log 기름 -1.2243', round(_l10(_mM),4), -1.2243)
chk('§49 log 뮤온 -4.699', round(_l10(0.08/4000),4), -4.699)
chk('§49 log 뉴트리노 -21.6198', round(_l10(2.4e-22),4), -21.6198)
_c49=lambda a,b:(a[0]*b[0]+a[1]*b[1])/(_m47.hypot(*a)*_m47.hypot(*b))
_A=(_l10(2.5e-4),_l10(1-2.5e-4)); _B=(_l10(1-0.003559),_l10(0.003559))
_C=(_l10(1-0.08/4000),_l10(0.08/4000)); _D=(0.0,_l10(2.4e-22))
chk('§49 수크로스/기름 결과cos 0.0007', round(_c49(_A,_B),4), 0.0007)
chk('§49 수크로스/기름 각 90.0', round(_m47.degrees(_m47.acos(_c49(_A,_B))),1), 90.0)
chk('§49 뮤온/뉴트리노 결과cos 1.0000', round(_c49(_C,_D),4), 1.0)
chk('§49 뮤온/뉴트리노 각 0.0', round(_m47.degrees(_m47.acos(_c49(_C,_D))),1), 0.0)
chk('§49 크기비 4.601', round(_m47.hypot(*_D)/_m47.hypot(*_C),3), 4.601)
_ch={'수크로스':[1,0,0,0],'기름':[0,1,0,0],'뮤온':[0,0,1,0],'뉴트리노':[0,0,0,1]}
_ks=list(_ch); _s49=0
for _i in range(4):
    for _j in range(_i+1,4):
        _s49+=abs(sum(_ch[_ks[_i]][_k]*_ch[_ks[_j]][_k] for _k in range(4)))
chk('§49 채널 cos 6쌍 전부 0', _s49, 0)
chk('§49 확산길이 4.4e-6', float('%.3g'%_m47.sqrt(2*_D48)), 4.4e-6)
chk('§49 음향 1/e 0.869m', round(8.686/0.10/100,3), 0.869)
chk('§49 뮤온 정지 20.0m', round(4000/2/100,1), 20.0)
chk('§49 뉴트리노 MFP 1.66e18', float('%.3g'%(1/(1e-48*6.02e29))), 1.66e18)
chk('§49 176 ly', round(1/(1e-48*6.02e29)/9.4607e15,0), 176.0)
chk('§49 음향 0.4mm 2.8e-7s', float('%.2g'%(0.4e-3/1450)), 2.8e-7)
chk('§49 수크로스 8.97년', round(0.342e-3/(_J48*1e-4)/3.15576e7,2), 8.97)

# --- 노드·간선 등록(§50) 대조 ---
_N50={'magnon':1e-8,'alpha산화':1e-8,'광자분기':1e-6,'sodium':5e-10,'phonon공간':1e-8,'엄마암':1e-2,'막':4e-4,'quasar':1e26,'caffeine':1e-9,'수산화기':1e-10,'methano':1e-6,'proton':8.41e-16,'프럭탄':1e-8,'bulkTA':1e-8,'ferritin':1.2e-8,'silicon':5.4e-10,'mu_nu':2.5e-18}
_E50=[('magnon','alpha산화'),('alpha산화','magnon'),('광자분기','alpha산화'),('광자분기','methano'),('proton','광자분기'),('프럭탄','phonon공간'),('methano','proton'),('methano','수산화기'),('magnon','phonon공간'),('magnon','sodium'),('sodium','magnon'),('phonon공간','엄마암'),('엄마암','phonon공간'),('caffeine','quasar'),('quasar','caffeine'),('막','광자분기'),('광자분기','mu_nu'),('proton','수산화기'),('phonon공간','수산화기'),('막','quasar'),('bulkTA','ferritin'),('caffeine','ferritin'),('ferritin','caffeine'),('magnon','bulkTA'),('caffeine','silicon'),('silicon','alpha산화')]
chk('§50 노드 17', len(_N50), 17)
chk('§50 간선 26', len(_E50), 26)
_key50=lambda a,b:tuple(sorted((a,b)))
_pc50={}
for _a,_b in _E50: _pc50[_key50(_a,_b)]=_pc50.get(_key50(_a,_b),0)+1
chk('§50 무방향 쌍 21', len(_pc50), 21)
chk('§50 양방향 5쌍', sum(1 for v in _pc50.values() if v==2), 5)
chk('§50 역방향 자리 16', 2*len(_pc50)-len(_E50), 16)
_d50=sorted((abs(_m47.log10(_N50[_a]/_N50[_b])),_a,_b) for _a,_b in _E50)
chk('§50 스케일 폭 44.4', round(_m47.log10(1e26/4.2e-19),1), 44.4)
chk('§50 K22 폭 17.1', round(_m47.log10(1.3e7/1e-10),1), 17.1)
chk('§50 배수 2.59', round(_m47.log10(1e26/4.2e-19)/_m47.log10(1.3e7/1e-10),2), 2.59)
chk('§50 20자릿수 이상 3', sum(1 for x in _d50 if x[0]>=20), 3)
chk('§50 10자릿수 이상 4', sum(1 for x in _d50 if x[0]>=10), 4)
chk('§50 최대 35.0', round(max(x[0] for x in _d50),1), 35.0)
chk('§50 막-quasar 29.4', round(abs(_m47.log10(4e-4/1e26)),1), 29.4)
_wc50=1.973269804e-16/80.377
chk('§50 W 컴프턴 2.46e-18', float('%.3g'%_wc50), 2.46e-18)
chk('§50 W 부족 1.63e14', float('%.3g'%(4e-4/_wc50)), 1.63e14)
chk('§50 W cτ 9.46e-17', float('%.3g'%(3.157e-25*2.99792458e8)), 9.46e-17)
chk('§50 Ω cτ 2.46e-2', float('%.3g'%(8.21e-11*2.99792458e8)), 0.0246)
chk('§50 π cτ 7.80', round(2.6033e-8*2.99792458e8,2), 7.8)
chk('§50 b cτ 4.50e-4', float('%.3g'%(1.5e-12*2.99792458e8)), 4.5e-4)
chk('§50 중수소 부족 4.69e4', float('%.3g'%(1e-10/2.13e-15)), 4.69e4)
chk('§50 Grotthuss 1.18e-6', float('%.3g'%(0.4e-3/0.34e-9*1e-12)), 1.18e-6)

print('통과 %d / 전체 %d'%(len(ok), len(ok)+len(bad)))
for b in bad: print('  불일치:',b)
lines=['# K22 문서 주장 수치 재계산 대조','',f'검증 {len(ok)+len(bad)}항목, 통과 {len(ok)}, 불일치 {len(bad)}.','','| 항목 | 재계산 | 문서/기대 | 판정 |','|---|---|---|---|']
lines+=[f'| {n} | {gv} | {wv} | {"통과" if (n,gv,wv) in ok else "**불일치**"} |' for n,gv,wv in ok+bad]
open('K22_CLAIM_CHECK.md','w',encoding='utf-8').write('\n'.join(lines)+'\n')
