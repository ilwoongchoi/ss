# K22 통합 마스터 감사 — 128행 × 50열

앵커: `K22_22BIT_ANCHOR.csv` (업로드 xlsx 원본 그대로, 22비트 16열)
레이어·약리: `thetable_master_128.csv` (27열) — 벡터 xlsx 32열과 슬롯 127/128 일치(불일치는 슬롯 93 하나, 이미 복구)
22비트 보완: 슬롯 22·39·51·53·58·69·86·103·111 (앵커 공백 9행)은 `K22-master-128-filled.csv`에서 채움. 나머지 119행은 앵커·filled 값 완전 일치.

## 감사 결과 (재계산, 128/128)

| 항목 | 결과 |
|---|---|
| 행 × 열 | 128 × 46 |
| K22 주소식 `4096·K10+512·g+16·h+2·m+c` | 128/128 |
| K22 값 유일성 | 128/128 (중복 0) |
| 게이트 b11 = (g≥4) | 128/128 |
| 게이트 b12 = (g≥3) | 128/128 |
| 게이트 b13 = (g≥7) | 128/128 |
| 개체키 K10 = 복합키 등장 순번 | 128/128 |
| 복합키 = MBTI×성별×혈액형×w×deceit×시간 | 127/127 원본 대조 일치 (슬롯93은 규칙으로 생성) |
| w성별·self-deceit·과거/현재 파생 규칙 | 원본 127행 대조 불일치 0 |
| 앵커 ↔ 마스터 나라/암석/토양/시간/원소/입자 | 128/128 |

## 남은 빈칸 4개 (원본에 값 없음, 지어내지 않음)

- 슬롯 42 · 토양(L4)
- 슬롯 91 · 토양(L4)
- 슬롯 103 · 토양(L4)
- 슬롯 117 · 토양(L4)

## 이번에 고친 것

1. 슬롯 93 컬럼 밀림 (24필드 → 27필드). 원본 노트 `0bd1110c` 94행 `17:15, Zr(40), INFJ_B_M, KISS1R, 키스펩틴-54, 폐기입자 Q-ball, 처리` 대조. L4 아이덴티파이어는 전 127행 패턴(`MBTI rh+ 이형`)으로 채움.
2. 슬롯 93 22비트: K10=92, g=0, h=E1b1a=2, m=000, c=0 → K22=376864. `K22-master-128-filled.csv`의 376864와 독립 일치.
3. 슬롯 69 분자/나라 스왑: `rhode island`가 생화학 칸, `caffeine`이 나라 칸에 뒤바뀌어 있었다. 생화학=caffeine, 나라=rhode island로 정정. 근거: g=3(41~51.75°N) — Rhode Island 41.8°N, caffeine은 위도가 없다. 두 xlsx 모두 같은 스왑 상태였다.


## 루트 좌표 (이번 추가)

표 끝 4열: `밤축정류장` / `주간루프정류장` / `낙하선` / `루트`

**밤축 4정류장** (K22_SPACE_COORDINATES §3)
1 → 슬롯9 프랑스 01:30 Co·sulfur_iron_complex
2 → 슬롯10 이집트 01:41 Dy·glp1.q_bar (포털)
3 → 슬롯127 잠비아 02:15 탄산염+자기단극자
4 → 슬롯16 루마니아 02:48 피언

**주간루프 17정류장** (§4) — 정류장 번호, 괄호는 표에서 실제 확인한 표지

1 english/co2.out0 · 2 cossacks/actomyosin · 3 austria/heme · 4 america/sulfur_iron_complex · 5 georgia/ferritin.out0 · 6 uganda/amylose · 7 tuvalu/magnetite · 8 taiwan/ferritin.out1 · 9 qatar/caco3 · 10 kyrgyz/heme · 11 bulgaria/craton · 12 zambia/단극자+탄산칼륨 · 13 egypt/glp1 · 14 french/Co+sulfur_iron · 15 romania/피언 · 16 macedonia/plasmariton+ferritin · 17 canada/Ho+actomyosin+orthophosphate

17/17 정류장 나라·표지 일치. 밤축 4행 중 3행(9·16·127)이 루프 위에도 있어 `밤축+주간루프 교차`, 문짝 Dy⇄Ho가 있는 이집트(10)만 `포털`.

**낙하선**: 슬롯113 아쌈(dropleton, 21:00)만 등재. 근거는 §3 문장. 주의 — §3은 아쌈을 `monazite`라 적었지만 표 113행 암석은 `rutile lebanon`이다. 표 값을 따랐고 문서 쪽은 미수정. 낙하선 종점 `업쿼크 최하층`은 표에 `심야 업쿼크` 그룹이 4행(29·57·70·125)이라 어느 행인지 특정 불가 → 비워둠.

## 공간좌표

각 행 마지막 열 = `(K10, g, h, m, c) · L1 → L2 → L3 → L4`. 한 슬롯이 4층에 수직으로 쌓이고 22비트 주소가 그 점의 좌표다.

## 8D·시간·포논 좌표 (이번 추가)

표 끝 5열: `8D차원` / `캐리어(b5-b7)` / `혈액형캐리어` / `t윈도우` / `포논8모드`

- b5-b7(혈액형×성별) → 8D 차원 전수 잠금 (UNIVERSE_22BIT_STRUCTURE_FINAL §3): A여=gamma(photon), A남=nu(w_boson), B여=r(neutrino), B남=p(higgs), O여=s(quark), O남=d(tau), AB여=h(gluon), AB남=g(muon). 결과: **8차원 × 16행 = 128, 정확히 균등 분할** (2^3이 꽉 참).
- 혈액형 캐리어 원점 (§2 b5-b6): A=양전자 공간, B=중성자 공간, O=중성자 물질, AB=양전자+중성자.
- t윈도우 (§12 토로이드): 0-3 AB스파크(Sun/proton r+s) / 3-9 A축적(Earth/photon γ+h) / 9-15 O저장(Moon/z p+nu) / 15-21 B극한(CoMag/w+gluon g+γ) / 21-3 AB랩(Barnard/quark+higgs g+d).
- 포논 8모드 (§10 교반 연산자 기저): bulk LO=Fe/41, bulk LA=Ca/51, bulk TA=K/96, bulk TO=Xe/110, surface LA=Cr/92, surface TA=No/102, surface LO=Ga/105, surface TO=Cd/107 — **8/8 행 등재**.
