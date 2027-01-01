import pandas as pd, numpy as np, re
d=pd.read_csv('tool-results/tt/thetable_master_128_v5.csv')
def H(s):
    p=pd.Series(s).value_counts(normalize=True).values; return float(-(p*np.log2(p)).sum())
def MI(a,b):
    ct=pd.crosstab(pd.Series(a),pd.Series(b)).values.astype(float); n=ct.sum()
    pa=ct.sum(1,keepdims=True)/n; pb=ct.sum(0,keepdims=True)/n; pab=ct/n; nz=pab>0
    return float((pab[nz]*np.log2(pab[nz]/(pa@pb)[nz])).sum())
soil=d['토양(L4)'].astype(str)
d['토양군']=[s.split()[-1] for s in soil]
d['토양수식어']=[' '.join(s.split()[:-1]) for s in soil]
rock=d['암석'].astype(str)
d['모암']=[r.split()[0] for r in rock]
d['모암지역']=[' '.join(r.split()[1:]) for r in rock]
print('토양군 고유',d['토양군'].nunique(),'H=',round(H(d['토양군']),4),'MI(슬롯,토양군)=',round(MI(d['슬롯'],d['토양군']),4))
print('수식어 고유',d['토양수식어'].nunique(),'H=',round(H(d['토양수식어']),4))
print('모암 고유',d['모암'].nunique(),'H=',round(H(d['모암']),4))
print('(토양군,모암) 고유',d.groupby(['토양군','모암']).ngroups,'H=',round(H(d[['토양군','모암']].agg('|'.join,axis=1)),4))
print()
print('MI(토양군, 모암) =',round(MI(d['토양군'],d['모암']),4),'비트')
print('MI(토양군, 위도밴드) =',round(MI(d['토양군'],d['g(위도밴드)']),4))
print('H(토양군)+H(모암) =',round(H(d['토양군'])+H(d['모암']),4))
print()
print('토양군 목록:'); print(d['토양군'].value_counts().to_string())
print()
print('== 슬롯 69 (카페인) ==')
r=d[d['슬롯']==69].iloc[0]
for k in ['슬롯','원소','입자(L1)','음식생화학분자(L2)','토양(L4)','토양군','암석','모암','나라','g(위도밴드)','암석류','블록','폐기역할','뇌화학(L3)']:
    print(f'  {k}: {r[k]}')
print()
# 같은 위도밴드 안에서 토양군이 몇 개인가
g=d.groupby('g(위도밴드)')
print('위도밴드당 토양군 수:')
print(g['토양군'].nunique().to_string())
print('위도밴드당 모암 수:'); print(g['모암'].nunique().to_string())
d.to_csv('tool-results/tt/thetable_master_128_v6_geo.csv',index=False)
