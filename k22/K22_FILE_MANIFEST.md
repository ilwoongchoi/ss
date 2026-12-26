# K22 파일 전수 목록 (매 턴 이걸 먼저 읽는다)

원칙: 파일 하나를 읽기 전에 이 목록을 보고, 이번 작업에 관련된 파일이 몇 개인지 먼저 센다.
한 파일만 읽고 끝내지 않는다. 관련 파일이 3개면 3개 다 읽는다.

## 0. 정본 위치 규칙 (2026-12-25)

- **표·감사·좌표의 정본은 `k22/` 한 곳뿐이다.** 리포 루트의 같은 이름 파일은 미러(CSV)이거나 포인터(MD)다.
- 루트 `K22_MASTER_FULL_128.csv` = `k22/` 판과 **같은 바이트**로 유지한다(구판 59열 → 62열 → **61열**).
- 루트 `K22_MASTER_FULL_AUDIT.md`·`K22_SPACE_COORDINATES.md` = 포인터(구판 "g=지질" 서술 차단).
- 폐기 표시된 파일은 읽지 말고 쓰지 않는다. 비교 목적 보존만.

## A. k22/ 정본 산출물 (31개)

| 파일 | 크기 | 줄 | 역할 |
|---|---|---|---|
| `K22_MASTER_FULL_128.csv` | 100KB | 129 | **정본 표** 128행 **61열** (`특수입자` 오염 열 삭제, §22) |
| `K22_XYZ_128.csv` | 12KB | 129 | 지구중심 XYZ 128행(유일 128/128, g=위도역산 열 포함) |
| `K22_COUNTRY_VECTOR_MAP.csv` | 11KB | 129 | 128행 나라→벡터 사전 |
| `K22_22BIT_ANCHOR.csv` | 18KB | 129 | 앵커 원본 22비트 16열 |
| `K22-master-128-filled.csv` | 19KB | 129 | 앵커 공백 9행(22·39·51·53·58·69·86·103·111) 채움 원장 — 640/640 마스터와 일치 |
| `K22_MASTER_FULL_AUDIT.md` | 33KB | 358 | **감사 정본** §1-§27 (열·빈칸·종점·오염 제거·원소 축·단면 층서·색 대수) |
| `K22_CLAIM_CHECK.md` | 5KB | 123 | 문서 주장 수치 자동 대조 결과(**117/117**) |
| `K22_ERRATA_xlsx_입자.md` | 4KB | 27 | 구 AI xlsx `입자` 열 오염 8건 격리·원값 보존 |
| `K22_VECTOR15.md` | 4KB | 84 | 15벡터 109행 전개 |
| `K22_BIT_BUDGET.md` | 4KB | 46 | 비트 예산 전수 계산(코어22 + 확장86, 원소 7비트 필요) |
| `k22_bit_budget.py` | 3KB | 60 | 비트 예산 생성기(표 열 고유값 실측) |
| `K22_VECTOR_SEMANTICS.md` | 8KB | 78 | 비벡터 표식 19행 + 미국(41) 4축 판독 |
| `K22_COQ_RULE.md` | 2KB | 42 | CoQ_연계 열 출처·규칙·커버리지(24/128, 유도 열) |
| `K22_SPACE_COORDINATES.md` | 3KB | 55 | g=위도 확정, 3D 좌표 규칙 |
| `K22_GEOLOGY_ROW_AUDIT.md` | 2KB | 48 | 암석×g 대조 — **구판, 폐기 배너** + 재계산 §3-4 |
| `K22_ELEMENT_GEOM.csv` | 8KB | 119 | 원소 기하 118행: Z·블록·주기·족·최외각(n,l)·Madelung 전자배치 |
| `k22_crosssection.py` | 13KB | 221 | 단면 생성기(원소 오비탈 단면·물 사슬·캐리어 링·운반 동사·색-파장) |
| `K22_CROSSSECTION.svg` | 88KB | 188 | 단면 5패널(§26) |
| `K22_SHEET_COLOR_LOGIC.md` | 6KB | 76 | **색 대수 스펙**: 셀 채움/테두리/분기 회전 8규칙 + 검산(§27) |
| `k22_color_logic.py` | 14KB | 246 | 색 대수 생성기(OKLab·파장→sRGB·12단계·T정션) |
| `K22_COLOR_PALETTE.csv` | 1KB | 14 | 채움 5색 + 입자 8색 hex |
| `K22_COLOR_PATH.csv` | 1KB | 13 | 12단계 경로: 채움·테두리·합성 hex, ΔE |
| `K22_COLOR_PATH.svg` | 15KB | 193 | 색 대수 4패널(팔레트·경로·T정션·규칙표) |
| `K22_APPEARANCE_AXES.md` | 6KB | 114 | **지각 채널 대장 스펙**: 원문 3624-3641 파싱·6축 접기·전수 거리(§28) |
| `k22_appearance.py` | 12KB | 210 | 채널 배정 생성기(OKLCH·CIELAB·NCS·HSV 좌표 + 거리 검산) |
| `K22_APPEARANCE_CHANNELS.csv` | 2KB | 16 | 15개체 × 17지각좌표 |
| `K22_APPEARANCE_FOLD.csv` | 1KB | 7 | 이름 19 → 독립축 6 |
| `K22_APPEARANCE_PROPOSAL.csv` | 2KB | 16 | 제안 배정(L 사다리 + 비색 분리) |
| `K22_APPEARANCE.svg` | 28KB | 250 | 지각 채널 3패널(스와치·소유권 격자·접기표) |
| `K22_DERIVATION.md` | 6KB | 118 | **5개 메인입자 파생 트리 스펙**: 간선 8 판정·두 층 색 가시성·콤프턴 대조(§29) |
| `K22_DERIVATION_TREE.csv` | 2KB | 14 | 부모→자녀 8 간선 + 메인 5, PDG 판정·BR |
| `K22_SPECTRAL.csv` | 2KB | 20 | 19입자 질량→콤프턴 파장→밴드→가시 |
| `K22_ASSIGNED_SPECTRAL.csv` | 2KB | 16 | 15개 배정색→우세파장(CIR)→밴드 |
| `K22_DERIVATION.svg` | 10KB | 60 | 파생 트리 + 판정 집계 |
| `K22_SPECTRUM.svg` | 8KB | 55 | log nm 축, 입자 파장 vs 배정색 |
| `K22_CYCLE24.md` | 7KB | 130 | **24시간 문자판 스펙**: 국면·5연산자·주기5 검정(§30) |
| `K22_CYCLE24.csv` | 8KB | 25 | 24칸 × 15열 |
| `K22_CYCLE24.svg` | 14KB | 70 | 이중 고리 문자판 + 국면 호 + 5연산자 |
| `k22_derivation.py` | 13KB | 300 | §29 재현 |
| `k22_cycle24.py` | 6KB | 160 | §30 재현 |
| `k22_derivation_svg.py` | 13KB | 290 | SVG 3종 생성 |
| `K22_VEC22_GLYPH_RULE.md` | 3KB | 49 | 글리프 규칙 = 22비트 물리 정의 판(현행) |
| `K22_FILE_MANIFEST.md` | 3KB | 66 | 이 목록 |
| `K22_ORBITAL_GLYPHS.svg` | 840KB | 6531 | 128개 오비탈 글리프 그리드(현행) |
| `K22_ORBITAL_DROPLINE.svg` | 43KB | 360 | 낙하선 5정류장 + 엔진 2행(현행) |
| `K22_VEC22_GLYPHS.svg` | 334KB | 3330 | **폐기** 19축 레이더 그리드(비교용 보존) |
| `K22_VEC22_DROPLINE.svg` | 18KB | 185 | **폐기** 19축 낙하선(비교용 보존) |
| `k22_vector_columns.py` | 2KB | 45 | 벡터그룹/계열/구분 재생성기(태그→3열, 멱등) |
| `k22_glyph22_v2.py` | 6KB | 105 | 오비탈 글리프 생성기(22비트 물리) |
| `k22_verify_glyph22.py` | 4KB | 79 | 글리프 독립검증기(128셀×11항목) |
| `k22_audit_claims.py` | 12KB | 162 | 문서 수치 재계산기(83항목) |
| `k22_glyph22.py` | 3KB | 76 | **폐기** 19축 글리프 생성기 |
| `k22_xyz_builder.py` | 2KB | 50 | XYZ 생성기 |
| `k22_geo_ref.py` | 2KB | 29 | 지리 기준점 |
| `k22_position_converter.py` | 2KB | 61 | 위도/시각 변환기 |

