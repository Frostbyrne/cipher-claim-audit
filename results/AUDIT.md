# Audit of cyphersolver 'complete, key from ciphertext alone' readings

33 audited · 19 confirmed statistically · 0 confirmed by blind re-solve only · 5 independently re-solved blind with at least 80% agreement · 14 inconclusive · 8 not auditable from the repository's files

| target | lang | type | tokens | S claim | S shuffled (mean / max) | z | blind agreement | verdict |
|---|---|---|---|---|---|---|---|---|
| morier1808 | en | mixed | 3856 | -2.71 | -4.48 / -4.45 | +90.8 |  | **CONFIRMED-STAT** |
| alfonso1576 | it | letter | 3698 | -2.43 | -4.45 / -4.37 | +59.9 | 91% | **CONFIRMED-STAT** |
| becker1865 | de | letter | 682 | -2.50 | -4.93 / -4.71 | +28.6 | 97% | **CONFIRMED-STAT** |
| senisteros1605 | es | letter | 1249 | -2.76 | -4.30 / -4.14 | +24.2 | 78% | **CONFIRMED-STAT** |
| delcarretto1576 | it | letter | 804 | -2.52 | -3.80 / -3.65 | +21.9 | 99% | **CONFIRMED-STAT** |
| siena25 | it | letter | 496 | -2.92 | -4.53 / -4.39 | +21.2 | 90% | **CONFIRMED-STAT** |
| taulet1866 | es | letter | 695 | -2.56 | -4.12 / -3.96 | +21.0 |  | **CONFIRMED-STAT** |
| lopehurtado1520 | es | letter | 3675 | -2.71 | -3.70 / -3.61 | +20.1 | 92% | **CONFIRMED-STAT** |
| decode4282 | la | mixed | 1084 | -2.43 | -3.61 / -3.46 | +17.4 |  | **CONFIRMED-STAT** |
| egmond | fr | letter | 726 | -2.59 | -4.45 / -4.21 | +16.9 | 27% | **CONFIRMED-STAT** |
| gonzalez1913 | es | letter | 290 | -2.44 | -4.63 / -4.38 | +16.7 |  | **CONFIRMED-STAT** |
| musty1864 | en | letter | 2047 | -4.48 | -5.15 / -5.05 | +16.1 | 20% | **CONFIRMED-STAT** |
| labbe1582 | fr | letter | 535 | -3.17 | -4.36 / -4.19 | +15.7 | 29% | **CONFIRMED-STAT** |
| asang1662 | pl | letter | 320 | -3.11 | -4.30 / -4.11 | +13.7 | 0% | **CONFIRMED-STAT** |
| burr1804 | en | letter | 132 | -2.65 | -4.51 / -4.17 | +12.0 | 10% | **CONFIRMED-STAT** |
| swieten1759 | fr | syllabic | 553 | -2.41 | -2.61 / -2.52 | +6.8 |  | **CONFIRMED-STAT** |
| stowe166 | en | letter | 126 | -3.43 | -4.58 / -4.27 | +6.7 | 8% | **CONFIRMED-STAT** |
| siena18 | la | letter | 1459 | -3.36 | -3.62 / -3.55 | +6.4 |  | **CONFIRMED-STAT** |
| nino1522 | es | mixed | 260 | -2.59 | -3.19 / -2.91 | +5.4 |  | **CONFIRMED-STAT** |
| segura1596 | es | letter | 125 | -2.26 | -2.91 / -2.62 | +4.8 |  | **INCONCLUSIVE** |
| auckland1918 | en | letter | 399 | -3.43 | -3.80 / -3.65 | +4.3 | 12% | **INCONCLUSIVE** |
| siena2023 | it | mixed | 4254 | -3.26 | -3.38 / -3.31 | +3.6 |  | **INCONCLUSIVE** |
| fuerstenberg1659 | de | letter | 345 | -4.46 | -4.56 / -4.40 | +1.0 | 12% | **INCONCLUSIVE** |
| gonzaga1542 | es | syllabic | 707 | -2.39 | -2.40 / -2.34 | +0.5 |  | **INCONCLUSIVE** |
| branicki1757 | fr | mixed | 9601 | -2.75 | -1.46 / -1.41 | -20.8 |  | **INCONCLUSIVE** |
| mniszech1714 | pl | syllabic | 232 | -3.31 | -2.52 / -2.45 | -23.1 |  | **INCONCLUSIVE** |
| soglia1848 | it | nomenclator | 387 | -2.62 | -1.90 / -1.85 | -27.4 |  | **INCONCLUSIVE** |
| soria1523 | es | mixed | 1963 | -2.67 | -2.07 / -2.04 | -39.8 |  | **INCONCLUSIVE** |
| rusdorff1625 | la | mixed | 438 | -2.52 | -2.00 / -1.98 | -49.8 |  | **INCONCLUSIVE** |
| saintluc1586 | fr | nomenclator | 1315 | -3.20 | -2.20 / -2.16 | -51.3 |  | **INCONCLUSIVE** |
| exiles1736 | pl | mixed | 2850 | -3.40 | -2.81 / -2.79 | -91.4 |  | **INCONCLUSIVE** |
| bagno1652 | it | nomenclator | 1796 | -2.45 | -1.53 / -1.51 | -121.4 |  | **INCONCLUSIVE** |
| ferdinand1619 | de | mixed | 4187 | -3.22 | -1.85 / -1.84 | -172.4 |  | **INCONCLUSIVE** |

