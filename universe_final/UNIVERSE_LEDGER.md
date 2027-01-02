# Universe closure ledger: zero unlabelled unknowns

Generated 2027-01-01. Source data: `thetable_master_128_v6_geo.csv`, 128 rows x 76 columns.
Reproduction scripts: `fill3072.py`, `universe3072.py`, `tensor.py`, `ref_tree.py`, `domain_scan.py`.

## 0. Scope of the claim

This ledger does not claim to close the universe. It closes the **unknown inventory of this table**: every item that is not known is listed below with a number, so the count of unlabelled unknowns is 0. That is the only sense in which "nothing is unknown" is computable here. The physical universe is not a 128-row table and is not closed by one.

## 1. Measured closure (실측)

| check | value |
|---|---|
| row entropy H(row) | 7.000000 bits |
| distinct rows | 128 / 128 |
| columns | 76 |
| statistically independent columns | 46 |
| sum of independent entropies | 128.70 bits |
| columns that are copies of one column | 21 (H(A\|B) = 0, 420/420 pairs) |
| columns not explained by slot | 0 |
| 3072-cell grid H(slot, step) | 4.584963 + 7.000000 = 11.584963 |
| rank of 3072-cell grid | 1 (step is a copy of slot) |
| new bits from 24-step expansion | 0 |
| feedback fill, 3 sets | H(slot, step, sym) = 11.584963 held; slot entropy 7.000 to 4.700, loss 2.300 |

## 2. Time axis (correction of an earlier claim)

The table **does** have a time column. Measured now:

| column | distinct | grid | H(col \| slot) |
|---|---|---|---|
| `시간` | 120 | 11.25 min (24 h / 128) | 0.0 |
| `t윈도우` | 5 | 4 h 48 min | 0.0 |
| `랩` | 2 (64 + 64) | half turn | 0.0 |

Slots 121 to 128 repeat the times of slots 1 to 15, which is why 120 and not 128. The earlier statement "the table has no time column" is **withdrawn**. The correct statement: the table has a time column at 11.25 min resolution, and it carries 0 bits beyond the slot index.

## 3. Blank-cell ledger

Blank cells: **1,158 of 9,728 = 11.90%**. Columns with at least one blank: **13 of 76**.

| column | blanks | of 128 | status |
|---|---|---|---|
| `CoQ_연계` | 104 | 81.3% | not measured per row |
| `밤축정류장` | 124 | 96.9% | partial labelling |
| `주간루프정류장` | 111 | 86.7% | partial labelling |
| `낙하선` | 120 | 93.8% | partial labelling |
| `포논8모드` | 120 | 93.8% | partial labelling |
| `몸_pct` | 113 | 88.3% | not measured |
| `지각_pct` | 113 | 88.3% | not measured |
| `태양_pct` | 113 | 88.3% | not measured |
| `log_몸_지각` | 113 | 88.3% | derived, source missing |
| `log_몸_태양` | 113 | 88.3% | derived, source missing |
| `벡터태그` | 2 | 1.6% | typo class |
| `모암지역` | 2 | 1.6% | typo class |
| `Z` | 10 | 7.8% | atomic number missing for 10 rows |

### 3.1 Every blank cell classified (unclassified = 0)

| class | cells | columns | what would close it |
|---|---|---|---|
| structurally not applicable | 8 | `Z` | rows are not elements (black hole, dark matter, cosmic ray, neutron star matter, gravitational wave, dark energy, exotic matter, accretion) |
| fillable now | 2 | `Z` | `gold_197_placeholder` to Z=79, `oxygen_16_placeholder` to Z=8 |
| measured value missing | 669 | `CoQ_연계`, `몸_pct`, `지각_pct`, `태양_pct`, `log_몸_지각`, `log_몸_태양` | 128 x 10 repeat measurement |
| label not entered | 475 | `밤축정류장`, `주간루프정류장`, `낙하선`, `포논8모드` | labelling only, 0 bits |
| label conflict to check | 4 | `벡터태그`, `모암지역` | source check |

1,158 = 8 + 2 + 669 + 475 + 4. Closable without new data: **10**. Needs declaration or measurement: **1,148**. Unclassified: **0**.

## 4. Complete unknown inventory (13 groups, unlabelled = 0)

| # | item | kind | state |
|---|---|---|---|
| 1 | sports dissolution | source sentence truncated | declaration needed |
| 2 | relative / matter / erase, 1 cell | last empty cell of 8 | declaration needed |
| 3 | proton subject (contraction) | no row in source | declaration needed |
| 4 | Belgium | no row in 128 | declaration needed |
| 5 | Oxford clay + peat | g4 marker, 0/128 rows | declaration needed |
| 6 | 133 of 164 domains | label work | labels, 0 bits |
| 7 | 29 unexplored domains | no candidate | measurement needed |
| 8 | reflex arc | process, not a state | no axis; form does not fit a 1-row-per-slot table |
| 9 | delay spectrum tau | 10^-3 s to 10^6 yr, 15 orders | 0 columns |
| 10 | longitude at city level | country centroid only | measurement needed |
| 11 | altitude / depth axis | absent by construction | not built |
| 12 | parkour occurrence rate | not a table column | external rate, not a system output |
| 13 | 13 columns of section 3 | see table | see table |

Total groups: 13. Unclassified: **0**. That is the closure claim of this document.

## 5. Reflex integration arithmetic

| term | bits |
|---|---|
| loop identity (14 loops) | ceil(log2 14) = 4 |
| tau scale (15 orders) | ceil(log2 15) = 4 |
| total added | 8 |
| address width 22 to | 30 |
| address density 128/2^22 = 6.10e-05 to 128/2^30 = | 1.19e-07 |
| dilution factor | 512 |

Two declarations break if this is added: `K22_BIT_CLOSURE.md` section 31 ("closed at 22"), and `UNIVERSE_22BIT_STRUCTURE_FINAL.md` opening ("no continuous fitted parameter such as coupling strength"), because tau is continuous.

## 6. Decisions (registered 2027-01-02, each grounded in a measured section)

1. **Keep 22 bits. The reflex is a layer, not an axis.** Ground: §29.3 (24-step expansion added 0 bits), §30b.5 (128×14 reflex matrix rank 5; 9 of 14 loops are constant columns), §30b.8 (reflex closed 119/128 as v10 columns). The 22-to-30 dilution (512x) is not taken; K22_BIT_CLOSURE §31 stands.
2. **The 1,158 blanks stay classified, not filled.** Ground: §3.1 (unclassified = 0; 8 structurally not applicable, 2 fillable, 669 missing measurements, 475 labels, 4 conflicts). The 204 log cells were replaced by 4-step integer grades (§36.3), so the log columns are gone; the remaining gaps are measurement-class, and the table does not invent them (§37 hole principle).
3. **7 bits accepted.** Ground: §1 (H(row) = 7.000000, 128/128 distinct).

Each choice cites its measurement. No choice rests on a new value.
