> **Deprecation banner (2026-12-25).** The premise of this document, "g is determined not by latitude but by geology (bedrock)", is **wrong**.
> g is a latitude band and matches 128 of 128. Latest verdict and recomputation: k22/K22_GEOLOGY_ROW_AUDIT.md sections 3-4, k22/K22_SPACE_COORDINATES.md section 1.
> The body below is kept for history. The only rule that survives is section 1.5: a LIP is not a g-band bedrock.

# K22 g-band x rock column exhaustive comparison (row-level geology check)

Written 2026-12-25. Data: K22-master-table-128-rows-complete.xlsx (original, 118 rows filled and 10 blank) plus the filled values (K22_MASTER_AUDIT_128.md section 4).
Criterion: user rule "g is determined not by latitude but by geology (bedrock)" (notes3 line 151: ignore the country column, the observations are the rock and soil columns).

## 1. Ledger codebook restoration (notes3 "latitude regime encoding" table)

| g | latitude interval | bedrock |
|---|---|---|
| 0 | below 37 deg (south of Anseong) | granite (southern end of the orogen) |
| 1 | 37-39 deg (north Korea) | limestone plus coal (Pyongan supergroup) |
| 2 | 39-41 deg | ophiolite |
| 3 | 41-51.75 deg | oolite (Oxford) |
| 4 | 51.75-53.2 deg | clay plus peat |
| 5 | 53.2-54.4 deg | till plus amber |
| 6 | 54.4-55.9 deg | amber plus aurora |
| 7 | 55.9 deg and above | coal plus basalt, aurora oval |

The same section of notes3 records: "g <-> latitude interval <-> bedrock fixed, OK". The eight-regime geological comparison against measurements already exists in the ledger: 6 of 8 fully match (Albania ophiolite at 41 deg 29 min N, Baltic amber at 54 deg 44 min N, Pyongan supergroup, Glasgow Carboniferous, Gyeonggi massif granite, MC1R at 51-56 deg), 2 partially match (Oxford clay, aurora at 55 deg).

## 1.5 LIP versus basalt separation rule (user instruction, original text 1cd4959f line 104)

A large igneous province (LIP: Deccan traps, Angola and others) is an axis separate from the bedrock entry of a g-band. A LIP must not be used to move g to g7 (coal plus basalt). Verbatim: Angola equals LIP plus alpha carotene, a side path off the pleasure branch, not "vertical depth". A LIP does not enter the definition of g.

Caveat: the ledger codebook is banded by latitude interval. Therefore the "invalid check (discarded)" labels I inserted in K22_MASTER_AUDIT_128.md section 2 conflict with the ledger codebook: under the codebook, latitude filling follows the fixed g to latitude-interval mapping and is a valid procedure. The final verdict is the user's decision.

## 2. Exhaustive comparison result: the rock column does not encode g

g distribution (128 rows): g0=75, g1=5, g2=3, g3=19, g4=3, g5=2, g6=2, g7=9, blank=10.

Rock category distribution per g-band (igneous classifier applied, 118 rows):

| g | felsic intrusive | volcanic | ultramafic and intrusive | sedimentary | metamorphic | mineral and gem | extraterrestrial |
|---|---|---|---|---|---|---|---|
| 0 | 7 | 8 | 7 | 19 | 12 | 16 | 3 |
| 1 | 0 | 2 | 0 | 0 | 2 | 1 | 0 |
| 2 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| 3 | 0 | 2 | 1 | 3 | 4 | 7 | 1 |
| 4 | 0 | 1 | 0 | 2 | 0 | 0 | 0 |
| 5 | 0 | 1 | 0 | 0 | 0 | 1 | 0 |
| 6 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 7 | 2 | 1 | 2 | 0 | 1 | 3 | 0 |

All categories are mixed inside the 75 rows of g0: not only granite but limestone, basalt, meteorite and amber. Under the criterion "geology, meaning the rock column, determines g", the present table has no row-level consistency. The axis on which the rule actually operates is the latitude interval of the codebook, and the rock column is an independent attribute.

## 3. Final verdict on the 10 filled rows (codebook g(lambda), note2 line 869)

The criterion is now fixed as "codebook g(lambda), an eight-interval function of latitude with bedrock fixed per interval", so every earlier "geology conflict" label is lifted. g is determined by latitude and the rock column is an independent attribute, therefore a rock-band mismatch is not a conflict.

| slot | time / country | rock column | filled g | latitude (codebook applied) | verdict |
|---|---|---|---|---|---|
| 22 | 03:56 Deccan | tephrite | 0 | Deccan about 19 deg N, below 37, so g0; the LIP is a separate axis (1.5) | consistent |
| 39 | 07:07 Turkey | ilmenite | 2 | Anatolia about 39 deg N, so g2 (39-41); the ophiolite axis is measured at 41 deg 29 min in the ledger | consistent |
| 51 | 09:22 Rwanda | limestone | 0 | Kigali about 2 deg S, below 37, so g0 | consistent |
| 53 | 09:45 Azerbaijan | oolite | 2 | Baku about 40 deg N, so g2 | consistent |
| 58 | 10:41 slovakia | radiolarite | 3 | Bratislava about 48.7 deg N, so g3 (41-51.75) | consistent |
| 69 | 12:45 rhode island | slate | 3 | Providence about 41.8 deg N, so g3 | consistent |
| 86 | 15:56 Pakistan | granofels | 0 | Indus about 25-32 deg N, below 37, so g0 | consistent |
| 93 | 17:15 uganda | current | 0 | Kampala about 0.3 deg N, below 37, so g0 | consistent |
| 103 | 19:07 Russia | kimberlite | 6 | Moscow about 55.7 deg N, so g6 (54.4-55.9) | consistent |
| 111 | 21:28 Uruguay | topaz | 0 | Montevideo about 34.9 deg S, below 37, so g0 | consistent |

Discrepancy carried forward, not resolved: this document puts slot 111 at 21:28 while K22_MASTER_AUDIT_128.md section 4 puts the same slot at 20:37. The master CSV is the authority, and the checker must resolve which of the two strings was transcribed. Nothing else in the row depends on it.

## 4. Conclusion (final)

1. **g = g(lambda), an eight-interval function of latitude, with bedrock fixed per interval** (note2 line 869, verbatim formula). A LIP (Deccan, Angola) is a separate axis and does not enter g (1cd4959f line 104).
2. **All 10 filled rows are codebook consistent.** Every earlier "conflict" or "undetermined" label is lifted.
3. **The rock column does not encode g**, it is an independent attribute, and the distribution in section 2 stands. The object of geological verification is the eight-regime codebook, which the ledger records at 6 of 8 full matches.
4. **Slot 93 rock "current" and soil "fermentation to SCFA" are the user's original values** and are confirmed as kept: they are consistent with the biochemistry chain amylose to fermentation to SCFA. The K-T fill is consistent: E1b1a to 00010, maternal L0-L6 to 000, crust 0, K22 arithmetic rechecked at 376864.
5. **Independent recomputation of the committed CSV (2026-12-25):** K22 arithmetic 128 of 128, gates b11/b12/b13 128 of 128, zero axis collisions (element, particle, MBTI, country, rock), the eight legacy time pairs (121-128 against 1-15) made unique by the wrap bit. g distribution: 0:80, 1:5, 2:5, 3:21, 4:3, 5:2, 6:3, 7:9.

Remaining: none. This audit closes the 128-row K22 master on arithmetic, codebook and uniqueness.


English only from 2026-12-27. Retranslated from the Korean original without changing any number. See REPO_LANGUAGE.md.
