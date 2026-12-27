# K22 master table, 128-row exhaustive audit, and the 10 unfilled rows closed

Written 2026-12-25. A computed audit, not a declaration.

> **g definition fixed (2026-12-25, ledger note2 line 869 formula).** g is g(lambda), an eight-interval function of latitude, and bedrock is fixed within each interval (g to latitude interval to bedrock is fixed, notes3). A LIP (large igneous province: Deccan, Angola) is a separate axis and does not enter g. Exhaustive comparison shows the rock column does not encode g, therefore the latitude fill is valid and is kept (see K22_GEOLOGY_ROW_AUDIT.md).

## 1. Audit result (after 128 of 128 completion)

| checked item | result |
|---|---|
| K22 arithmetic, K22 = 4096*K10 + 512g + 16h + 2m + c, K10 = slot minus 1 | 128 of 128 match |
| the old 2048g formula | 0 of 128, fully rejected by the data, 512g confirmed |
| time plus wrap uniqueness | 128 of 128, the eight duplicate time pairs are made unique by the wrap bit |
| element axis uniqueness | 128 of 128 |
| particle axis uniqueness | 128 of 128 |
| MBTI key uniqueness | 128 of 128 |
| country axis uniqueness | 128 of 128 |
| rock axis uniqueness | 128 of 128 |
| K22 value uniqueness | 128 of 128 |
| switch rules b11 = (g >= 4), b12 = (g >= 3), b13 = (g >= 7) | 128 of 128 |

Round-trip routing over 6 axes times 128 rows holds at 768 of 768.

## 2. External physical derivation of the Anseong line, codebook check

Because the ledger codebook (note2 line 869) makes g a function of latitude in eight intervals, a latitude-based derivation is a valid procedure. The winter-day boundary latitude at 9.5 h is computed with solar declination -23.44 deg, giving 36.55 deg. The system claims 36.61 deg, an error of 0.06 deg, about 7 km: an astronomical confirmation near the upper edge of the g0 band at 37 deg. The rock column does not encode g, as the exhaustive comparison confirms (K22_GEOLOGY_ROW_AUDIT.md section 2).

## 3. Double-encoding rule (formally documented)

- The bit columns b11, b12, b13 are independent threshold switches (ice sheet at or above 51.75 deg, night carrier at or above 41 deg, aurora at or above 55.9 deg). Their 96 of 128 agreement with binary g is a design outcome, not an error.
- The g term of the decimal K22 uses the ordinal g from 0 to 7 directly.
- Therefore the bit string and the decimal are not compatible under standard binary notation, and the two rules above are the official encoding.

## 4. The 10 unfilled rows closed (by rule derivation)

Fill rule: country to latitude to g interval (following the codebook g(lambda) mapping, valid because the exhaustive comparison shows the rock column does not encode g); country to notes3 Y-haplogroup codebook gives h5; maternal mtDNA codebook gives m3.
The 82 duplicated paternal-maternal combinations are normal, because haplogroups are an independent dimension.

| slot | time | country | g | b11b12b13 | paternal | h5 | maternal | m3 | b22 | K22 |
|---|---|---|---|---|---|---|---|---|---|---|
| 22 | 03:56 | Deccan | 0 | 000 | H | 01010 | L0-L6 Africa | 000 | 0 | 86176 |
| 39 | 07:07 | Turkey | 2 | 000 | J2 | 01110 | R0/HV Caucasus and Mediterranean | 111 | 0 | 156910 |
| 51 | 09:22 | Rwanda | 0 | 000 | E1b1a | 00010 | L0-L6 Africa | 000 | 0 | 204832 |
| 53 | 09:45 | Azerbaijan | 2 | 000 | G2a | 01001 | R0/HV Caucasus and Mediterranean | 111 | 0 | 214174 |
| 58 | 10:41 | slovakia | 3 | 010 | R1a | 10110 | H/J/T/V European Neolithic | 110 | 0 | 235372 |
| 69 | 12:45 | rhode island | 3 | 010 | Q1a | 10100 | H/J/T/V European Neolithic | 110 | 0 | 280396 |
| 86 | 15:56 | Pakistan | 0 | 000 | L1a | 01011 | N/W/X west Asia | 100 | 0 | 348344 |
| 93 | 17:15 | uganda | 0 | 000 | E1b1a | 00010 | L0-L6 Africa | 000 | 0 | 376864 |
| 103 | 19:07 | Russia | 6 | 110 | R1a | 10110 | H/J/T/V European Neolithic | 110 | 0 | 421228 |
| 111 | 20:37 | Uruguay | 0 | 000 | Q1a | 10100 | H/J/T/V European Neolithic | 110 | 0 | 450892 |

Evidence (notes3 codebook):

- Deccan = H (01010): "india, Deccan, sri" is named explicitly.
- Turkey = J2 (01110): Balkan and Anatolian 41 deg ophiolite axis, "turkey, lebanon, bosnia, macedonia". Latitude 39.9 deg gives g = 2 under the codebook mapping.
- Pakistan = L1a (01011): "pakistan, afghan" is named explicitly, Indus trade axis.
- Russia = R1a (10110): "ukraine, poland, belorussia, russia" is named explicitly. Moscow at 55.7 deg gives g = 6.
- Rwanda and uganda = E1b1a (00010) Bantu plus L0-L6 (000).
- Azerbaijan = G2a (01001), Caucasus axis, 40.4 deg gives g = 2.
- slovakia = R1a, 48.1 deg gives g = 3.
- rhode island = Q1a (10100), Americas axis, same assignment as the america row, 41.8 deg gives g = 3.
- Uruguay = Q1a plus H/J/T/V (110), 34.9 deg S gives g = 0.

Time discrepancy carried forward: this table puts slot 111 at 20:37 while K22_GEOLOGY_ROW_AUDIT.md section 3 puts it at 21:28. The master CSV is the authority and the checker must resolve it. No K22 value depends on it.

## 5. Two table-merge errors corrected

Slot 69 country column read "caffeine" and is corrected to **rhode island**. Slot 93 country column read "fibre/energy" and is corrected to **uganda**.
Cause: when the vector tables were merged, food and energy axis values landed in the country axis. Corrected by reading the original vector table (128 master vector) directly.

## 6. Outputs

- K22-master-128-filled.csv: the fully completed 128-row table, included in this commit.
- The completed xlsx is kept for local audit only (K22-master-table-128-rows-complete-fully-filled.xlsx).


English only from 2026-12-27. Retranslated from the Korean original without changing any number. See REPO_LANGUAGE.md.