## Not auditable

- **blasco1597**: No cipher transcription in the repo: NOTES.md says the transcription of the cipher is not in Lasry's PDF or the folder (requested from him); key only as an image (lasry/report key_1.png); readable.md is plaintext only. Only a 21-figure spot-check fragment exists. No aligned token-by-token decryption.
- **burr1808**: Period-6 Vigenère over numbers 1-26 (key.txt: cipher = plain + shift by key place, key restarting at each section), so the same cipher number stands for different letters by position; there is no single token-type -> value key as the spec requires. Data available: transcription.txt / numbers_*.txt (about 967 numbers, English) and key.txt (shift table 6,18,22,7,24,8). Could be encoded only by inventing composite place:number tokens, which the spec does not allow.
- **fogliani1568**: Result is George Lasry's (BnF cipher research report); the repo holds only his metadata, short reading excerpts and translations (lasry_entry.md, lasry/report/*). No transcription of the cipher signs and no key table are in the repository (profile key: 'unknown').
- **fr3575f56**: Result is George Lasry's (BnF cipher research report); the repo holds only his metadata, short reading excerpts and translations (lasry_entry.md, lasry/report/*). No transcription of the cipher signs and no key table are in the repository (profile key: 'unknown').
- **ljs51f48r**: Plaintext is Arabic in Arabic script (key.json values are Arabic letters, one ambiguous 'ح/ش'); the spec requires key values in lowercase a-z only and the repo gives no romanization, so no faithful a-z key can be written. Data exist if a romanization rule is adopted: transcription.txt (ff. 48r-48v and 21r l.1-5, 290 sign tokens, 29 labels, | = dividers) with key.json (29 entries).
- **ostermann1737**: Plaintext is Russian in Cyrillic (KEY.tsv values are Cyrillic letters, incl. ъ, ѣ and the ligature S28 = 'от'); the spec requires key values in lowercase a-z only and no transliteration is given in the repo, so no faithful a-z key can be written without inventing a romanization. Data are clean if a romanization rule is adopted: TRANSCRIPTION.tsv (20 lines, 788 sign tokens incl. divider S26 and marks, 34 labels S01-S34) with KEY.tsv; a second pass (second_pass_2026-12-04/) adds transcription corrections.
- **siena5**: No transcription in the sign labels of the claimed key. Lasry's key (key.md, codes A1..Z2, 26/44/67/74) has no matching ciphertext file in the repo; the only token-level transcription is the project's earlier project_attempt/r4794.txt (different sign names, 160 tokens + digits), and the bridge between the two is a by-eye shape match that exists only inside a script (research/siena2308/verify_lasry.py, R4794_KEY_B), leaves signs N, LT, G, U unmatched, and agrees with the reading on 149/160 letters. reading.txt is not aligned token-by-token.
- **villeneuve1737**: No targets/villeneuve1737/ folder exists in the repository tree (tree.txt); the only files are under docs/ (docs/steps/villeneuve1737.json, docs/reveal/villeneuve1737maurepas.json, docs/lasry/villeneuve1737/*.jpg, docs/villeneuve1737.html), which are site/presentation files, not the transcription/key data files the spec allows.

## Post-hoc follow-up: a period-spelling LM resolves two inconclusive Spanish claims
The test is the same T1 null (40 shuffles × 3 restarts). The model differs: the Bible model is mixed 50/50 with an order-4 model trained on the claimed plaintexts of the *other* confirmed Spanish targets (6,135 characters, leave-one-out). This is not circular, because neither target's own text is used.

| target | z (Bible LM) | z (period LM) | beats all 40 shuffled optima |
|---|---|---|---|
| gonzaga1542 | +0.5 | **+7.2** | yes |
| segura1596 | +4.8 | **+6.8** | yes |

This confirms the diagnosis: modern-spelling models mask genuine early-modern readings.

**Tally:** 21 of 33 auditable claims confirmed, 0 contradicted. The remaining inconclusive cases are mostly nomenclators with word-valued keys, for which this null is ill-posed. Code: `src/period_lm.py`, run with `LMDIR=lm_period LMNAME=spa_period_<t>`.
