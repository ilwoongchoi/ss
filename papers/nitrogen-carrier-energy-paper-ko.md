# 엔지니어링 미생물 컨소시엄에서 일산화질소를 공유 화폐로 쓰는 설계 프레임워크

**논문 유형: 가설 및 설계 프레임워크. 모든 예측은 검증 가능한 가설로 제시되며, 실험 결과는 주장하지 않는다.**

---

## 초록

질소 오염과 황화물 독성은 보통 별개의 공학 문제로 다뤄진다. 이 프레임워크는 둘을 하나의 제어 문제의 두 등록부로 본다: 산화환원 활성 작은 분자들을 농도 창 안에 유지하면서 미생물 컨소시엄이 원소 루프를 닫는 것. 세 부분으로 구성된다. 첫째, 일산화질소(NO)를 질소 루프의 작업 화폐로 다룬다. NO는 탈질의 대사 중간체이고, 세균의 신호 분자이며, 인간 세포에서 정의된 농도 창을 가진 신호 분자다(나노몰에서 sGC 활성화, 마이크로몰에서 CcO 억제). 둘째, 황화수소(H₂S)를 황 루프의 안전 게이지로 다룬다. 셋째, 컨소시엄을 분업 시스템으로 설계한다. 각 구성원이 하나의 일만 수행하는데, 대사 분업이 미생물 군집의 안정화 요인으로 문헌에 보고되어 있기 때문이다. 14개 기능 구성원, 19개 물질·신호 연결, 5단 반응조 구현, 교대 레독스 페이스에서 길드별 활성을 유리하게 하되 배타적 페이스 배정을 보장하지 않는 조수 운전 스케줄을 명시한다. 다섯 개의 반증 가능한 예측(탈질균 제거, 인간 세포로의 NO 이동, 근적외선에 의한 CcO 결합 NO 조절, 질소 폐쇄의 디아즈트로프 의존, 황화물 창의 SOB 의존)을 제시한다. 이 프레임워크는 실험실·파일럿 테스트를 위한 설계 명세서이지, 검증된 공정이 아니다.

**키워드:** 일산화질소; 탈질; 아남목스; 미생물 컨소시엄; 항상성; 인공습지; 조수 운전; 황화물 창; 광생체조절; 질소 폐쇄

---

## 1. 서론

폐수에서 제거된 질소는 보통 N₂로 방출되어 고정에 투입된 에너지와 물질을 회수하지 못하고, 슬러지에 남은 질소는 소각·매립된다. 동시에 혐기 단계에서 생긴 황화물은 규제할 상태 변수가 아니라 제거할 유해물로 다뤄진다. 두 문제는 같은 구조를 공유한다: 산화환원 활성 분자가 기능 농도 범위 밖으로 축적되고, 원소 루프가 닫히지 않는다.

필요한 구성 요소를 이미 기술하는 두 문헌이 있다. 첫째, NO는 포유류 세포에서 잘 확립된 신호 분자다. 낮은 농도에서 sGC를 활성화하고[1–3], 높은 농도에서 heme 중심 경쟁 결합과 구리 중심 비경쟁 결합으로 CcO를 억제한다[4–6]. 근적외선이 CcO의 NO 결합을 조절한다는 보고도 있다[7–9]. 둘째, NO는 탈질의 대사 중간체이자 세균의 신호 분자로, 바이오필름 형성과 집단 행동을 조절한다[10–12]. 같은 분자가 보통 따로 연구되는 세 맥락, 인간 세포 신호·세균 신호·질소 대사에 동시에 등장한다.

이 논문은 이 세 맥락을 하나의 시스템으로 설계할 수 있다고 주장한다. 설계 목표는 특정한 의미의 항상성이다: 모든 구성 요소가 맡은 일만 수행하고, 유계 주기 입력 아래 루프가 닫힌 상태를 유지하는 것. 대사 분업은 미생물 군집의 안정화 요인으로 보고되어 있어[21,22], 일 배정을 공학적 변수로 다룰 근거가 된다.

