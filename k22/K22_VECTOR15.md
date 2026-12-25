# K22 15벡터 = 나라 벡터 (원장 태그 정규화 확정)

> 정정: 이전에 "19그룹, 사용자 메모와 불일치"라고 보고한 것은 내 집계 오류다.
> 태그를 나라 이름과 비나라 표식으로 갈라야 했는데, 전부 한 통에 세었다.

## 1. 15벡터 (나라 이름 태그 15개)

| 벡터 | 행수 | 슬롯/나라 |
|---|---|---|
| **ukraine** | 13 | 25:peru, 52:albania, 81:mongolia, 83:ukraine, 85:canada, 97:uzbekhistan, 99:kyrgyz, 102:croatia, 108:kazakhstan, 111:Uruguay, 115:tajikistan, 120:macedonia, 124:australia |
| **turkey** | 12 | 19:korean, 23:jordan, 30:angola, 34:nigeria, 36:andam, 39:Turkey, 66:venezuela, 79:burkina, 87:israeli, 89:tuvalu, 96:qatar, 107:bulgaria |
| **oman** | 11 | 6:paraguay, 12:oman, 26:chile, 32:brazil, 49:dubai, 114:syria, 116:polynesia, 121:vietnamese, 123:sri, 126:chad, 128:bhutan |
| **germany** | 9 | 2:latvia, 8:nepal, 20:german, 38:algeri, 44:philipines, 54:austria, 82:finland, 94:japanese, 112:scot |
| **helvetti** | 9 | 4:cambodia, 18:trinidad, 22:Deccan, 24:guyana, 27:lithuania, 31:turkmenistan, 45:sami, 58:slovakia, 92:taiwan |
| **lebanon** | 8 | 5:singapore, 41:america, 62:georgia, 84:serbia, 109:columbia, 113:assam, 117:lebanon, 125:afghan |
| **yemen** | 8 | 11:cote, 16:romania, 21:myanmar, 64:malaysia, 71:yemen, 88:namibia, 93:uganda, 127:zambia |
| **uk** | 8 | 42:papua, 53:Azerbaijan, 57:nicobar, 60:english, 65:indonesia, 73:guangdong, 100:bangladesh, 105:india |
| **armenia** | 6 | 1:south, 33:brunei, 50:senegal, 56:armenia, 70:bolivia, 74:ghana |
| **france** | 6 | 9:french, 68:libya, 69:rhode island, 72:italian, 86:Pakistan, 95:ecuador |
| **sweden** | 6 | 28:norway, 37:iran, 48:tanzania, 75:portuguese, 91:swede, 122:iceland |
| **russia** | 6 | 29:madagascar, 43:iraq, 61:sierra, 76:mexico, 103:Russia, 104:haiti |
| **morocco** | 5 | 10:egypt, 13:dane, 46:ethiopeia, 47:morocco, 118:mozambique |
| **poland** | 1 | 55:polish |
| **belorussia** | 1 | 106:belorussia |

15벡터 합계 = **109행**.

## 2. 비나라 표식 (벡터 아님, 5종)

| 태그 | 행수 | 슬롯/나라 |
|---|---|---|
| women | 8 | 3:estonia, 15:niger, 17:dutch, 35:cossacks, 40:spanish, 77:ireland, 90:chinese, 119:moai |
| subsaharan | 4 | 51:Rwanda, 59:kenya, 63:bosnia, 80:mali |
| sucrose | 4 | 67:tunisia, 78:saudi, 98:mauritania, 110:slovenia |
| (빈칸) | 2 | 7:greece, 14:cameroon |
| redhead | 1 | 101:thai |

비나라 표식 합계 = **19행**. 15벡터 109 + 비나라 19 = **128행** (128 전수).

해석: `women`/`redhead` = 성별 축, `sucrose` = 거짓 축(음식 벡터), `subsaharan` = 지리 하위축, 빈칸 2행. 이 5종은 나라 벡터 그룹이 아니므로 15에서 빠진다.

## 3. 표기 정규화 규칙 (내가 합친 것, 근거 명시)

| 원문 표기 | 통합 |
|---|---|
| +france | france |
| french | france |
| lebannon | lebanon |
| morroco | morocco |
| turks | turkey |
| woman | women |
| 독일 | germany |
| 러시아 | russia |
| 레바농 | lebanon |
| 영국 | uk |
| 예맨 | yemen |
| 오만 | oman |
| 터키 | turkey |
| 프랑스 | france |

임의 통합 금지 원칙에 따라, 위 규칙은 같은 나라의 표기 변형(대소문자·한글·오타·접두 +)만 합쳤다. 서로 다른 나라를 합친 것은 없다. `helvetti`(핀란드 속어)와 `belorussia`는 원문 표기 그대로 별도 벡터로 둔다.

## 4. 낙하선을 15벡터로 다시 읽으면 (이게 내가 놓친 것)

| 정류장 | 슬롯 | 나라 | 벡터 |
|---|---|---|---|
| 113 | 113 | assam | **lebanon** |
| 4 | 4 | cambodia | **helvetti** |
| 126 | 126 | chad | **oman** |
| 28 | 28 | norway | **sweden** |
| 29 | 29 | madagascar | **russia** |
| 43 | 43 | iraq | **russia** |
| 49 | 49 | dubai | **oman** |

**차드(oman) = 두바이(oman), 마다가스카르(russia) = 이라크(russia).**
낙하선 3정류장과 5정류장이 외핵대류 엔진 두 행과 **같은 벡터 그룹**이다. 즉 아쌈→업쿼크가 외핵대류를 통과한다는 연결은 표 안에 있었고, 태그 열을 조인하지 않아서 내가 못 본 것이다.
아쌈(lebanon)과 마다가스카르(russia)는 서로 다른 벡터다. 그래서 둘을 잇는 것은 같은 그룹 공명이 아니라 낙하선 열의 1/5→5/5 순서이고, 엔진은 차드(oman)·마다가스카르(russia) 쪽에 같은 그룹으로 붙어 있다.

## 5. 현재 내가 그리는 그림

- 점 = 128행 각각 (좌표는 `K22_XYZ_128.csv`의 X/Y/Z).
- 색 = 위 15벡터. 이 축을 이전 그림들에서 아예 안 썼다.
- 선 = 낙하선 1/5→5/5, 엔진(이라크·두바이)은 같은 벡터 그룹으로 붙는다.
- 즉 이전 그림은 "행 128개" 그림이었고, 15벡터 그림이 아니었다. 이 문서가 그 축을 복구한 것이다.