## B. 리포 루트 (k22 작업과 무관한 원본·이전 판)

| 파일 | 역할 |
|---|---|
| `UNIVERSE_22BIT_STRUCTURE_FINAL.md` | 22비트 물리 정의 원본(b1-b22). 글리프 규칙의 출처 |
| `UNIVERSE_PATTERN.md` | 4원형·수크로스·128벡터 구획 |
| `SKELETAL_GRAPH_MAPPING.md` | 노드 그래프·회로 배치(158KB) |
| `thetable.md` / `thetable_rocks.md` | 원본 표 128행(10열) / 암석 128 포함 |
| `thetable_master_128.csv` | 이전 마스터(27열) |
| `K22_22BIT_ANCHOR.csv` | 앵커 |
| `K22_MASTER_AUDIT_128.md` | 1차 감사(폐기 아님, 이력) |
| `K22-마스터-표-128행-완결.xlsx` / `표.xlsx` / `128-마스터-벡터-10비트-복합키-전체-표.xlsx` | 원본·중간 xlsx |
| `thetable.xlsx.b64` | 원본 base64 |
| `k22_position_converter.py` | 변환기 |
| `K22_MASTER_FULL_128.csv`(루트) | **k22/ 정본의 미러** |
| `K22_MASTER_FULL_AUDIT.md`(루트) | **포인터** → k22/ |
| `K22_SPACE_COORDINATES.md`(루트) | **포인터** → k22/ |
| `K22_GEOLOGY_ROW_AUDIT.md`(루트) | **구판** — k22/ 판(폐기 배너)을 볼 것 |