이 논문은 설계 프레임워크다. 구성원, 연결, 구현, 반증 가능한 예측을 명시한다. 새 실험 데이터는 보고하지 않는다.

## 2. 화폐-창 프레임워크

### 2.1 질소 루프의 작업 화폐로서의 NO

질소 루프를 두 상태의 화폐 시스템으로 기술한다: 캐리어 상태와 뱅크 상태. 캐리어 상태는 NO와 그 직전 물질들이고, 뱅크 상태는 N₂다. N₂의 삼중결합(945 kJ/mol) 때문에 인출은 생물학적 질소고정에 의해서만 가능하다.

| 상태 | 종 | 프레임워크에서의 역할 |
|---|---|---|
| 캐리어 | NO | 신호·대사 중간체. 농도 창 안에서만 기능 |
| 경유지 | N₂O | 온실가스 벌금이 붙은 중간체. 감시 누출 지점 |
| 계단 | NO₂⁻, NO₃⁻ | 미생물 대사의 진입 통화. 축적 = 공정 실패 |
| 종착 | NH₄⁺ | 고정질소 산물 |
| 뱅크 | N₂ | 대기 저장. 인출은 디아즈트로프만 가능 |

여기서 세 구분이 필요하다. 첫째, N₂ 방출 자체가 오염은 아니다. 오염은 반응성 질소(질산염, N₂O, 암모니아)가 회수 없이 일방향으로 방출되는 것이다. 둘째, N₂ 뱅크의 인출은 두 경로로 일어난다: 생물학적 질소고정(디아즈트로프, 자연계의 지배적 경로[23])과 산업적 하버-보시 고정. 이 프레임워크는 반응조 내부의 생물학적 경로를 다루고, 산업 경로는 시스템 경계의 일부다. 셋째, "폐쇄"는 명시된 시스템 경계에 대해서만 정의된다. 반응조 경계는 포집된 헤드스페이스를 포함한다. 대기로 빠져나간 N₂에는 물리적 귀환 경로가 없으므로, 진정한 폐쇄 기체 루프에는 헤드스페이스 포집과 재순환이 필요하고, 고정질소는 바이오매스 무기화(19번 간선)를 통해 NH₄⁺ 풀에 귀환한다. 기체 재순환이 없으면 기체 경계에서 루프는 개방이며, 프레임워크는 포집된 시스템에 한해서만 폐쇄를 주장한다.

### 2.2 인간 세포에서의 NO 창

NO는 나노몰 농도에서 sGC를 활성화해 cGMP를 생산하고[1–3], 마이크로몰 농도에서 CcO와 호흡을 억제한다[4–6]. 프레임워크는 이를 제어 명세로 다룬다: 인간 세포 노출용 유출수는 NO를 신호 범위 안에 유지해야 한다. 근적외선 조사가 CcO의 NO 억제를 줄인다는 보고[7–9]는 후보 제어 입력으로만 사용한다. 확립된 액추에이터가 아니다.

### 2.3 안전 게이지로서의 H₂S 창

H₂S는 저농도에서 신호 분자이고 고농도에서 CcO 억제제다[19,20]. 황산화균(SOB)이 반응조에서 이 창을 유지한다. 프레임워크는 황에 게이지 역할, 질소에 화폐 역할을 배정한다. 두 기제는 별개이며 따로 검증한다(P5).

## 3. 길드 설계: 기능 구성원

컨소시엄을 14개 기능 역할로 명시한다. 각 역할은 **주기능(primary functional role)**으로 정의한다. 미생물은 보조 대사 경로를 일상적으로 가지며, 프레임워크는 그 존재를 부정하지 않는다. 설계 조건에서 하나의 역할이 지배적으로 발현된다고 가정할 뿐이다. 두 역할은 보조로 표시한다: 제거해도 화학적 폐쇄는 깨지지 않지만 에너지 회수(10번) 또는 장기 개체수 감쇠(13번)가 사라진다.

