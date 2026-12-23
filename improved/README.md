# AI use and productivity growth by industry: code for a published estimate

Python code, written from the paper, for the main estimate of Tina Highfill and Jon D. Samuels, "Early Estimates of the Impact of AI Within
BEA's Industry Economic Accounts" (BEA Working Paper WP2026-3, February 2026): after 2021, productivity (TFP) grows about 2 percentage
points a year faster in industries that use AI intensively. The authors publish no code or data file. This code is not theirs.

Result: 2.1461 against the published 2.146 (standard error 0.5988 against 0.599). See the report, [IMPROVEMENT-REPORT.md](../IMPROVEMENT-REPORT.md).

## Run
`pip install -r requirements.txt`, then `sh run.sh`. It downloads about 3 MB of public files and takes under a minute. There are
no switches. Tested with Python 3.11.

## Scripts (folder `code/`)
- `fetch.py`: downloads the six public files and stops if one differs from the recorded sha256 (`inputs/SOURCES.tsv`).
- `ai_use.py`: share of companies that used or tested AI, by sector, 2022 and 2018, and the top quartile. Writes `out/ai_use.tsv`.
- `panel.py`: 61 private industries by 26 years, each component of output growth, with the sector and the indicator. Productivity growth is
  taken as the accounts publish it. Writes `out/panel.csv` (not kept in the repository).
- `estimate.py`: the imputation estimator of Borusyak, Jaravel and Spiess (2024) and the two-way regression with clustered standard errors.
- `checks.py`: every comparison with the paper. Writes `out/checks.txt` and `out/comparison.tsv`. The published numbers are only in this file.
- `second_check.py`: the main estimate once more, by another route and without the other scripts, and with other sets of sectors. Writes
  `out/second_check.txt`.

## Inputs (all public, no sign-in, no key)
- BEA-BLS Integrated Industry-Level Production Account, release of 25 April 2025 (three workbooks), and the growth workbook of April 2026 for
  a side comparison. Bureau of Economic Analysis.
- Annual Business Survey 2023, Table 74 of NSF 25-303. National Center for Science and Engineering Statistics.
- Annual Business Survey 2019, table AB1800TCB01A. Census Bureau.

`out/choices.tsv` lists every choice that the paper does not settle.
