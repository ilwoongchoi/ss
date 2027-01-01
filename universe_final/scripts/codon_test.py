import csv, itertools, random, math
from collections import Counter

BASES="TCAG"
AA="FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
# standard order: T,C,A,G x T,C,A,G x T,C,A,G
codon_aa={}
i=0
for b1 in BASES:
    for b2 in BASES:
        for b3 in BASES:
            codon_aa[b1+b2+b3]=AA[i]; i+=1

PROP={}
for c,a in codon_aa.items():
    if a=='*': PROP[c]='stop'
    elif a in 'AVLIMFWPG': PROP[c]='nonpolar'
    elif a in 'STCYNQ': PROP[c]='polar'
    elif a in 'DE': PROP[c]='acidic'
    else: PROP[c]='basic'

# degeneracy class per codon
deg={}
from collections import defaultdict
fams=defaultdict(list)
for c,a in codon_aa.items():
    fams[a].append(c)
for a,cs in fams.items():
    for c in cs: deg[c]=len(cs)

rows=list(csv.DictReader(open('/home/user/tool-results/tt/thetable_master_128_v3.csv',encoding='utf-8-sig')))
assert len(rows)==128
data=[]
for r in rows:
    x=int(r['슬롯'])-1
    codon=[b1+b2+b3 for b1 in BASES for b2 in BASES for b3 in BASES][x&63]
    data.append(dict(slot=int(r['슬롯']), strand=x>>6, codon=codon,
                     aa=codon_aa[codon], prop=PROP[codon], deg=deg[codon],
                     block=r['블록'].strip(), rock=r['암석류'].strip(),
                     nonan=r['비동물분류'].strip(), elem=r['원소'].strip()))

def chi2(tab):
    R=[sum(v) for v in tab]; C=[sum(tab[i][j] for i in range(len(tab))) for j in range(len(tab[0]))]
    n=sum(R); s=0.0
    for i in range(len(tab)):
        for j in range(len(tab[0])):
            e=R[i]*C[j]/n
            if e>0: s+=(tab[i][j]-e)**2/e
    return s

def cramer(tab):
    chi=chi2(tab); n=sum(sum(v) for v in tab)
    return math.sqrt(chi/(n*(min(len(tab),len(tab[0]))-1)))

def test(rowsA, rowsB, label, perms=5000):
    A=sorted(set(rowsA)); B=sorted(set(rowsB))
    ai={v:i for i,v in enumerate(A)}; bi={v:j for j,v in enumerate(B)}
    tab=[[0]*len(B) for _ in A]
    for a,b in zip(rowsA,rowsB): tab[ai[a]][bi[b]]+=1
    obs=chi2(tab); rng=random.Random(7); cnt=0; N=0
    Bs=rowsB[:]
    for _ in range(perms):
        rng.shuffle(Bs)
        t=[[0]*len(B) for _ in A]
        for a,b in zip(rowsA,Bs): t[ai[a]][bi[b]]+=1
        if chi2(t)>=obs-1e-12: cnt+=1
        N+=1
    p=(cnt+1)/(N+1)
    return dict(label=label, chi2=round(obs,3), df=(len(A)-1)*(len(B)-1), p=round(p,4), V=round(cramer(tab),3), n=len(rowsA))

res=[]
res.append(test([d['prop'] for d in data],[d['block'] for d in data],"코돈 아미노산성질 × 원소블록"))
res.append(test([d['prop'] for d in data],[d['rock'] for d in data],"코돈 아미노산성질 × 암석류"))
res.append(test([str(d['deg']) for d in data],[d['block'] for d in data],"축퇴도 × 원소블록"))
res.append(test([str(d['deg']) for d in data],[d['rock'] for d in data],"축퇴도 × 암석류"))
res.append(test([str(d['strand']) for d in data],[d['block'] for d in data],"가닥비트 × 원소블록"))
res.append(test([str(d['strand']) for d in data],[d['rock'] for d in data],"가닥비트 × 암석류"))
res.append(test([str(d['strand']) for d in data],[d['nonan'] for d in data],"가닥비트 × 비동물분류"))
res.append(test([d['prop'] for d in data],[d['nonan'] for d in data],"코돈 아미노산성질 × 비동물분류"))
for r in res: print(r)

# stop codon slots
print("STOP slots:", [d['slot'] for d in data if d['aa']=='*'])
print("strand0 stop:", [d['slot'] for d in data if d['aa']=='*' and d['strand']==0])
print("strand1 stop:", [d['slot'] for d in data if d['aa']=='*' and d['strand']==1])
# check stop codon positions in standard code: TAA, TAG, TGA -> index
idx={c:i for i,c in enumerate([b1+b2+b3 for b1 in BASES for b2 in BASES for b3 in BASES])}
print("stop codon idx:", {c:idx[c] for c in ['TAA','TAG','TGA']})
print("stop slots expected strand0:", [idx[c]+1 for c in ['TAA','TAG','TGA']], "strand1:", [idx[c]+65 for c in ['TAA','TAG','TGA']])