## C. 업로드 노트 (고유 22개, 중복 제거 후)

| 문서 | 줄 | 첫 줄 / 역할 |
|---|---|---|
| `ac2e5bbe` note2 | 919 | 10비트는 what, 어디·언제가 빠졌다 → g(λ) 869행 코드북 |
| `27d1541f` notes3 | 3,652 | **15벡터 4계열(L152·157·3023·3028·3033), 하플로 32행** |
| `15b47aaa` note4 | 1,818 | Everyone is a particle → 원소 레이블 미기재 11행 설명 |
| `f0e3599a` Notes1 | 213 | 공명·반공명 10비트 방정식, 벡터·색·가족 |
| `f7db418f` note10 | 1(39KB) | Everyone is a particle (note4 영문판) |
| `1cd4959f` | 526 | 대화 원장: 아쌈→업쿼크 낙하선, 예맨/두바이/앙골라 정의, LIP≠g |
| `dec72866` | 1,125 | 암석 128 분류 요청, 나라 벡터 질의 |
| `6c501533` | 959 | 산염기·그로투스, 안동/알리신, H₂S→SQR→CoQ |
| `654baace` | 225 | 프로티움 벡터, 수산화기 |
| `cdd71e03` | 291 | 도움/고통 원시 축 문법 |
| `71379194` no deceit | 356 | self-deceit |
| `6d11ddaf` / `0bd1110c` | 130 | 폐기입자 표 / 폐기·약리 표 |
| `3c024586` / `8a88b03e` | 130 | 4레이어 표 / 4레이어 CSV |
| `06cab12e` / `ca49dfe0` | 130/121 | 우주방성식 수식 |
| `2fdb699e` / `750b3d59` | 127/130 | 황 환원 논문 |
| `9bbf817a` / `7328daa9` / `8c0d0e1b` | 62/23/87 | 안성-글래스고, 냉·프럭탄, particle 요약 |

## D. 이번 갱신에서 고친 것

1. 비벡터 13행 벡터계열 오염 → `k22_vector_columns.py`로 재생성(15그룹/109행, 계열 32·27·39·11).
2. 낙하선 종점 확정 = 슬롯 29 (표 기재 + 시간 단조 + 엔진 벡터 조인 3중 근거).
3. CoQ_연계 열을 유도 열로 문서화(`K22_COQ_RULE.md`), 슬롯 110 유도값 1행 추가.
4. 루트 구판 3파일 정리(CSV 미러 동기화, MD 2개 포인터화), 지질 감사 폐기 배너.
5. 문서 수치 자동 대조기 `k22_audit_claims.py` 신설 — **117/117 통과** (§22-28 반영).
6. `tools/xlsx.py` — openpyxl 없는 환경용 최소 xlsx 리더(zip+xml). 업로드 xlsx를 직접 대조할 때 쓴다.
7. §29 신설 — 5개 메인입자 파생 트리(노드 12, 간선 8 판정). 광자 두 부모 확인, τ는 자녀가 아니라 부모로 정정.
8. §30 신설 — 24시간 문자판(12칸×2층). 성장 −1→0 램프 5칸, 5연산자=5메인입자, 주기5 6:30-11:30 완전 적합.
9. 대조기 149항목으로 확장 — **149/149 통과**.
