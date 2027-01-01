import csv, random, math
rows=list(csv.DictReader(open('/home/user/tool-results/tt/thetable_master_128_v3.csv',encoding='utf-8-sig')))
D=[]
for r in rows:
    s=int(r['슬롯']); x=s-1
    role=x//16+1; ch=(x%16)//2+1; d=x%2
    D.append(dict(slot=s,role=role,ch=ch,d=d,sex=1 if s>64 else 0,
                  block=r['블록'].strip(),rock=r['암석류'].strip(),
                  nonan=r['비동물분류'].strip(),elem=r['원소'].strip(),
                  country=r['나라'].strip(), soil=r['토양'].strip()))
def chi2(t):
    R=[sum(v) for v in t]; C=[sum(t[i][j] for i in range(len(t))) for j in range(len(t[0]))]; n=sum(R); s=0
    for i in range(len(t)):
        for j in range(len(t[0])):
            e=R[i]*C[j]/n
            if e>0: s+=(t[i][j]-e)**2/e
    return s
def V(t):
    return math.sqrt(chi2(t)/(sum(map(sum,t))*(min(len(t),len(t[0]))-1)))
def test(a,b,label,perms=5000):
    A=sorted(set(a)); B=sorted(set(b)); ai={v:i for i,v in enumerate(A)}; bi={v:j for j,v in enumerate(B)}
    mk=lambda: [[0]*len(B) for _ in A]
    t=mk()
    for x,y in zip(a,b): t[ai[x]][bi[y]]+=1
    obs=chi2(t); rng=random.Random(11); bb=b[:]; c=0
    for _ in range(perms):
        rng.shuffle(bb); tt=mk()
        for x,y in zip(a,bb): tt[ai[x]][bi[y]]+=1
        if chi2(tt)>=obs-1e-12: c+=1
    return dict(라벨=label,chi2=round(obs,3),df=(len(A)-1)*(len(B)-1),p=round((c+1)/(perms+1),4),V=round(V(t),3))
print("== 방향비트(d) ==")
for col,lab in [('block','원소블록'),('rock','암석류'),('nonan','비동물분류'),('ch','채널')]:
    print(test([str(x['d']) for x in D],[x[col] for x in D],"방향 × "+lab))
print("== 성별(MSB, 슬롯>64) ==")
for col,lab in [('block','원소블록'),('rock','암석류'),('nonan','비동물분류')]:
    print(test([str(x['sex']) for x in D],[x[col] for x in D],"성별 × "+lab))
print("== 채널 × 암석류 ==")
print(test([str(x['ch']) for x in D],[x['rock'] for x in D],"채널 × 암석류"))
print("== 역할 × 암석류 ==")
print(test([str(x['role']) for x in D],[x['rock'] for x in D],"역할 × 암석류"))
# rock distribution by sex
from collections import Counter
print("male rock:",Counter(x['rock'] for x in D if x['sex']==0).most_common())
print("female rock:",Counter(x['rock'] for x in D if x['sex']==1).most_common())
