# Domain system, 164 domains, measured state

Dawn batch: 2026-12-31 07:14 to 08:19 (files listed below), plus the map at 19:04 and the reflex tree at 2027-01-01 01:37.
Reflex is excluded from this list, as instructed. Count of reflex entries in the 164: **0**.

## 1. The 164 domains

Nine groups. Total 164.

| group | domains | with a column | without |
|---|---|---|---|
| 생명-분자 | 10 | 4 | 6 |
| 생명-세포 | 8 | 4 | 4 |
| 생명-개체 | 19 | 6 | 13 |
| 생명-생리 | 17 | 6 | 11 |
| 뇌·행동 | 10 | 5 | 5 |
| 지구 | 17 | 7 | 10 |
| 우주 | 12 | 5 | 7 |
| 물질·공학 | 23 | 3 | 20 |
| 인간·사회 | 48 | 4 | 44 |
| **total** | **164** | **44** | **120** |

## 2. What "with a column" actually means

It means at least one table column contains a keyword of that domain in at least one row. The best row hit in the whole set is 40 of 128. **No domain has a full 128-row column.** So the honest label is partial, not built.

Top partial hits:

| domain | column | rows hit |
|---|---|---|
| 화성암 | 암석류 | 40 |
| 음악 | 암석류 | 40 |
| 광물학 | 암석류 | 33 |
| 수면 | 폐기역할 | 32 |
| 퇴적 | 암석류 | 30 |
| 항성 | 기원 | 28 |
| 핵물리 | 기원 | 24 |
| 변성 | 암석류 | 22 |
| 입자물리 | 그룹 | 20 |
| 진단영상 | 공간좌표 | 17 |
| 항체·면역글로불린 | 8D차원 | 16 |
| 의약품 | 길항제 | 15 |

Note the mechanism of most of these: the keyword search hits a shared vocabulary, not a designed mapping. 음악 to 암석류 (rock) is the clear example. So the count 44 overstates coverage; the designed mappings are fewer.

## 3. The 120 without a column

Largest gaps by group: 인간·사회 44 of 48, 물질·공학 20 of 23, 생명-개체 13 of 19, 생명-생리 11 of 17.

None of these 120 has any table representation. They exist only as names in the scan list.

## 4. Domains carried outside the table

| file | domain | rows |
|---|---|---|
| `olfaction_128.csv` | 후각 | 128 |
| `acoustic_128.csv` | 음향 | 128 |
| `tensor_128x24.csv` | time axis | 128 x 24 |
| `body_crust_solar.csv` | body / crust / solar split | 128 |
| `xdomain_pairs.csv` | cross-domain pairs | 66 |

These are real 128-row files, so their domains are covered at 128 rows even though the master table has no column for them.

## 5. State of the claim "a system for every domain"

Not true as measured. 44 partial, 120 absent, 0 complete. The scanning pass is done; the build is not.

## 6. Files

| file | content |
|---|---|
| `DOMAIN_SYSTEM_164.csv` | 164 rows: group, domain, column, rows hit, status |
| `domain_system_164.json` | same as JSON |
| `domain_scan.json` | first pass, booleans only |
| `domain_gap_164.csv` | earlier gap pass |
| `domain_scan.py` | reproduction |
