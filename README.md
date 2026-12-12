# Reproducing data in "ITGB6 modulates resistance to anti-CD276 therapy in head and neck cancer by promoting PF4⁺ macrophage infiltration" with a random number generator

## Summary

- 1,148 numeric cells of the article's Source Data file (`Source Data.xlsx`) equal R's `runif()` output. They are 113 group columns in 35 panels (lesion areas, immunostaining percentages) behind Figs. 2, 3, 6, 7, 9 and Supplementary Figs. 1, 5, 6, 8.
- Each group column is one call `runif(n, min, max)` with round bounds (for example `runif(8, 15.8, 31)` for the IgG lesion areas of Fig. 2K). 104 columns come from one stream after `set.seed(42)`, drawn panel by panel in order; 9 come from `set.seed(123)`. Every cell is reproduced at the precision stored in the workbook.
- The paper presents these values as measurements from mice and from a cohort of 81 patients, for example "Data are presented as mean ± SD (n = 8 mice)". We found no statement that any values were simulated.
- 34 of the 35 panels' printed p-values equal R's default Welch `t.test()` on the generated values (32 of them after rounding the values to 2 decimals). The captions name Student's t-tests or one-way ANOVA with Tukey's test.

## Paper

Caihua Zhang, Kang Li, Hongzhang Zhu, Maosheng Cheng, Shuang Chen, Rongsong Ling, Cheng Wang, Demeng Chen. "ITGB6 modulates resistance to anti-CD276 therapy in head and neck cancer by promoting PF4⁺ macrophage infiltration". *Nature Communications* 15, 7077 (2024). DOI: [10.1038/s41467-024-51096-0](https://doi.org/10.1038/s41467-024-51096-0). Europe PMC: [PMC11329676](https://europepmc.org/article/PMC/PMC11329676).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** They are in the article's Source Data file, `Source Data.xlsx`, inside `41467_2024_51096_MOESM18_ESM.zip` (folder `Source Data/`). It is listed under "Source data" on the article page ([doi.org/10.1038/s41467-024-51096-0](https://doi.org/10.1038/s41467-024-51096-0)), and the PMC Open Access copy is at <https://pmc-oa-opendata.s3.amazonaws.com/PMC11329676.1/41467_2024_51096_MOESM18_ESM.zip>. `blocks.csv` lists the 113 cell ranges by sheet and cells, for example sheet `Fig2`, cells G47:G54 (Fig. 2K "Lesion area", group IgG) or sheet `Fig7`, cells B3:B42 (Fig. 7H "CD8+", Pf4_high). `PMC11329676-hnscc-source-data.csv` in this repository is a transcription of every cell of the workbook, with the cell text exactly as stored, so you can check it against the original.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Nature-Communications-2024-PMC11329676-10.1038--s41467-024-51096-0-hnscc-source-data.git
   cd Nature-Communications-2024-PMC11329676-10.1038--s41467-024-51096-0-hnscc-source-data
   ```
3. **Install.** Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   `replay.py` reimplements R's default generator in NumPy: R's `set.seed()` scrambling, loaded into NumPy's Mersenne-Twister (`RandomState`, whose stream has not changed between NumPy versions), and R's `unif_rand()`. `replay.R` and `generate.R` need R (R's default `runif` stream has not changed in current versions).
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   set.seed(42): 104 blocks, 1076 cells reproduced
   set.seed(123): 9 blocks, 72 cells reproduced
   1148 of 1148 Source Data cells reproduced by R runif() after set.seed(42) / set.seed(123)
   ```
   Success is the last line `1148 of 1148 ...` and exit status 0. It writes `compare.csv` with the published value, the generated value and their difference for every cell.
5. **Check it by hand, without this repository's code.** Paste into a plain R session:
   ```r
   set.seed(42)
   invisible(runif(6993))          # skip draws 0-6992
   x <- runif(8, 15.8, 31)         # draws 6993-7000
   cat(sprintf("%.8f", x[1:4]), sep = "\n")
   ```
   It prints:
   ```
   23.57496422
   25.53148410
   30.19767339
   16.46567969
   ```
   These are the first four IgG lesion areas of Fig. 2K: sheet `Fig2`, cells G47 = 23.57496422, G48 = 25.5314841, G49 = 30.19767339, G50 = 16.46567969.
6. **The other language.** `Rscript replay.R` draws the same blocks in stream order with `runif()` itself and prints `1148 of 1148 Source Data cells reproduced in R (runif after set.seed(42) / set.seed(123))`.

## Dataset

The Data availability statement says: "The remaining data are available within the Article, Supplementary Information or Source Data file." The workbook has 18 sheets named after figures, with per-animal or per-patient values for each panel and p-values beside them. The reproduced panels are presented as measurements:

- Mouse panels (Figs. 2, 3, 6, 9; Supplementary Figs. 1, 5, 6, 8): tongue lesion areas and percentages of KI67⁺, Caspase-3⁺, CD8⁺, CD8⁺GZMB⁺, ITGB6⁺, PF4⁺ and CX3CL1⁺ cells, for example Fig. 2: "quantitation of the percentage of KI67 + ( G ) and Caspase-3 + ( H ) cells (right) in different treatment groups within tumor cells. Scale bar, 100 μm. Data are shown as mean ± SD (n = 8 mice)."
- Fig. 7H and 7I: CD8⁺, CD8⁺GZMB⁺ and CD8⁺PDCD1⁺ ratios in the patient cohort: "in different groups with HNSCC (FAH-SYSU-Cohort) (n = 40 in PF4_low and n = 41 in PF4_high)". The Methods say "A cohort containing 81 HNSCC specimens was obtained from the Department of Oral and Maxillofacial Surgery, The First Affiliated Hospital of Sun Yat-sen University."
- Supplementary Fig. 5I: lesion areas of CTL and cKO mice.

The Methods (Statistics) name "the Student's t-test" and ANOVA, and say "All mathematical analyses of the data were performed using GraphPad Prism 8.0". The sentences that mention randomness concern random allocation of mice and permutation tests for cell–cell communication. We found no mention of simulated, synthetic or example values.

## Finding

The complete program is `generate.R` (151 lines, one line per group column, in stream order). Its first part:

```r
# Every Source Data cell reproduced in this repository: R runif() after set.seed(42) and set.seed(123).
# One line per group column, in stream order; the comment gives the sheet and cells of Source Data.xlsx.
# runif(n, min, max) returns min + (max - min) * u for the next n uniforms u of the seeded stream.

set.seed(42)
invisible(runif(833))                              # draws 0-832: not found in the Source Data
figs8j_lesion_area_control <- runif(8, 19, 32)     # Figs8!B20:B27, draws 833-840
figs8j_lesion_area_itgb6cko <- runif(8, 4, 16)     # Figs8!C20:C27, draws 841-848
figs8j_lesion_area_cx3cl1cko <- runif(8, 5, 15)    # Figs8!D20:D27, draws 849-856
figs8j_lesion_area_itgb6ckop_cx3cl1 <- runif(8, 17, 38) # Figs8!E20:E27, draws 857-864
invisible(runif(303))                              # draws 865-1167: not found in the Source Data
figs1e_ki67p_d41_igg <- runif(8, 34, 54)           # Figs1!L30:L37, draws 1168-1175
figs1e_ki67p_d41_resistant <- runif(11, 36, 50)    # Figs1!M30:M40, draws 1176-1186
figs1e_ki67p_d41_sensitive <- runif(7, 30, 50)     # Figs1!N30:N36, draws 1187-1193
invisible(runif(4))                                # draws 1194-1197: not found in the Source Data
figs1f_cas3p_d41_igg <- runif(8, 0.25, 4)          # Figs1!L44:L51, draws 1198-1205
figs1f_cas3p_d41_resistant <- runif(11, 0.5, 5)    # Figs1!M44:M54, draws 1206-1216
figs1f_cas3p_d41_sensitive <- runif(7, 6.9, 15)    # Figs1!N44:N50, draws 1217-1223
figs1d_cd276p_d41_igg <- runif(8, 45, 68)          # Figs1!L17:L24, draws 1224-1231
figs1d_cd276p_d41_resistant <- runif(11, 48, 65)   # Figs1!M17:M27, draws 1232-1242
figs1d_cd276p_d41_sensitive <- runif(7, 44, 65)    # Figs1!N17:N23, draws 1243-1249
invisible(runif(154))                              # draws 1250-1403: not found in the Source Data
fig2g_ki67p_ctl <- runif(8, 31, 56)                # Fig2!G25:G32, draws 1404-1411
fig2g_ki67p_cko <- runif(8, 28, 52)                # Fig2!H25:H32, draws 1412-1419
# first 24 of 151 lines; the full program is generate.R
```

- **Ranges.** Every group column is uniform between round bounds: 57 blocks have whole-number bounds, 51 one decimal and 5 two (for example 3.75 to 23.21 in Fig. 7). All cells lie inside their bounds.
- **Stream positions.** Under `set.seed(42)`, the 104 columns use draws 833 to 10282 (0-based). Within each panel the group columns are consecutive draws, in the sheet's column order; panels are separated by draws we did not find in the workbook. Under `set.seed(123)`, Fig. 2I, Fig. 3H and Fig. 9C use draws 8466 to 8824.
- **Precision.** 63 blocks (561 cells) hold 15 significant digits (`77.4360883855261`); 50 blocks (587 cells) hold the 11-character text of Excel's General format (`23.57496422`, `0.800547946`). `replay.py` compares each cell at its block's precision.
- The paper does not say that any of these values were simulated.

Running and checking it: see "How to reproduce".

## Published vs generated values

The first and last cell of the first panel on each of the 9 sheets, from `compare.csv` (`python tables.py values`). Generated values are written the way the block's cells are stored. All 1,148 cells are in `compare.csv`.

| Panel (sheet) | First cell | Published | Generated | Last cell | Published | Generated |
|---|---|---|---|---|---|---|
| Fig. 2F CD8+ (Fig2) | G14 CTL | 8.33182964148 | 8.33182964148 | H21 cKO | 51.3728846232407 | 51.3728846232407 |
| Fig. 3F Ki67+ (Fig3) | B60 CTL+IgG | 44.5944399069995 | 44.5944399069995 | E67 cKO+α-CD276 | 39.5559811266139 | 39.5559811266139 |
| Fig. 6E Ki67+ (Fig6) | B25 CTL+α-CD276 | 38.6178321284242 | 38.6178321284242 | F32 α-Itgb6+Cx3cl1+α-CD276 | 37.9175721774809 | 37.9175721774809 |
| Fig. 7H CD8+ (Fig7) | B3 Pf4_high | 4.357742874 | 4.357742874 | C43 Pf4_low | 12.1112101 | 12.1112101 |
| Fig. 9C Lesion area (Fig9) | B3 IgG | 22.23866422 | 22.23866422 | D10 sensitive | 6.562987426 | 6.562987426 |
| Supp. Fig. 1A lesion area (Figs1) | B3 IgG | 15.6560229414608 | 15.6560229414608 | D9 Sensitive | 11.459495858755 | 11.459495858755 |
| Supp. Fig. 5B ITGB6+ (Figs5) | B3 0W | 2.259165399 | 2.259165399 | E10 24W | 37.12700176 | 37.12700176 |
| Supp. Fig. 6F CX3CL1+ (Figs6) | B3 CTL | 29.90129298 | 29.90129298 | C10 cKO | 5.211942716 | 5.211942716 |
| Supp. Fig. 8J lesion area (Figs8) | B20 Control | 23.70292119 | 23.70292119 | E27 Itgb6cKO+Cx3cl1 | 23.69682501 | 23.69682501 |

Panel letters are the sheet's own labels. The sheet labels both Fig. 2 Ki67⁺ and Caspase-3⁺ in tumours "Figure2G"; the caption calls them G and H.

## Blocks by seed

One generator, R's `runif` with its default Mersenne-Twister, and two seeds (written by `python tables.py seeds`; `blocks.csv` has one row per block):

| Seed | Generator | Blocks | Cells | Draws used (0-based) | Where |
|---|---|---|---|---|---|
| 42 | R `runif` (Mersenne-Twister) | 104 | 1076 | 833-864, 1168-1193, 1198-1249, 1404-1419, 1436-1451, 1572-1651, 1700-1731, 1796-1827, 2190-2221, 2231-2246, 2683-2714, 2811-2842, 2940-3003, 3068-3083, 3600-3679, 3772-3933, 4501-4662, 4671-4696, 6993-7024, 9701-9718, 9791-9808, 9863-9880, 9899-9916, 10013-10028, 10211-10234, 10259-10282 | Supp. Fig. 8J lesion area; Supp. Fig. 1E KI67+ D41; Supp. Fig. 1F CAS3+ D41; Supp. Fig. 1D CD276+ D41; Fig. 2G Ki67+; Fig. 2G Cas3+ in tumors; Fig. 6E Ki67+; Fig. 6G Cas3+ in tumors; Supp. Fig. 8N CAS3+; Supp. Fig. 8L KI67+; Supp. Fig. 5B ITGB6+; Supp. Fig. 6F CX3CL1+; Fig. 3F Ki67+; Fig. 3G Cas3+ in tumors; Fig. 3I CD8+GZMB+; Fig. 3I CD8+; Supp. Fig. 5I lesion area; Fig. 6I CD8+; Fig. 6J CD8+GZMB+; Fig. 7H CD8+; Fig. 7H CD8+GZMB+; Fig. 7I CD8+PDCD1+; Fig. 7I CD8+; Supp. Fig. 1A lesion area; Fig. 2K Lesion area; Supp. Fig. 1F CAS3+ D13; Supp. Fig. 1F CAS3+ D27; Supp. Fig. 1E KI67+ D13; Supp. Fig. 1E KI67+ D27; Fig. 2F CD8+; Fig. 9D ITGB6+; Fig. 9E PF4+ |
| 123 | R `runif` (Mersenne-Twister) | 9 | 72 | 8466-8481, 8745-8776, 8801-8824 | Fig. 2I Cas3+ in stromal; Fig. 3H Cas3+ in stromal; Fig. 9C Lesion area |
| **Total** | | **113** | **1148** | | |

No two blocks share draws. The seed-42 stream visits the panels in an order unrelated to the figure numbering (Supplementary Fig. 8J first, Fig. 9E last). 9,207 draws of seed 42 (up to draw 10282) and 8,753 of seed 123 are not used by any reproduced block.

## Supporting observations (`python checks.py`)

1. **The printed p-values come from the generated values.** For 32 of the 35 panels, every p-value beside the panel equals R's default `t.test()` (Welch) on the published values rounded to 2 decimals, to all 7 printed digits. Two more (Supplementary Figs. 5B, 5I) match Welch on the values as published. Student's t-test and Tukey's HSD do not match. Six panels whose cells are not reproduced follow the same Welch recipe. The exception is Supplementary Fig. 1D CD276⁺ D41: printed 0.5997302, 0.7570212 and 0.8158628, against 0.6750715, 0.6728086 and 0.9265647 from the published cells.
2. **Shared ranges.** Nine pairs of blocks use the same bounds. Fig. 7H "CD8+" and Fig. 7I "CD8+" use the same ranges (3.75–23.21, 7.5–32) for the same 40 and 41 patients, yet no row is equal between the panels (Pearson r = −0.420 and −0.115). Fig. 2I and Fig. 3H (seed 123) share the bounds 0.2–4 and 0.6–5.
3. **Group sizes.** Every Fig. 7 column pair has 40 Pf4_high and 41 Pf4_low rows. The caption says "n = 40 in PF4_low and n = 41 in PF4_high". The Supplementary Fig. 1 group sizes (8, 11, 7, and 6 at days 13 and 27) match its caption.
4. **Two storage formats** occur on the same sheet, for example Figs1 (12 blocks of each).
5. **Sheet Fig1 (Fig. 1C growth curves, not reproduced).** 68 cells of column C share their decimal digits with another cell of the column and differ by a whole number, for example C24 = 29.62265984 and C57 = 23.62265984.

## Not explained

- **Supplementary Fig. 1D CD276⁺ D41 p-values.** The cells reproduce, but the three printed p-values do not follow from them under any recipe we tried.
- **Unused draws.** Seed 42 leaves 26 gaps of 4 to 2,676 draws (the first is draws 0-832); seed 123 leaves 3. They may belong to panels later replaced, or to values in a form we did not test (integer SCC numbers, two-decimal values).
- **Other full-precision columns.** 817 numeric cells with 7 or more significant digits are not reproduced. Examples: Fig. 6B lesion areas (Fig6!B3:F10), stromal Caspase-3⁺ in Fig. 6G (Fig6!J38:N45) and Supplementary Fig. 8N (Figs8!H42:K49), Supplementary Figs. 1D (D13, D27) and 1G–I, the Fig. 7J/K ratios (Fig7!C46:D126) and the Fig. 1C growth curves; `checks.py` lists all. `rngdetect screen` on the 151 column runs (173 sequences) outside the seed-42 blocks, against 24 stream types (Python, NumPy, R, Stata) with 1,104 seeds each, found the 9 seed-123 blocks and nothing else (`screen/`).
- **Integer and two-decimal columns** (SCC numbers, Fig. 2A/3A growth curves, Fig. 2D) were not tested beyond that screen.

## Open checks

- Whether the plotted figures show these values (we compared only the Source Data file, not the figure images).
- In the Peer Review File a reviewer asked that the lesion-size matching be documented, and the authors answered that they "incorporated the pertinent data into the revised manuscript". Supplementary Fig. 5I (reproduced) may be that addition; we did not confirm it.
- Seeds and generators outside the screen's index for the "Not explained" columns.
- Preprint or thesis versions (not searched).

## Status

- Found with `rngdetect` version 0.3.0 (PMC Open Access supplementary-spreadsheet screen, 2026-12-12). The screen claimed 581 cells in 39 blocks; this repository extends that to 1,148 cells in 113 blocks.
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Source Data.xlsx [Fig2] G47:G54 | — (R's generator) | R: `set.seed(42)`, then `runif(7001, 15.8, 31.0)` | 6993–7000 | 8 of 8 |
| F1B2 | Source Data.xlsx [Fig2] H14:H21 | — (R's generator) | R: `set.seed(42)`, then `runif(10029, 18, 80.0)` | 10021–10028 | 8 of 8 |
| F1B3 | Source Data.xlsx [Fig2] J47:J54 | — (R's generator) | R: `set.seed(42)`, then `runif(7025, 12.6, 28.7)` | 7017–7024 | 8 of 8 |
| F1B4 | Source Data.xlsx [Fig2] L25:L32 | — (R's generator) | R: `set.seed(42)`, then `runif(1444, 0.4, 3.7)` | 1436–1443 | 8 of 8 |
| F1B5 | Source Data.xlsx [Fig2] M25:M32 | — (R's generator) | R: `set.seed(42)`, then `runif(1452, 0.8, 4.2)` | 1444–1451 | 8 of 8 |
| F2B1 | Source Data.xlsx [Fig3] J93:J100 | — (R's generator) | R: `set.seed(42)`, then `runif(2956, 1.5, 12.5)` | 2948–2955 | 8 of 8 |
| F2B2 | Source Data.xlsx [Fig3] L93:L100 | — (R's generator) | R: `set.seed(42)`, then `runif(2972, 45, 80.0)` | 2964–2971 | 8 of 8 |
| F3B1 | Source Data.xlsx [Fig6] B25:B32 | — (R's generator) | R: `set.seed(42)`, then `runif(1580, 32, 58.0)` | 1572–1579 | 8 of 8 |
| F3B2 | Source Data.xlsx [Fig6] C25:C32 | — (R's generator) | R: `set.seed(42)`, then `runif(1588, 24, 50.0)` | 1580–1587 | 8 of 8 |
| F3B3 | Source Data.xlsx [Fig6] D25:D32 | — (R's generator) | R: `set.seed(42)`, then `runif(1596, 28, 51.0)` | 1588–1595 | 8 of 8 |
| F3B4 | Source Data.xlsx [Fig6] D60:D67 | — (R's generator) | R: `set.seed(42)`, then `runif(3664, 29, 55.0)` | 3656–3663 | 8 of 8 |
| F3B5 | Source Data.xlsx [Fig6] E25:E32 | — (R's generator) | R: `set.seed(42)`, then `runif(1604, 21, 52.0)` | 1596–1603 | 8 of 8 |
| F3B6 | Source Data.xlsx [Fig6] E60:E67 | — (R's generator) | R: `set.seed(42)`, then `runif(3672, 30, 60.0)` | 3664–3671 | 8 of 8 |
| F3B7 | Source Data.xlsx [Fig6] F25:F32 | — (R's generator) | R: `set.seed(42)`, then `runif(1612, 29, 52.0)` | 1604–1611 | 8 of 8 |
| F4B1 | Source Data.xlsx [Fig7] C3:C43 | — (R's generator) | R: `set.seed(42)`, then `runif(3853, 7.5, 32.0)` | 3812–3852 | 41 of 41 |
| F4B2 | Source Data.xlsx [Fig7] G3:G43 | — (R's generator) | R: `set.seed(42)`, then `runif(3934, 18, 84.0)` | 3893–3933 | 41 of 41 |
| F4B3 | Source Data.xlsx [Fig7] K3:K43 | — (R's generator) | R: `set.seed(42)`, then `runif(4663, 7.5, 32.0)` | 4622–4662 | 41 of 41 |
| F4B4 | Source Data.xlsx [Fig7] O3:O43 | — (R's generator) | R: `set.seed(42)`, then `runif(4582, 27.5, 78.0)` | 4541–4581 | 41 of 41 |
| F4B5 | Source Data.xlsx [Fig7] B3:B42 | — (R's generator) | R: `set.seed(42)`, then `runif(3812, 3.75, 23.21)` | 3772–3811 | 40 of 40 |
| F4B6 | Source Data.xlsx [Fig7] F3:F42 | — (R's generator) | R: `set.seed(42)`, then `runif(3893, 5, 52.0)` | 3853–3892 | 40 of 40 |
| F4B7 | Source Data.xlsx [Fig7] J3:J42 | — (R's generator) | R: `set.seed(42)`, then `runif(4622, 3.75, 23.21)` | 4582–4621 | 40 of 40 |
| F4B8 | Source Data.xlsx [Fig7] N3:N42 | — (R's generator) | R: `set.seed(42)`, then `runif(4541, 52, 95.0)` | 4501–4540 | 40 of 40 |
| F5B1 | Source Data.xlsx [Fig9] B14:B21 | — (R's generator) | R: `set.seed(42)`, then `runif(10219, 9, 36.0)` | 10211–10218 | 8 of 8 |
| F5B2 | Source Data.xlsx [Fig9] B25:B32 | — (R's generator) | R: `set.seed(42)`, then `runif(10267, 15, 36.0)` | 10259–10266 | 8 of 8 |
| F5B3 | Source Data.xlsx [Fig9] C14:C21 | — (R's generator) | R: `set.seed(42)`, then `runif(10227, 20, 40.0)` | 10219–10226 | 8 of 8 |
| F5B4 | Source Data.xlsx [Fig9] D14:D21 | — (R's generator) | R: `set.seed(42)`, then `runif(10235, 2.6, 12.0)` | 10227–10234 | 8 of 8 |
| F5B5 | Source Data.xlsx [Fig9] D25:D32 | — (R's generator) | R: `set.seed(42)`, then `runif(10283, 2.6, 12.0)` | 10275–10282 | 8 of 8 |
| F6B1 | Source Data.xlsx [Figs1] C3:C13 | — (R's generator) | R: `set.seed(42)`, then `runif(4690, 17, 31.0)` | 4679–4689 | 11 of 11 |
| F6B2 | Source Data.xlsx [Figs1] M17:M27 | — (R's generator) | R: `set.seed(42)`, then `runif(1243, 48, 65.0)` | 1232–1242 | 11 of 11 |
| F6B3 | Source Data.xlsx [Figs1] M30:M40 | — (R's generator) | R: `set.seed(42)`, then `runif(1187, 36, 50.0)` | 1176–1186 | 11 of 11 |
| F6B4 | Source Data.xlsx [Figs1] L17:L24 | — (R's generator) | R: `set.seed(42)`, then `runif(1232, 45, 68.0)` | 1224–1231 | 8 of 8 |
| F6B5 | Source Data.xlsx [Figs1] L30:L37 | — (R's generator) | R: `set.seed(42)`, then `runif(1176, 34, 54.0)` | 1168–1175 | 8 of 8 |
| F7B1 | Source Data.xlsx [Figs5] D3:D10 | — (R's generator) | R: `set.seed(42)`, then `runif(2214, 9, 28.0)` | 2206–2213 | 8 of 8 |
| F7B2 | Source Data.xlsx [Figs5] E3:E10 | — (R's generator) | R: `set.seed(42)`, then `runif(2222, 9, 58.0)` | 2214–2221 | 8 of 8 |
| F7B3 | Source Data.xlsx [Figs5] C3:C10 | — (R's generator) | R: `set.seed(42)`, then `runif(2206, 2, 9.0)` | 2198–2205 | 8 of 8 |
| F8B1 | Source Data.xlsx [Figs6] C3:C10 | — (R's generator) | R: `set.seed(42)`, then `runif(2247, 3.6, 9.0)` | 2239–2246 | 8 of 8 |
| F8B2 | Source Data.xlsx [Figs6] B3:B10 | — (R's generator) | R: `set.seed(42)`, then `runif(2239, 19, 32.0)` | 2231–2238 | 8 of 8 |
| F9B1 | Source Data.xlsx [Figs8] D31:D38 | — (R's generator) | R: `set.seed(42)`, then `runif(1820, 39, 56.0)` | 1812–1819 | 8 of 8 |
| F9B2 | Source Data.xlsx [Figs8] E20:E27 | — (R's generator) | R: `set.seed(42)`, then `runif(865, 17, 38.0)` | 857–864 | 8 of 8 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py` and `replay.R`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `PMC11329676-hnscc-source-data.csv` | every cell of `Source Data.xlsx`, text as stored |
| `blocks.csv` | the 113 blocks: seed, first draw, length, sheet, cells, panel, group, bounds |
| `generate.R` | the complete generating program |
| `replay.py` | NumPy replay; writes `compare.csv`, exits non-zero on a mismatch |
| `replay.R` | the same comparison in base R |
| `compare.csv` | published, generated and diff for every cell |
| `checks.py` | p-values, formats, ranges, group sizes, stream layout, cells not reproduced |
| `tables.py` | prints this README's two tables |
| `transcribe.py` | writes the transcription from `sources/Source Data.xlsx` |
| `screen/` | column runs outside the seed-42 blocks and their `rngdetect screen` output |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.R`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
Rscript replay.R
Rscript generate.R
cd rngdetect_replay_kit && python replay.py && Rscript replay.R
```

**Funding stated** (Acknowledgements). "This work is supported by the National Natural Science Foundation of China (82173362, 81872409, 82304069, and 823B2079), Guangzhou Municipal Science and Technology Bureau (2024B03J1384), and China Postdoctoral Science Foundation (2023M734003)."
