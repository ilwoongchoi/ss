#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# K22 위치 변환기: 위도/시각 -> g밴드 -> 슬롯 -> 전 도메인 (note2 869행 코드북 기준)
import csv, os
DIR = os.path.dirname(os.path.abspath(__file__))

def g_band(lat):
    """위도 -> g 구간 (note2 869행): 0:<37,1:37-39,2:39-41,3:41-51.75,4:51.75-53.2,5:53.2-54.4,6:54.4-55.9,7:>=55.9"""
    if lat is None or lat < 33: return None
    for i,(lo,hi) in enumerate([(33,37),(37,39),(39,41),(41,51.75),(51.75,53.2),(53.2,54.4),(54.4,55.9)]):
        if lo <= lat < hi: return i
    return 7 if lat >= 55.9 else None

def t_window(hour):
    """시각 -> 토로이드 5구간 (K22_MASTER_FULL_128.csv)"""
    if hour < 3:   return ('AB랩',    '21-3h Barnard/quark g+d')
    if hour < 9:   return ('A축적',   '3-9h Earth/photon gamma+h')
    if hour < 15:  return ('O저장',   '9-15h Moon/z p+nu')
    if hour < 21:  return ('B극한',   '15-21h CoMag/w+gluon g+gamma')
    return ('AB스파크', '0-3h Sun/proton r+s')

def load_rows(path=None):
    path = path or os.path.join(DIR, 'K22_MASTER_FULL_128.csv')
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader(f))

def convert(lat, hour, mbti_key=None):
    """위도+시각(+선택 복합키) -> g밴드, t윈도우, 슬롯, K22, 전 도메인"""
    g = g_band(lat); tw = t_window(hour % 24)
    out = {'입력': {'위도': lat, '시각': hour}, 'g밴드(위도구간)': g, 't윈도우': tw[0],
           '코드북근거': 'note2 869행 g(lambda) 8구간'}
    rows = load_rows()
    if mbti_key:
        hit = [r for r in rows if r['복합키'] == mbti_key]
        if hit:
            r = hit[0]
            for col in ['슬롯','K22','K10','원소','입자(L1)','음식생화학분자(L2)','뇌화학(L3)','토양(L4)','암석','나라','8D차원','포논8모드']:
                out[col] = r[col]
    return out

def verify_all():
    """전수 128행: 인코딩/디코딩/게이트/K10 유일성"""
    rows = load_rows()
    enc = dec = gate = 0; k10s = set()
    for r in rows:
        k10,g,h,m,c = int(r['K10']),int(r['g(위도밴드)']),int(r['h']),int(r['m']),int(r['c'])
        k22 = int(r['K22'])
        if 4096*k10 + 512*g + 16*h + 2*m + c == k22: enc += 1
        c2=k22%2; m2=(k22//2)%8; h2=(k22//16)%32; g2=(k22//512)%8; k10b=k22//4096
        if (k10b==k10 and g2==g and h2==h and m2==m and c2==c): dec += 1
        if (int(r['b11빙상'])==(1 if g>=4 else 0) and int(r['b12밤캐리어'])==(1 if g>=3 else 0)
            and int(r['b13오로라'])==(1 if g>=7 else 0)): gate += 1
        k10s.add(k10)
    return {'행': len(rows), '인코딩': f'{enc}/128', '디코딩': f'{dec}/128',
            '게이트': f'{gate}/128', 'K10유일': f'{len(k10s)}개'}

if __name__ == '__main__':
    print('전수검증:', verify_all())
    for lat,hr in [(36.55,9),(0.0,12),(55.9,21),(51.75,15)]:
        r = convert(lat,hr)
        print(f'lambda={lat} t={hr}h -> g={r["g밴드(위도구간)"]} t윈도우={r["t윈도우"]}')
