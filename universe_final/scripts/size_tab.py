import csv
from collections import Counter
rows=list(csv.DictReader(open('/home/user/tool-results/tt/thetable_master_128_v3.csv',encoding='utf-8-sig')))
NAMES={1:('있음','big','M'),2:('없음','big','M'),3:('있음','small','M'),4:('없음','small','M'),5:('있음','small','W'),6:('없음','small','W'),7:('없음','big','W'),8:('있음','big','W')}
t=Counter()
for r in rows:
    x=int(r['슬롯'])-1; role=x//16+1; s,sz,se=NAMES[role]
    t[(sz,r['암석류'].strip())]+=1
for k in sorted(t): print(k,t[k])
print()
print("big 합:",sum(v for (sz,r),v in t.items() if sz=='big'),"small 합:",sum(v for (sz,r),v in t.items() if sz=='small'))
print("2^22=",2**22,"4.54Ga/bin=",round(4.54e9/2**22,1),"2^26=",2**26)
print("1024 옥타브 상한:",20*1024,"Hz")
print("128=2^7:",2**7,"64=4^3:",4**3,"16*4=64")
print("암석 128 / IMA 6000 =",round(128/6000*100,2),"% | 수용체 128/800 =",round(128/800*100,1),"% | 분자 128/PubChem 1.2e8 =",128/1.2e8*100,"%")
