import csv, random, math
rows=list(csv.DictReader(open('/home/user/tool-results/tt/thetable_master_128_v3.csv',encoding='utf-8-sig')))
NAMES={1:('있음','big','M'),2:('없음','big','M'),3:('있음','small','M'),4:('없음','small','M'),
       5:('있음','small','W'),6:('없음','small','W'),7:('없음','big','W'),8:('있음','big','W')}
D=[]
for r in rows:
    x=int(r['슬롯'])-1; role=x//16+1; subj,size,sex=NAMES[role]
    D.append(dict(slot=int(r['슬롯']),role=role,subj=subj,size=size,sex=sex,
                  block=r['블록'].strip(),rock=r['암석류'].strip(),
                  nonan=r['비동물분류'].strip(),elem=r['원소'].strip(),country=r['나라'].strip()))
def chi2(t):
    R=[sum(v) for v in t]; C=[sum(t[i][j] for i in range(len(t))) for j in range(len(t[0]))]; n=sum(R); s=0
    for i in range(len(t)):
        for j in range(len(t[0])):
            e=R[i]*C[j]/n
            if e>0: s+=(t[i][j]-e)**2/e
    return s
def V(t): return math.sqrt(chi2(t)/(sum(map(sum,t))*(min(len(t),len(t[0]))-1)))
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
print("== 역할 3분해 × 암석류 ==")
for k,lab in [('subj','주체'),('size','크기'),('sex','성별')]:
    print(test([x[k] for x in D],[x['rock'] for x in D],lab+" × 암석류"))
print("== 역할 3분해 × 원소블록 ==")
for k,lab in [('subj','주체'),('size','크기'),('sex','성별')]:
    print(test([x[k] for x in D],[x['block'] for x in D],lab+" × 원소블록"))
print("== 성별 × 원소 자체(개별 상위) ==")
from collections import Counter
print("남 화성암/퇴적암:", 29+24, "/64 =", round(53/64,3))
print("여 광물/변성암:", 24+21, "/64 =", round(45/64,3))
print("전체 화성암:", Counter(x['rock'] for x in D)['화성암'])
