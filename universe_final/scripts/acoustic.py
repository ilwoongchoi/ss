import csv, math
ROLES={1:('R1','주체있음·big·man'),2:('R2','주체없음·big·man'),3:('R3','주체있음·small·man'),4:('R4','주체없음·small·man'),
       5:('R5','주체있음·small·woman'),6:('R6','주체없음·small·woman'),7:('R7','주체없음·big·woman'),8:('R8','주체있음·big·woman')}
def A_weight(f):
    f2=f*f
    ra=(12194.0**2*f2*f2)/((f2+20.6**2)*math.sqrt((f2+107.7**2)*(f2+737.9**2))*(f2+12194.0**2))
    return 20*math.log10(ra)+2.00
NOTES=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
def note(f):
    midi=69+12*math.log2(f/440.0)
    n=round(midi); c=(midi-n)*100
    return f"{NOTES[n%12]}{n//12-1}", round(c,1), n
rows=list(csv.DictReader(open('/home/user/tool-results/tt/thetable_master_128_v3.csv',encoding='utf-8-sig')))
CH={1:'열/포논',2:'산/H+',3:'전기음성도',4:'PDE/cAMP',5:'실리콘',6:'글루볼',7:'산소',8:'물'}
out=[]
for r in rows:
    x=int(r['슬롯'])-1
    role=x//16+1; ch=(x%16)//2+1; d=x%2
    f=20.0*(2**(role-1))*ch
    nm,cents,midi=note(f)
    out.append(dict(슬롯=int(r['슬롯']),역할=ROLES[role][0],채널=CH[ch],방향=('흡수' if d==0 else '방출'),
        f_Hz=round(f,2),음이름=nm,음정오차_cent=cents,A가중_dB=round(A_weight(f),1),
        옥타브환산대표=round(f/(2**math.floor(math.log2(f/32.7031956625))),2) if f>0 else 0,
        최근접MIDI=midi, 분자=r['L2분자'][:40], 뇌화학=r['L3뇌화학']))
from collections import Counter
freq=Counter(x['f_Hz'] for x in out)
print("고유 주파수:",len(freq),"/64 쌍")
print("최다 중복:",freq.most_common(5))
print("범위:",min(x['f_Hz'] for x in out),"~",max(x['f_Hz'] for x in out),"Hz")
print("A가중 최소:",min(x['A가중_dB'] for x in out),"최대:",max(x['A가중_dB'] for x in out))
print("A가중 최대 슬롯:",[ (x['슬롯'],x['f_Hz'],x['A가중_dB']) for x in sorted(out,key=lambda y:-y['A가중_dB'])[:4]])
w=csv.DictWriter(open('/home/user/tool-results/um/acoustic_128.csv','w',newline=''),fieldnames=list(out[0].keys()))
w.writeheader(); w.writerows(out)
print("saved")
# 36 고유 피치 확인
print("고유 f 목록:",sorted(freq)[:12],"...")
# 옥타브 접기: 피치클래스
pc=Counter()
for x in out:
    f=x['f_Hz']
    while f>=20*2: f/=2
    pc[round(f,2)]+=1
print("옥타브 접은 피치 수:",len(pc))
