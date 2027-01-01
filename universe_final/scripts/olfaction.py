import csv, re, json
rows=list(csv.DictReader(open('/home/user/tool-results/tt/thetable_master_128_v3.csv',encoding='utf-8-sig')))

# 후각 분류 (수작업 큐레이션). O=단일 휘발성 냄새물질, F=음식·혼합물, P=비휘발 색소·폴리페놀,
# I=무기·광물, S=기타(지질·단백·탄수), N=무취
ODOR = {
 1:("O",None,"구운 견과·토스트 (피라진)"),
 8:("O",4,"쉰내·치즈 (뷰티르산)"),
 9:("O",8,"바닐라"),
 16:("O",9,"분변·흰꽃 (인돌)"),
 17:("O",10,"박하·청량 (멘톨, TRPM8)"),
 18:("O",18,"타는 매움 (다이하이드로캡사이신, TRPV1)"),
 19:("O",None,"마늘·황 (알리신 계열)"),
 23:("O",7,"훈연·타르 (구아이아콜)"),
 33:("O",7,"과일·사과 (에틸 2-메틸부타노에이트)"),
 35:("O",2,"식초 (아세트산)"),
 44:("O",2,"식초 (아세트산)"),
 46:("O",3,"황 계열 전구체 (시스테인)"),
 56:("O",10,"아니스 (에스트라골)"),
 57:("O",12,"기름·베이 (라우르산)"),
 63:("O",10,"송진·침엽 (알파피넨)"),
 65:("O",10,"정향 (유제놀)"),
 67:("O",10,"시트러스 (리모넨)"),
 78:("O",10,"유칼립투스 (1,8-시네올)"),
 81:("O",3,"신맛·발효 (젖산)"),
 91:("O",10,"카다멈+발효 청어"),
 94:("O",5,"메이플·커리 (소톨론)"),
 101:("O",10,"레몬 (시트랄)"),
 105:("O",10,"커민 (쿠미날데하이드)"),
 106:("O",None,"구운 향 (트라이메틸피라진)"),
 113:("O",10,"꽃 (리날룰)"),
 114:("O",9,"계피 (신남알데하이드)"),
 117:("O",6,"신맛 (구연산, 후각 약함)"),
 121:("I",None,"감미·마취 (아산화질소)"),
 123:("O",None,"후추 매움 (피페린, TRPV1)"),
 128:("O",None,"고추 매움 (캡사이신, TRPV1)"),
 87:("S",18,"리놀레산/알파리놀렌산 C18"),
 118:("S",22,"DHA C22:6"),
 122:("S",20,"EPA C20:5"),
 36:("S",20,"아라키돈산 C20:4"),
 108:("S",27,"콜레스테롤"),
}
FOOD = {2,5,7,10,11,13,15,20,21,22,25,26,29,30,31,32,34,38,39,40,47,48,49,50,51,52,54,55,59,61,62,66,68,70,71,72,73,74,75,76,77,79,80,83,86,88,89,90,92,93,95,96,97,98,99,100,102,103,104,107,110,111,112,115,116,119,120,125,126}
INORG = {12,41,42,43,45,82,84,85,124,127}
for s in FOOD: ODOR.setdefault(s,("F",None,"음식·혼합물"))
for s in INORG: ODOR.setdefault(s,("I",None,"무기·광물"))

OR_TOTAL=396
def ors(slot):
    base=(slot-1)*3
    lst=[f"OR{base+1:03d}",f"OR{base+2:03d}",f"OR{base+3:03d}"]
    if slot<=12: lst.append(f"OR{384+slot:03d}")
    return lst

out=[]
for r in rows:
    s=int(r['슬롯'])
    kind,carbon,desc=ODOR.get(s,("P",None,"비휘발 색소·폴리페놀·기타"))
    lst=ors(s)
    # Class I 103 / Class II 293 근사 배분 (문헌 근사)
    cls="I" if (s-1)%4==0 else "II"
    rec=""
    if s in (17,): rec="TRPM8"
    if s in (18,128,123): rec="TRPV1"
    if s==19: rec="OR2T11 (황 계열, 문헌)"
    out.append(dict(슬롯=s, 분자=r['L2분자'][:60], 후각분류=kind, 탄소수=carbon if carbon else "",
                    냄새서술=desc, OR_1=lst[0], OR_2=lst[1], OR_3=lst[2],
                    OR_4=lst[3] if len(lst)>3 else "", OR클래스=cls,
                    확립수용체=rec, 상태=("확립" if rec else ("미확립" if kind=="O" else "해당없음")),
                    방향=("우주→몸" if (s%2) else "몸→우주")))
w=csv.DictWriter(open('/home/user/tool-results/um/olfaction_128.csv','w',newline=''),fieldnames=list(out[0].keys()))
w.writeheader(); w.writerows(out)
from collections import Counter
c=Counter(x['후각분류'] for x in out)
print("분류:",dict(c))
print("단일 냄새물질:",c['O'],"= ",round(c['O']/128*100,1),"%")
print("OR 배정:",sum(1+ (1 if x['OR_4'] else 0) for x in out))
print("확립 수용체 행:",sum(1 for x in out if x['확립수용체']))
print("탄소 사다리:",sorted((x['탄소수'],x['슬롯']) for x in out if x['탄소수']))
print("O 슬롯:",sorted(x['슬롯'] for x in out if x['후각분류']=='O'))
