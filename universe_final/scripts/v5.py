import pandas as pd, numpy as np, re
d=pd.read_csv('tool-results/tt/thetable_master_128_v4_master61.csv')
def H(s):
    p=pd.Series(s).value_counts(normalize=True).values; return float(-(p*np.log2(p)).sum())
def MI(a,b):
    ct=pd.crosstab(pd.Series(a),pd.Series(b)).values.astype(float); n=ct.sum()
    pa=ct.sum(1,keepdims=True)/n; pb=ct.sum(0,keepdims=True)/n; pab=ct/n; nz=pab>0
    return float((pab[nz]*np.log2(pab[nz]/(pa@pb)[nz])).sum())
ab=pd.read_csv('tool-results/um/body_crust_solar.csv').set_index('원소')
def Z(x):
    m=re.search(r'\((\d+)\)$',str(x)); return int(m.group(1)) if m else None
d['Z']=[Z(x) for x in d['원소']]
SYM=lambda x: re.sub(r'\(\d+\)$','',str(x)).strip()
d['기호']=[SYM(x) for x in d['원소']]
d['몸_pct']=d['기호'].map(ab['몸_pct']); d['지각_pct']=d['기호'].map(ab['지각_pct']); d['태양_pct']=d['기호'].map(ab['태양_pct'])
d['log_몸_지각']=np.log10(d['몸_pct']/d['지각_pct'])
d['log_몸_태양']=np.log10(d['몸_pct']/d['태양_pct'])
# 핵합성 기원
def origin(z):
    if z is None: return '비원소'
    if z<=2: return '빅뱅'
    if z<=26: return '항성핵융합'
    if z<=30: return '초신성'
    return 'r-과정'
d['기원']=d['Z'].map(origin)
d.to_csv('tool-results/tt/thetable_master_128_v5.csv',index=False)
print('v5:',d.shape)
print()
print('== 신규 6열이 더한 정보 ==')
old=pd.read_csv('tool-results/tt/thetable_master_128_v4_master61.csv')
H0=H(old.astype(str).agg('|'.join,axis=1))
H1=H(d.astype(str).agg('|'.join,axis=1))
print(f'v4 전체 {H0:.4f} 비트 -> v5 전체 {H1:.4f} 비트, 증가 {H1-H0:+.4f} 비트')
print('(신규 열 전부 원소의 함수이므로 구조적 증가 0)')
print()
print('== 기원별 분포 ==')
print(d['기원'].value_counts().to_string())
print('몸_태양 상위8:',d.nlargest(8,'log_몸_태양')['기호'].tolist())
print('몸_지각 상위8:',d.nlargest(8,'log_몸_지각')['기호'].tolist())
print()
print('== 진짜 정보 증가: 두 번째 인덱스 ==')
# 시간 인덱스
tw=d['t윈도우'].value_counts()
print('t윈도우', dict(tw), 'H=',round(H(d['t윈도우']),4))
print('MI(슬롯, t윈도우) =',round(MI(d['슬롯'],d['t윈도우']),4),'-> 독립이면 0')
N=len(d); Hw=H(d['t윈도우'])
print(f'슬롯x윈도우 텐서 {N}x{len(tw)} = {N*len(tw)} 셀, 엔트로피 상한 {H0+Hw:.4f} 비트 (+{Hw:.4f})')
print()
# 대사율 측정량을 윈도우별로 부여
rate={'AB스파크':100,'A축적':95,'O저장':90,'B극한':85,'AB랩':60}
print('윈도우별 측정 대사율 W:',rate)
print('하루 평균 =',round(sum(rate.values())/5,1),'W')
# 위치 인덱스
print()
print('g(위도밴드) 고유값',d['g(위도밴드)'].nunique(),'H=',round(H(d['g(위도밴드)']),4))
print('MI(슬롯, g) =',round(MI(d['슬롯'],d['g(위도밴드)']),4))
print('MI(슬롯, 랩) =',round(MI(d['슬롯'],d['랩']),4))
print()
# 최대: 조건 인덱스 3개 동시
tot=H0+H(d['t윈도우'])+H(d['g(위도밴드)'])+H(d['랩'])
print(f'슬롯 + 윈도우 + 위도밴드 + 랩 = {tot:.4f} 비트')
print(f'128 x 5 x 8 x 2 = {128*5*8*2} 셀')
