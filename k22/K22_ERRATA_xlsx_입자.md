# K22 정정 기록 — 구 AI xlsx `입자` 열 오염 8건 (2026-12-25)

출처 파일: 업로드 `5b33e828-ac56-52b9-aa0d-b940a9a0bbca-K22-마스터-표-128행-완결.xlsx` (= `6f54b62e…` 동일본) 의 `입자` 열.
이 파일은 **사용자 원문이 아니라 이전 AI 세션이 만든 산출물**이다. 그 `입자` 열은 128행이 채워져 있으나, 원소가 자리표시자인 10행 중 8행에 입자명 대신 설명문/오기가 들어 있다.

정본 `K22_MASTER_FULL_128.csv`에서는 이 열을 **삭제**했다(구 `특수입자(22비트 xlsx)` 열, 62열→61열). 원값은 아래에 원문 그대로 격리 보존한다.

| 슬롯 | 원소 | xlsx 원값(오염) | 정본의 실제 입자 축(`폐기입자`) | 판정 |
|---|---|---|---|---|
| 30 | primordial_black_hole_125 | primordial 복귀 벡터(아프리카 미완) | Bogoliubov quasiparticle | 원값 폐기(입자명 아님) |
| 36 | exotic_matter_120 | 자기검열 2D-3D 투영 | antimuon | 원값 폐기 |
| 49 | neutron_star_matter_121 | 검정루프 글루코스 인소모 | diffuson | 원값 폐기 |
| 52 | gravitational_wave_126 | 혈액형 항원 껍데기(예맨 예치 물질화) | ion-acoustic wave | 원값 폐기 |
| 60 | black_hole_accretion_122 | 석회 땅김 에너지(CaCO₃ 흡착) | hyperbolic phonon polariton | 원값 폐기 |
| 62 | dark_matter_119 | 해소 우주누출 | acoustic plasmon | 원값 폐기 |
| 71 | cosmic_ray_123 | 중성자별 infrared 우주선 | ω(1420) meson | 원값 폐기 |
| 81 | dark_energy_124 | dark energy = lactic acid | sphaleron | 원값 폐기 |
| 108 | gold_197_placeholder | 레바논 예치 골드 물질화 | d*(2380) dibaryon | 원값 폐기 |
| **124** | **oxygen_16_placeholder** | **sodium diphosphate vagus 삼투** | **higgsino** | **오기. sodium diphosphate는 슬롯 41 america(Fe, 07:30)의 L2** |

근거: 원장 `1cd4959f…-2.txt` **L275·L470** `미국(07:30, Fe(26), sulfur_iron_complex, SODIUM DIPHOSPHATE)`.
22비트 원본 표 `6d11ddaf…Pasted text.txt` **L125** `01:07, oxygen_16_placeholder, ESFJ_AB_M, australia, NPBWR2 (NPW), 뉴로펩티드 W, 특이 길항제 미동정, higgsino, 암흑 저장`.

## 폐기입자 열은 오염되지 않았다 (대조 결과)

- 앵커 xlsx `8ef64dcc…` `폐기입자`/`폐기역할` 열과 마스터 대조: **127/128 일치**, 불일치 1건은 슬롯 93(컬럼 밀림으로 이미 문서화된 행).
- 원본 CSV `6d11ddaf…`(쉼표 미이스케이프)와는 12행이 어긋나는데, 그 12행은 원본 CSV 쪽이 깨진 행이다(7·17·29·34·36·37·38·40·43·46·53·85).
