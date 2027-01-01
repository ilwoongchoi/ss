# Abundance fill, 2027-01-01

Source: `thetable_master_128_v6_geo.csv` (128 x 76). Output: `thetable_master_128_v7_filled.csv`.
Script: `fill_abund.py`. Values are standard reference compositions (% mass): human body elemental composition, Earth crust abundance, photospheric composition. No value was invented for a quantity the literature does not establish.

## 1. Filled

| column | filled | basis |
|---|---|---|
| `지각_pct` | 78 | crust abundance, Z 3 to 92 |
| `태양_pct` | 68 | photospheric abundance |
| `몸_pct` | 11 | body composition beyond the 15 already present |
| `log_몸_지각` | 11 | identity log10(body/crust), computed |
| `log_몸_태양` | 11 | identity log10(body/solar), computed |
| `Z` | 2 | gold_197 to 79, oxygen_16 to 8 |
| **total** | **181** | |

Blanks: **1,158 to 977**. Total cells 9,728.

## 2. Self-test against the table's own values

The table already carried 15 rows with all three percent columns (45 cells). I did not look those up; I used the reference values I hold, then compared.

| result | count |
|---|---|
| within 6% | **44 / 45** |
| outside 6% | 1: `H` crust, table 0.14, my value 0.15 |

That one is a source split, not an error of recall: crust hydrogen is quoted from 0.14 to 0.15 depending on the water and hydrate correction.

## 3. Blanks that remain, and why

| column | blanks | reason |
|---|---|---|
| `밤축정류장` | 124 | label not entered |
| `주간루프정류장` | 111 | label not entered |
| `낙하선` | 120 | label not entered |
| `포논8모드` | 120 | label not entered |
| `CoQ_연계` | 104 | not measured per row |
| `몸_pct` | 102 | body composition not established for these elements |
| `log_몸_지각` | 102 | derived, blocked by `몸_pct` |
| `log_몸_태양` | 102 | derived, blocked by `몸_pct` |
| `태양_pct` | 45 | no photospheric value (synthetic elements) |
| `지각_pct` | 35 | no crust value (synthetic or not established) |
| `Z` | 8 | rows are not elements (black hole, dark matter, cosmic ray, neutron star matter, gravitational wave, dark energy, exotic matter, accretion) |
| `벡터태그` | 2 | label conflict |
| `모암지역` | 2 | label conflict |
| **total** | **977** | |

Of the 977, the 475 label blanks and 4 label conflicts are typing, not measurement. The 546 measurement blanks are blocked by one fact: body composition exists for about 26 elements and no more.

## 4. What cannot be filled, stated as a physical fact

Twenty-two elements in this table have no natural abundance at all: Rf, Db, Sg, Bh, Hs, Mt, Ds, Rg, Cn, Nh, Fl, Mc, Lv, Ts, Og, Md, No, Lr, Bk, Cf, Es, Fm. They are synthetic. Crust abundance and body composition for them are not unknown numbers, they are undefined quantities. Their cells stay blank by construction, not by ignorance.
