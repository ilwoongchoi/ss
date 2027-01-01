import csv, math, json
from collections import Counter, defaultdict

# 24-step cycle from repo (K22_CYCLE24.csv): 12 steps x 2 layers
cyc=[]
for i,h in enumerate(['1시반','2시반','3시반','4시반','5시반','6시반','7시반','8시반','9시반','10시반','11시반','12시반']):
    cyc.append(dict(layer='밤', idx=i, 시각=h, op='감각/연결/관계/관계/복합/각도/수축/연결/관계/감각/각도/관계'.split('/')[i],
                    particle='음파이온/포논/양파이온/양파이온/복합/오메가바리온/양성자/포논/양파이온/음파이온/오메가바리온/양파이온'.split('/')[i],
                    ch='brightness/채도+연보라도/색차ΔE/색차ΔE/4채널/색상h/탁도α/채도+연보라도/색차ΔE/brightness/색상h/색차ΔE'.split('/')[i],
                    hex='#adc1cf/#d6b7ff/#c59986/#c59986/#cccccc/#dfded7/#89939e/#d6b7ff/#c59986/#adc1cf/#dfded7/#c59986'.split('/')[i],
                    nm=[483,564,700,700,0,0,480,564,700,483,0,700][i]))
for i in range(12):
    d=dict(cyc[i]); d['layer']='낮'; cyc.append(d)
assert len(cyc)==24

rows=list(csv.DictReader(open('../tt/thetable_master_128_v6_geo.csv')))
def hhmm(s):
    p=s.strip().split(':'); return int(p[0])+int(p[1])/60
out=[]; selfcell=0
for r in rows:
    h=hhmm(r['시간']); hour=int(h)%24
    for k,c in enumerate(cyc):
        is_self = 1 if k==hour else 0
        selfcell+=is_self
        out.append(dict(슬롯=r['슬롯'], 슬롯시간=r['시간'], 슬롯g=r['g(위도밴드)'], t윈도우=r['t윈도우'],
                        step=k, 층=c['layer'], 시각=c['시각'], 연산자=c['op'], 입자=c['particle'],
                        채널=c['ch'], hex=c['hex'], nm=c['nm'], self=is_self))
w=csv.DictWriter(open('universe3072.csv','w',newline='',encoding='utf-8'), fieldnames=list(out[0].keys()))
w.writeheader(); w.writerows(out)

def H(vals):
    n=len(vals); c=Counter(vals)
    return -sum((v/n)*math.log2(v/n) for v in c.values())

N=len(out)
print("cells",N,"self",selfcell)
print("H(step)=%.6f  (log2 24=%.6f)"%(H([r['step'] for r in out]),math.log2(24)))
print("H(slot)=%.6f"%H([r['슬롯'] for r in out]))
print("H(slot,step)=%.6f"%H([(r['슬롯'],r['step']) for r in out]))
# rank-1 test: content columns independent of slot?
pat=defaultdict(set)
for r in out:
    pat[r['step']].add((r['연산자'],r['입자'],r['채널'],r['hex'],r['nm']))
print("steps with >1 content pattern:", sum(1 for k,v in pat.items() if len(v)>1), "/24")
# distinct content per slot (should be 24 identical for all slots)
sig=defaultdict(list)
for r in out: sig[r['슬롯']].append((r['연산자'],r['입자'],r['hex']))
uniq=Counter(tuple(v) for v in sig.values())
print("distinct slot-trajectories:", len(uniq), "each count:", set(uniq.values()))
# hour axis derive check
hh=Counter(r['슬롯시간'] for r in rows)
print("slots",len(rows),"distinct times",len(hh),"distinct hours",len({int(hhmm(t))%24 for t in hh}))
