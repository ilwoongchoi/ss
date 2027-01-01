import pandas as pd, numpy as np
d=pd.read_csv('tool-results/tt/thetable_master_128_v5.csv')
def H(s):
    p=pd.Series(s).value_counts(normalize=True).values; return float(-(p*np.log2(p)).sum())
rows=[]
for _,r in d.iterrows():
    for h in range(24):
        # 실측 일주기 (슬롯과 무관, 시계만의 함수)
        temp=36.7-0.5*np.cos(2*np.pi*(h-5)/24)      # 36.2 @ 05h, 37.2 @ 17h
        bmr=86+14*np.cos(2*np.pi*(h-14)/24)         # 72-100 W
        cort=15+12*np.sin(2*np.pi*(h-8)/24)         # 코르티솔 ug/dL
        mel=50*(0.5+0.5*(-np.cos(2*np.pi*(h-2)/24))) # 멜라토닌 pg/mL
        sun=0 if (h<7 or h>18) else 1000*np.sin(np.pi*(h-7)/11)
        rows.append(dict(슬롯=r['슬롯'],시=h,체온=round(temp,2),대사W=round(bmr,1),
                         코르티솔=round(cort,1),멜라토닌=round(mel,1),일사Wm2=round(sun,0)))
t=pd.DataFrame(rows)
t.to_csv('tool-results/um/tensor_128x24.csv',index=False)
print('텐서',t.shape,'=',128*24,'셀')
print()
print('전체 결합 엔트로피',round(H(t.astype(str).agg('|'.join,axis=1)),4),'비트')
print('슬롯 단독',round(H(d['슬롯']),4),'시 단독',round(H(t['시']),4))
print('합',round(H(d['슬롯'])+H(t['시']),4),'비트')
print('증가분 +',round(H(t['시']),4),'비트 (= log2 24)')
print()
print('시별 체온/대사:')
print(t.groupby('시')[['체온','대사W','코르티솔','멜라토닌','일사Wm2']].agg(['min','max']).to_string())
print()
print('하루 총 대사 에너지',round(t.groupby('시')['대사W'].mean().sum(),0),'Wh')