| # | 구성원 | 일 | 없을 때 |
|---|---|---|---|
| 1 | 발효균 | 유기물 → H₂, 아세테이트 | 하류 기아 |
| 2 | 수소영양균 | H₂ 소비 | 발효 정지 |
| 3 | 메탄생성균 | CO₂ + 4H₂ → CH₄ | 탄소 하류 미회수 |
| 4 | 호기성 메탄영양균 | 산화 구역에서 O₂로 CH₄ 산화 | 산화 구역에서 CH₄ 일방 누출 |
| 5 | 황산환원균(SRB) | SO₄²⁻ → H₂S | 황 하류 단절 |
| 6 | 황산화균(SOB) | H₂S → S⁰/SO₄²⁻; 황화물 창 유지 | H₂S 독성, 미폐쇄 루프 |
| 7 | 암모늄산화균(AOB) | NH₄⁺ → NO₂⁻ | 아남목스 기아 |
| 8 | 아남목스균 | NH₄⁺ + NO₂⁻ → N₂ (효소 결합 NO 경유) | 자유 NO/N₂O 없는 질소 폐쇄 불가 |
| 9 | 탈질균 | NO₃⁻ → NO → N₂O → N₂ | 자유 NO/N₂O 축적. 중심 위험 구성원 |
| 10 | 철환원균(Geobacter), **보조** | Fe³⁺ → Fe²⁺; 전도성 바이오필름·나노와이어를 통한 전자 회수[25,26] | 철 폐쇄는 화학으로도 일어남. 에너지 회수만 상실 |
| 11 | 광합성체+디아즈트로프 | O₂ 생산; N₂ 고정. O₂/질소고정효소 분리 명시 필요(아래 참조) | O₂ 없음; 질소 일방 방출 |
| 12 | 인간 세포 생체영향 평가(컨소시엄 구성원이 아닌 평가 체계) | 작업자의 폐기물 입력; 측정; 세포 기반 분석 | 루프 기원·측정 없음 |
| 13 | 포식자, **보조** | 하향 개체수 제어 | 장기 운전 시 폭발-붕괴 진동 |
| 14 | ANME(혐기성 메탄영양 고세균) | 혐기 구역에서 CH₄ 산화, SRB와 세포간 전자 전달로 결합[17,18] | 혐기 구역에 CH₄ 축적 |

NO는 이 프레임워크에서 세 역할을 가진다. **생산자**(탈질균의 Nir, 인간 세포 계면의 NO 합성효소), **소비자**(NO를 N₂O로 환원하는 Nor, 그리고 아남목스균 — 아남목스에서 NO는 실제 대사 중간체다: NO₂⁻가 NO로 환원되고, NO가 하이드록실아민(NH₂OH)을 경유해 NH₄⁺과 결합해 하이드라진(N₂H₄)을 만든 뒤 하이드라진이 N₂로 산화된다[15]), **신호**(인간 세포의 sGC, 세균의 H-NOX 경로[10–12]). 따라서 8번은 누출 없는 우회가 아니라 컨소시엄 최대의 효소적 NO 싱크이고, 9번은 불균형 시 자유 NO·N₂O를 방출하는 구성원이다. 그 방출은 pH와 환원효소 균형에 의존한다는 것이 문헌화되어 있다[13,14]. 부분탈질-아남목스 조합이 활발한 공학 문헌인 이유가 바로 NO를 아남목스 싱크로 보내기 때문이다[14–16]. 중심 위험은 9번이 지고, 중심 소비는 8번이 진다.

11번 구성원은 산소 발생 광합성과 질소고정을 함께 담당하는데, 두 기능은 질소고정효소가 산소에 민감하기 때문에 생화학적으로 충돌한다. 설계는 문헌화된 분리 전략 중 하나를 요구한다: 공간적 분리(남세균의 이형세포), 시간적 분리(낮 광합성, 밤 질소고정), 또는 길드 분리(별도의 광합성체와 디아즈트로프 구성원)[24]. 실제 구현 시 어떤 전략을 쓰는지 파일럿 설계에 명시해야 하며, 프레임워크는 특정 전략을 전제하지 않는다.

