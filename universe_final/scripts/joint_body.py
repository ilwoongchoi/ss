import pandas as pd, numpy as np
d=pd.read_csv('tool-results/tt/thetable_master_128_v4_master61.csv')
def H(s):
    p=s.value_counts(normalize=True).values; return float(-(p*np.log2(p)).sum())
allj=d.astype(str).agg('|'.join,axis=1)
print('전체 64열 결합 엔트로피 =',round(H(allj),4),'비트, 유일행',allj.nunique())
print('열별 엔트로피 합 =',round(sum(H(d[c]) for c in d.columns),2))
# 부분집합: 슬롯 제외
sub=d.drop(columns=['슬롯'])
print('슬롯 제외 63열 결합 =',round(H(sub.astype(str).agg('|'.join,axis=1)),4))
# 유전/우주 제외
drop=['슬롯','부계하플로','b14-18','모계mtDNA','b19-21','h','m','b11빙상','b12밤캐리어','b13오로라']
print('주축만(나머지 54열) =',round(H(d.drop(columns=drop).astype(str).agg('|'.join,axis=1)),4))
print()
# 우주비트 조합
print(d.groupby(['b11빙상','b12밤캐리어','b13오로라']).size().to_string())
print()
print('부계 28 x 모계 8 = ',28*8,'실제 조합',d.groupby(['부계하플로','모계mtDNA']).ngroups)
print()
# ---- 몸: 3중 존재비 ----
EL=['O','C','H','N','Ca','P','K','S','Na','Cl','Mg','Fe','Zn','Si']
body=[61,23,10,2.6,1.4,1.1,0.20,0.20,0.14,0.12,0.027,0.006,0.0033,0.0026]
crust=[46.1,0.02,0.14,0.002,4.1,0.10,2.1,0.035,2.4,0.014,2.3,5.6,0.007,28.2]
solar=[0.60,0.24,73.5,0.07,0.006,0.0007,0.0003,0.04,0.003,0.0001,0.06,0.13,2e-6,0.07]
t=pd.DataFrame({'원소':EL,'몸%':body,'지각%':crust,'태양%':solar})
t['몸/지각']=t['몸%']/t['지각%']; t['몸/태양']=t['몸%']/t['태양%']; t['지각/태양']=t['지각%']/t['태양%']
L=lambda v: np.log10(np.array(v))
import itertools
for a,b in itertools.combinations(['몸%','지각%','태양%'],2):
    r=np.corrcoef(L(t[a]),L(t[b]))[0,1]
    print(f'log10 상관 {a} vs {b}: r={r:+.3f}  (n={len(t)})')
print()
print(t.round(5).to_string(index=False))
print()
# 질량 환산 70kg
for e,b,c_,s,_,_,_ in [('I',1.6e-5,4.5e-5,1e-8,0,0,0)]:
    print(f'{e}: 몸 {70*b/100*1e6:.1f} mg, 몸/지각 {b/c_:.3f}, 몸/태양 {b/s:.0f}')
print('Fe: 몸',round(70*0.00006/100*1e3,1),'g, 지각',round(70*0.056/100*1e3,0),'g')
print('C: 몸',round(70*0.23,2),'kg, 지각',round(70*0.0002,4),'kg -> 배율',round(0.23/0.0002,0))
