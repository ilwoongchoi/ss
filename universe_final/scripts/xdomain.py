import pandas as pd, numpy as np, json, itertools
d=pd.read_csv('tool-results/tt/thetable_master_128_v4_master61.csv')
DOM={
'인격':['MBTI×혈액형×성별','K10','K22','self-deceit','과거/현재','c','w성별'],
'회로':['회로노드','루트'],
'물질':['원소','그룹','블록','입자(L1)','입자2(L1)'],
'생화학':['L1_아이덴','L2_아이덴','음식생화학분자(L2)','L3_아이덴','L4_아이덴'],
'신경':['뇌화학(L3)','수용체(L3약리)','작용제','길항제'],
'대사':['대사경로','대사_진입점','폐기입자','폐기역할','역할','CoQ_연계'],
'지구':['토양(L4)','암석','암석명','암석류','g(위도밴드)','b22지각'],
'생물지리':['나라','벡터태그','벡터그룹','벡터계열','벡터구분'],
'유전':['부계하플로','b14-18','모계mtDNA','b19-21','h','m'],
'시간':['시간','t윈도우','랩','분수','밤축정류장','주간루프정류장'],
'공간':['공간좌표','낙하선','8D차원','캐리어(b5-b7)','혈액형캐리어','포논8모드'],
'우주비트':['b11빙상','b12밤캐리어','b13오로라'],
}
cols=[c for v in DOM.values() for c in v]
assert set(cols)<=set(d.columns), set(cols)-set(d.columns)
def H(s):
    p=s.value_counts(normalize=True).values
    return float(-(p*np.log2(p)).sum())
def MI(a,b):
    ct=pd.crosstab(a,b).values.astype(float); n=ct.sum()
    pa=ct.sum(1,keepdims=True)/n; pb=ct.sum(0,keepdims=True)/n
    pab=ct/n
    nz=pab>0
    return float((pab[nz]*np.log2(pab[nz]/(pa@pb)[nz])).sum())
Hs={c:H(d[c]) for c in cols}
rows=[]
for A,B in itertools.combinations(DOM,2):
    best=(-1,None,None)
    tot=0; pairs=0
    for a in DOM[A]:
        for b in DOM[B]:
            i=MI(d[a],d[b]); pairs+=1; tot+=i
            if i>best[0]: best=(i,a,b)
    rows.append(dict(A=A,B=B,Imax=round(best[0],3),a=best[1],b=best[2],
        H_a=round(Hs[best[1]],3),H_b=round(Hs[best[2]],3),
        det=round(best[0]/min(Hs[best[1]],Hs[best[2]]),3),mean_I=round(tot/pairs,3)))
r=pd.DataFrame(rows).sort_values('Imax',ascending=False)
r.to_csv('tool-results/um/xdomain_pairs.csv',index=False)
print(r.to_string(index=False))
print()
print('--- domain internal info (bits) ---')
for k,v in DOM.items():
    joint=d[v].astype(str).agg('|'.join,axis=1)
    print(f'{k:8s} cols={len(v):2d} H_indiv_sum={sum(Hs[c] for c in v):6.2f} H_joint={H(joint):5.2f} unique={joint.nunique()}')
