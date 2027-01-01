import math
W,H=2800,1560
rows=[
 ('신경',[
   ('척수 신전반사','근방추 Ia → α운동뉴런','0.025 s',-1.60),
   ('회피 굴곡반사','통각 구심 → 다중연접 → 굴근','0.075 s',-1.12),
   ('동공 반사','망막 → 중뇌 → 동공괄약근','0.2 s',-0.70),
   ('연하 반사','인두 기계수용 → NTS → CPG','1 s',0.00),
   ('화학수용 호흡','혈중 CO₂ → 연수 → 횡격막','2 s',0.30),
   ('압수용체 반사','경동맥동 → NTS → 미주','8 s',0.90),
 ]),
 ('체액·면역',[
   ('보체 증폭','C3bBb 양성 루프 + C1 억제','60 s',1.78),
   ('인슐린-포도당','췌장 → 간·근육 흡수','15 min',2.95),
   ('HPA축','CRH → ACTH → 코르티솔 음성피드백','20 min',3.08),
   ('갑상선축','TRH → TSH → T4','3일',5.40),
 ]),
 ('물리·화학·천체',[
   ('완충 평형','HCO₃⁻ + H⁺ ⇌ H₂CO₃','1 ms',-2.20),
   ('생태 되먹임','포식자-피식자 (Lotka-Volterra)','1년',7.50),
   ('규산염 풍화 항온','풍화 ↑ → CO₂ ↓ → 온도 ↓','10⁵년',12.50),
   ('항성 평형','자체중력 ⇌ 기체압','10⁶년',13.50),
 ]),
]
col={'신경':'#2563eb','체액·면역':'#059669','물리·화학·천체':'#7c3aed'}
lo,hi=-2.6,14.0
x0,x1=880,2580
def X(l): return x0+(l-lo)/(hi-lo)*(x1-x0)
yroot=760
parts=[f'<rect width="100%" height="100%" fill="#f8fafc"/>',
 f'<text x="80" y="70" font-size="32" font-weight="800" fill="#0f172a">사각지대 트리: 반사와 그 동형 루프 14개</text>',
 f'<text x="80" y="104" font-size="15" fill="#475569">지연 τ를 로그축에 올렸다. 0.001초부터 10⁶년까지 15자릿수. 128칸 표에는 이 축이 하나도 없다.</text>']
# axis
parts.append(f'<line x1="{x0}" y1="150" x2="{x1}" y2="150" stroke="#94a3b8" stroke-width="2"/>')
for d in range(-2,15,2):
    x=X(d)
    parts.append(f'<line x1="{x:.1f}" y1="144" x2="{x:.1f}" y2="156" stroke="#94a3b8" stroke-width="2"/>')
    lab = f'10^{d} s' if d>=0 else f'10^{d} s'
    parts.append(f'<text x="{x:.1f}" y="136" text-anchor="middle" font-size="12" fill="#64748b">10<tspan baseline-shift="super" font-size="9">{d}</tspan> s</text>')
parts.append(f'<text x="{x0-20}" y="136" text-anchor="end" font-size="13" font-weight="700" fill="#334155">지연 τ (로그)</text>')
# root
parts.append(f'<rect x="120" y="{yroot-46}" width="200" height="92" rx="12" fill="#0f172a"/>')
parts.append(f'<text x="220" y="{yroot-10}" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">반사 사각지대</text>')
parts.append(f'<text x="220" y="{yroot+14}" text-anchor="middle" font-size="12" fill="#93c5fd">표 열 0개</text>')
parts.append(f'<text x="220" y="{yroot+32}" text-anchor="middle" font-size="11" fill="#f59e0b">구심로·중추·원심로 없음</text>')
# branches
by={'신경':300,'체액·면역':760,'물리·화학·천체':1220}
for b,y in by.items():
    parts.append(f'<line x1="320" y1="{yroot}" x2="520" y2="{y}" stroke="{col[b]}" stroke-width="2.5" opacity=".7"/>')
    parts.append(f'<rect x="520" y="{y-30}" width="230" height="60" rx="10" fill="{col[b]}"/>')
    n=sum(len(v) for k,v in rows if k==b)
    parts.append(f'<text x="635" y="{y-4}" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">{b}</text>')
    parts.append(f'<text x="635" y="{y+16}" text-anchor="middle" font-size="11" fill="#e2e8f0">{n}개 루프</text>')
# leaves
yi=200
for b,items in rows:
    for name,mech,tau,lg in items:
        x=X(lg)
        parts.append(f'<line x1="750" y1="{by[b]}" x2="{x:.1f}" y2="{yi}" stroke="{col[b]}" stroke-width="1.4" opacity=".55"/>')
        parts.append(f'<circle cx="{x:.1f}" cy="{yi}" r="9" fill="{col[b]}" stroke="#fff" stroke-width="2"/>')
        flip = x>2180
        lx = (x-18) if flip else (x+18)
        an = 'end' if flip else 'start'
        parts.append(f'<text x="{lx:.1f}" y="{yi-3}" text-anchor="{an}" font-size="13.5" font-weight="700" fill="#0f172a">{name}</text>')
        parts.append(f'<text x="{lx:.1f}" y="{yi+13}" text-anchor="{an}" font-size="10.5" fill="#475569">{mech}</text>')
        parts.append(f'<text x="{lx:.1f}" y="{yi+26}" text-anchor="{an}" font-size="10.5" fill="#b91c1c">τ={tau} · 표 열 없음</text>')
        yi+=92
# bottom note
parts.append(f'<rect x="120" y="1420" width="2540" height="110" rx="12" fill="#fff" stroke="#e2e8f0"/>')
parts.append(f'<text x="150" y="1452" font-size="14" font-weight="700" fill="#0f172a">빠진 자리가 정확히 무엇인가</text>')
parts.append(f'<text x="150" y="1476" font-size="12.5" fill="#334155">반사궁은 4요소다: 수용기 → 구심로 → 중추 → 원심로 → 효과기. 128칸 표에는 수용기·효과기만 있고 구심로·중추·원심로가 없다. 그래서 되먹임 이득(gain)도 지연(τ)도 계산되지 않는다.</text>')
parts.append(f'<text x="150" y="1500" font-size="12.5" fill="#334155">이득이 1보다 크면 발산, 1보다 작으면 수렴한다. 14개 루프 중 13개는 이득 &lt; 1 수렴 루프이고, 보체 증폭만 조건부 양성(C1 억제가 걸려 있을 때)이다. 표에 이 부호가 없다.</text>')
parts.append(f'<text x="150" y="1518" font-size="11.5" fill="#94a3b8">자료: 생리학·면역학·지구화학 교과 수준 값. τ는 대표값이고 개체차가 있다.</text>')
out=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Noto Sans KR, Apple SD Gothic Neo, Malgun Gothic, sans-serif">'+'\n'.join(parts)+'</svg>'
open('ref_tree.svg','w',encoding='utf-8').write(out)
print('bytes',len(out))
import xml.dom.minidom as m; m.parseString(out.encode()); print('xml ok')