## 4. 연결

연결은 방향과 되돌림 가능성을 가진 물질·신호 전달로 명시한다.

**하류(비가역):**
1. 관찰자 → 발효균: 유기 폐기물.
2. 발효균 → 수소영양균: H₂.
3. 발효균 → 메탄생성균: 아세테이트, H₂.
4. 수소영양균 → SRB, 탈질균: 환원력.
5. AOB → 아남목스: NO₂⁻(8번의 유일한 먹이).
6. 탈질균 내부 사다리: NO₃⁻ → NO → N₂O → N₂. 두 누출 지점에서 감시.

**상류(회귀 흐름):**
7. 아남목스 → 대기: N₂(뱅크 예금, 비가역).
8. 디아즈트로프 ← 포집 헤드스페이스: N₂ → NH₄⁺(뱅크 인출. 반응조 경계 안에서 유일한 *생물학적* 되돌림 간선. 헤드스페이스 N₂ 포집·재순환이 필요하며, 포집 없이는 N₂가 대기로 나가 기체 루프가 개방된다. 산업적 하버-보시 고정이 외부 대응물이다).
9. SRB → SOB: H₂S 확산. 황화물 창 안에서만 유효.
10. SOB → 인간 세포 계면: 창 유지(물질 전달이 아닌 제약의 전달).
11. ANME → SRB: 세포간 전자 전달, 메탄영양 컨소시엄에서 문헌화됨[17,18].
12. 메탄생성균 → 메탄영양균: CH₄.
13. 광합성체 → 전원: O₂.
14. 철환원균 → 산화 경계: Fe²⁺ 확산과 자발 산화. 이 폐쇄는 화학적이라 10번이 필요 없다.

**인간 세포 계면:**
15. 뉴런형 NO 합성: 탈분극 연계 Na⁺ 흐름과 NO 합성효소에 의한 아르지닌으로부터의 NO 생성.
16. NO → sGC: cGMP 생산(신호).
17. NO → CcO: 고농도에서 억제. 근적외선 조절은 후보 제어 입력[7–9].
18. 포식자 → 길드: 개체수에 대한 섭식 압력.

**폐쇄 간선:**
19. 바이오매스 → NH₄⁺: 죽거나 탈락한 바이오매스의 무기화가 고정질소를 반응조 안 암모늄 풀로 귀환시킨다. 기체 재순환 없이 고정질소 루프를 닫는 귀환 경로다.

설계 규칙: 하류 전달은 비가역이고, 회귀 흐름이 루프를 닫으며, 되돌림 간선(8번)은 디아즈트로프의 존재와 헤드스페이스 포집에 의존하고, 19번 간선은 바이오매스 경계에서 고정질소 루프를 닫는다.

## 5. 구현

### 5.1 반응조 열차

레독스 근사 순서(O₂ > NO₃⁻ > Fe³⁺ > SO₄²⁻ > CO₂)로 구성원을 배치한 5단 열차: (1) 발효+황산환원; (2) 황산화+부분질산화; (3) 아남목스+탈질; (4) 철환원(전자 회수 선택); (5) 디아즈트로프 포함 광합성 마감. 5단에는 11번 구성원의 O₂/질소고정효소 분리 전략을 명시한다. 이 순서는 설계 출발점이지 물리 법칙이 아니다. 실제로는 1단으로의 O₂ 유입, 질산화균에 대한 황화물 억제, 공유 바이오필름에서의 전자수용체 경쟁이 공간적으로 간섭하므로, 파일럿 트레이서와 물질수지 측정으로 검증하기 전에는 순서를 신뢰해서는 안 된다. full-scale 부분질산화/아남목스가 3년간 실증됐고[16], 조수습지(TFCW)가 질산화-탈질 결합으로 질소 제거를 달성한다[27–29].

