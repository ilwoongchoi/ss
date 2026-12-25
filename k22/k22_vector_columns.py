# -*- coding: utf-8 -*-
"""벡터그룹·벡터계열·벡터구분 3열을 벡터태그 하나에서만 결정론적으로 재생성한다.
원칙: 원문 태그(벡터태그)는 절대 고치지 않는다. 표기 흔들림만 별칭표로 흡수한다.
비나라 표식 5종(women·subsaharan·sucrose·redhead·빈칸)은 벡터가 아니므로 그룹/계열을 '—'로 비운다.
"""
import csv, collections

ALIAS={'france':'france','+france':'france','french':'france','프랑스':'france',
 'germany':'germany','독일':'germany','helvetti':'helvetti',
 '영국':'uk','uk':'uk',
 'sweden':'sweden','poland':'poland','ukraine':'ukraine',
 'russia':'russia','러시아':'russia','belorussia':'belorussia',
 'turkey':'turkey','turks':'turkey','터키':'turkey',
 'lebanon':'lebanon','lebannon':'lebanon','레바농':'lebanon',
 'yemen':'yemen','예맨':'yemen','oman':'oman','오만':'oman',
 'morocco':'morocco','morroco':'morocco','armenia':'armenia'}
FAM={'france':'R1b','germany':'R1b','helvetti':'R1b','uk':'R1b',
 'sweden':'R1a-I1','poland':'R1a-I1','ukraine':'R1a-I1','russia':'R1a-I1','belorussia':'R1a-I1',
 'turkey':'J1-J2','lebanon':'J1-J2','yemen':'J1-J2','oman':'J1-J2',
 'morocco':'E1b1b-G2a','armenia':'E1b1b-G2a'}
MARK={'women':'women','woman':'women','subsaharan':'subsaharan','sucrose':'sucrose','redhead':'redhead','':'빈칸'}

rows=list(csv.DictReader(open('K22_MASTER_FULL_128.csv',encoding='utf-8')))
H=list(rows[0].keys())
changed=[]
for r in rows:
    t=r['벡터태그'].strip(); tl=t.lower()
    if t=='' or tl in MARK:
        g,f,cls='—','—','비벡터'
    else:
        key=ALIAS.get(t) or ALIAS.get(tl)
        if key is None: raise SystemExit('미정의 태그: %r'%t)
        g,f,cls=key,FAM[key],'15벡터'
    for col,val in (('벡터그룹',g),('벡터계열',f),('벡터구분',cls)):
        if r[col]!=val: changed.append((r['슬롯'],col,r[col],val)); r[col]=val

w=csv.DictWriter(open('K22_MASTER_FULL_128.csv','w',encoding='utf-8',newline=''),fieldnames=H)
w.writeheader(); w.writerows(rows)

print('변경 셀',len(changed))
for c in changed[:8]: print('  ',c)
print('구분',collections.Counter(r['벡터구분'] for r in rows))
print('계열',collections.Counter(r['벡터계열'] for r in rows))
print('그룹수',len(set(r['벡터그룹'] for r in rows)),'| 벡터그룹',sorted(collections.Counter(r['벡터그룹'] for r in rows if r['벡터그룹']!='—').items(),key=lambda x:-x[1]))
print('열수',len(H),'행',len(rows))
