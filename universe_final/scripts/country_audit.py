import csv
rows=list(csv.DictReader(open('/home/user/tool-results/tt/thetable_master_128_v3.csv',encoding='utf-8-sig')))
ETHNIC={"chinese","english","french","german","italian","japanese","korean","dutch","portuguese","spanish","swede","thai","polish","dane","cossacks","sami"}
REGION={"deccan","andam","assam","guangdong","nicobar","polynesia"}
FRAG={"algeri","afghan","burkina","cote","sri","columbia","philipines","uzbekhistan","ethiopeia","south","america","belorussia"}
ERR={"caffeine","moai"}
buckets={"국가":[], "민족·언어":[], "지역":[], "약칭·오타":[], "오류":[]}
for r in rows:
    c=r['나라'].strip(); k=c.lower()
    if k in ERR: b=buckets["오류"]
    elif k in ETHNIC: b=buckets["민족·언어"]
    elif k in REGION: b=buckets["지역"]
    elif k in FRAG: b=buckets["약칭·오타"]
    else: b=buckets["국가"]
    b.append((int(r['슬롯']),c))
for k,v in buckets.items():
    print(k, len(v), [x[1] for x in v] if k!="국가" else "")
print("국가 수:",len(buckets["국가"]),"/ UN 193 =", round(len(buckets["국가"])/193*100,1),"%")
print()
print("오류·비국가 슬롯:", sorted(x[0] for k,v in buckets.items() if k!="국가" for x in v))
# 원소 placeholder
ph=[(int(r['슬롯']),r['원소'],r['암석'],r['나라']) for r in rows if '_' in r['원소'] or 'matter' in r['원소']]
print("\n원소 placeholder",len(ph))
for x in ph: print(x)