### 5.2 조수 운전

침수(환원)상과 배수(호기)상이 한 용기에서 교대하여 각 페이스에서 길드별 활성을 유리하게 한다. 확립된 습지 운전 모드이며[27–29], 부지 제약이 있는 곳의 선호 구현이다. 프레임워크는 페이스 구조를 명시할 뿐 수치는 명시하지 않는다: 침수/배수 지속시간, 용존산소 목표치, ORP 제어 범위, 수리 체류시간, 질산화-탈질 전환 조건은 파일럿 규모에서 경험적으로 확정해야 할 설계 변수다.

### 5.3 공간 배치(선택 설계)

중력 공급 테라스 선이 자연 레독스 기울기의 수직 구조를 재현한다: 햇빛 광합성 테라스, SOB용 얇은 화학경계 밴드, 탈질균·AOB용 식재 조간대, SRB·메탄생성균용 따뜻한 어두운 웅덩이, 철 풍부 바닥층. 온천 매트가 유사한 수직 조직을 보인다[30,31]. 테라스 수·종·재료는 교체 가능하고, 레독스 순서와 창은 교체 불가다.

## 6. 반증 가능한 예측

- **P1.** 탈질균은 NO와 N₂O를 생산하기도 하고 소비하기도 한다(Nir은 NO 생산, Nor은 NO 소비와 N₂O 생산, NosZ는 N₂O 소비). 따라서 길드 전체 제거만으로는 축적의 부호를 예측할 수 없다. 세 개 군을 둔다: (i) 9번 완전 제외; (ii) Nor 선택적 억제; (iii) NosZ 선택적 억제. 프레임워크는 Nor 억제 시 자유 NO 축적, NosZ 억제 시 N₂O 축적을 예측한다. 비교 대상은 완전 길드 대조군, 완전 질소 물질수지(P4 정의)와 동일 온도 암대조군을 두어, 차이가 온도나 부하가 아닌 표적 기능에 기인함을 밝힌다.
- **P2.** 멸균 여과한 완전 길드 유출수에 노출된 인간 세포는 cGMP가 증가하고 CcO 활성은 제어 범위 안에 남는다. 고농도 NO 군은 cGMP 상승과 CcO 억제가 함께 나타난다. NO는 반응성이 높아 여과와 이동 중에 농도가 유지된다는 보장이 없으므로 설계에 포함한다: 세포 노출 직전 유출수의 실제 NO 농도 측정, NO 제거 음성 대조군, NO donor 양성 대조군, sGC 억제제 대조군, NO 효과와 산화물(아질산염·질산염) 효과를 분리하는 별도 군. 인간 세포 작업은 사전 윤리 승인이 필요하다.
- **P3.** 두 주장으로 분리해 따로 검증한다: (P3a) 근적외선 조사가 CcO 결합 NO를 감소시킨다[7–9]; (P3b) 같은 조사가 sGC 유래 cGMP를 증가시킨다. P3a는 문헌 지지, P3b는 독립적으로 증명해야 하며 P3a에서 저절로 따라나오지 않는다.
- **P4.** 시스템 경계를 미리 고정한다. 총질소 = 용존 무기 고정질소(NH₄⁺, NO₂⁻, NO₃⁻) + 용존 유기질소 + 입자성 유기질소 + 미생물 바이오매스 질소 + 포집 헤드스페이스의 기체 N₂·N₂O + NH₃ 휘발 + 슬러지·고형물 질소로 정의하고, 유입수와 유출수의 누적 질소량과 비교한다. 디아즈트로프 제외 군은 *고정*질소가 회복 없이 단조 감소하고 헤드스페이스 N₂ 방출이 그에 상응해 증가한다. 완전 군은 이 전체 정의 아래 10% 이내로 수지가 닫힌다.
- **P5.** SOB 제외 군은 황화물 창을 넘고 세포 측 CcO를 억제한다. 황 게이지와 질소 화폐가 별개 기제라는 주장을 검증한다.

## 7. 한계

1. 이 프레임워크는 실험 결과를 보고하지 않는다. 모든 가치는 P1–P5의 검증 가능성에 있다.
2. 인간 세포의 NO 창은 농도·맥락 의존적이다. P2는 프레임워크와 무관한 이유로 실패할 수 있다.
3. CcO 결합 NO의 근적외선 조절은 문헌 지지이나 효과 크기가 다양하다[7–9]. P3는 해석 전 용량-반응 특성화가 필요할 수 있다.
4. 장기 컨소시엄 안정성은 군집 동역학이 지배한다. 포식자(13번)가 보조인 이유가 이것이다: 필요성이 화학이 아니라 시간에 있다.
5. 마이크로코즘에서 습지로의 규모 확장에는 수문학적 교란이 포함된다. 파일럿 검증이 현장 주장에 선행한다.

## 8. 결론

이 프레임워크는 NO를 설계된 질소 루프의 작업 화폐로, H₂S를 황 안전 창의 게이지로 다룬다. 구성원, 연결, 운전 스케줄이 명시된 분업 컨소시엄이 창을 유지한다. 모든 중심 주장은 반증 가능한 예측에 연결되어 있다. 이 프레임워크는 내부 정합성이 아니라 P1–P5로 성패가 갈린다.

---

## 선언

**저자 기여:** 단독 저자. 프레임워크 설계, 집필, 참조 정리.
**이해상충:** 없음.
**자금:** 없음.
**데이터 가용성:** 새 데이터 없음. 인용 데이터는 모두 참조 문헌에 있음.
**윤리:** 이 원고를 위해 인간·동물 실험을 수행하지 않았다. P2는 제안 작업이며 사전 윤리 승인이 필요하다.

## 참조

1. Pirahanchi Y, Dimri M. Biochemistry, Guanylate Cyclase. StatPearls, NCBI Bookshelf. https://www.ncbi.nlm.nih.gov/sites/books/n/statpearls/article-22458/
2. Cellular Factors That Shape the Activity or Function of Nitric Oxide-Stimulated Soluble Guanylyl Cyclase. PMC9914232. https://pmc.ncbi.nlm.nih.gov/articles/PMC9914232/
3. Physiological activation and deactivation of soluble guanylate cyclase. PMC6919197. https://pmc.ncbi.nlm.nih.gov/articles/PMC6919197/
4. Nitric oxide inhibition of respiration involves both competitive (heme) and noncompetitive (copper) binding to cytochrome c oxidase. PNAS. https://www.pnas.org/doi/epdf/10.1073/pnas.0506562103
5. On the mechanism and biology of cytochrome oxidase inhibition by nitric oxide. PMC534717. https://pmc.ncbi.nlm.nih.gov/articles/PMC534717/
6. Inhibition of cytochrome c oxidase in turnover by nitric oxide. PMC1136241. https://pmc.ncbi.nlm.nih.gov/articles/PMC1136241/
7. Mechanisms and Mitochondrial Redox Signaling in Photobiomodulation. PMC5844808. https://pmc.ncbi.nlm.nih.gov/articles/PMC5844808/
8. Therapeutic photobiomodulation: nitric oxide and a novel function of mitochondrial cytochrome c oxidase. https://europepmc.org/article/MED/21356170
9. Effect of Red-to-Near Infrared Light and a Nitric Oxide Donor on the Oxygen Consumption of Isolated Cytochrome c Oxidase. PMC13193268. https://pmc.ncbi.nlm.nih.gov/articles/PMC13193268/
10. Towards Understanding the Molecular Basis of Nitric Oxide-Regulated Group Behaviors in Pathogenic Bacteria. PMC6487220. https://pmc.ncbi.nlm.nih.gov/articles/PMC6487220/
11. Insights Into Nitric Oxide Modulated Quorum Sensing Pathways. Front. Microbiol. 2019. https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2019.02174/full
12. Nitric Oxide Regulation of H-NOX Signaling Pathways in Bacteria. PMC5152592. https://pmc.ncbi.nlm.nih.gov/articles/PMC5152592/
13. Linking meta-omics to the kinetics of denitrification intermediates reveals pH-dependent causes of N₂O emissions and nitrite accumulation in soil. ISME J. https://www.nature.com/articles/s41396-021-01045-2
14. Alleviating nitrous oxide emission in partial denitrification via transition to a partial denitrification-anammox process. Water Res. https://www.sciencedirect.com/science/article/pii/S096085242600413X
15. Spectroscopic insights into the mechanism of anammox hydrazine synthase. PMC12607021. https://pmc.ncbi.nlm.nih.gov/articles/PMC12607021/
16. Full-scale mainstream partial nitritation/anammox process: A three-year demonstration for municipal wastewater treatment. Water Research X. https://www.sciencedirect.com/science/article/pii/S2589914725001185
17. Wegener G et al. Intercellular wiring enables electron transfer between methanotrophic archaea and bacteria. Nature 526, 587–590 (2015). doi:10.1038/nature15733.
18. Redox conduction facilitates direct interspecies electron transport in anaerobic methanotrophic consortia. Sci. Adv. https://www.science.org/doi/pdf/10.1126/sciadv.adw4289
19. Cytochrome c Reduction by H₂S Potentiates Sulfide Signaling. PMC6450078. https://pmc.ncbi.nlm.nih.gov/articles/PMC6450078/
20. Regulation of Mitochondrial Respiration by Hydrogen Sulfide. PMC10451548. https://pmc.ncbi.nlm.nih.gov/articles/PMC10451548/
21. Even allocation of benefits stabilizes microbial community engaged in metabolic division of labor. Cell Reports 2022. https://www.cell.com/cell-reports/fulltext/S2211-1247(22)01251-7
22. Insights into constructing a stable and efficient microbial consortium system. Chin. J. Chem. Eng. 2024. https://www.sciencedirect.com/science/article/pii/S1004954124002878
23. Impact of diazotrophs on marine food webs and the biological carbon pump. PMC12855157. https://pmc.ncbi.nlm.nih.gov/articles/PMC12855157/
24. Systems-level orchestration of oxygenic photosynthesis and nitrogen fixation in cyanobacteria. https://pubmed.ncbi.nlm.nih.gov/42929756/
25. Dissecting the Structural and Conductive Functions of Nanowires in Geobacter sulfurreducens Electroactive Biofilms. mBio 2022. https://journals.asm.org/doi/abs/10.1128/mbio.03822-21
26. Biofilm Biology and Engineering of Geobacter and Shewanella spp. for Energy Applications. Front. Bioeng. Biotechnol. 2021. https://www.frontiersin.org/journals/bioengineering-and-biotechnology/articles/10.3389/fbioe.2021.786416/full
27. Efficient nitrogen removal from mainstream sewage in tidal flow constructed wetlands. https://www.sciencedirect.com/science/article/pii/S138589472403523X
28. Enhanced nitrification–denitrification coupling for high-rate nitrogen removal in tidal flow constructed wetlands. Water Res. https://www.sciencedirect.com/science/article/pii/S0960852426016755
29. Nitrogen removal performance and bacterial community analysis of a multistage step-feeding tidal flow constructed wetland. Front. Water 2023. https://www.frontiersin.org/journals/water/articles/10.3389/frwa.2023.1128901/full
30. Distribution and Activity of Sulfur-Metabolizing Bacteria along the Temperature Gradient in Phototrophic Mats of the Chilean Hot Spring Porcelana. Microorganisms 2023. https://pmc.ncbi.nlm.nih.gov/articles/PMC10385741/
31. Vertical Distribution and Diversity of Phototrophic Bacteria within a Hot Spring Microbial Mat (Nakabusa, Japan). https://pmc.ncbi.nlm.nih.gov/articles/PMC6934398/