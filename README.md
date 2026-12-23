# Improvement of "Early Estimates of the Impact of AI Within BEA's Industry Economic Accounts" (Highfill and Samuels)

BEA Working Paper WP2026-3, Bureau of Economic Analysis, February 2026.

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: Python code, written from the
paper by the census project, that goes from public agency tables to the paper's main estimate (productivity growth after 2021 in industries
that use AI intensively, against the others). It gives 2.1461 against the published 2.146. Everything is in `improved/`. It holds none of the
authors' materials and no input data.

## Where to get the original materials

- **The paper**: https://doi.org/10.66137/PEVZ1322. The authors published no code and no data file for it. Section 2 of the report lists the
  places searched.
- **BEA-BLS Integrated Industry-Level Production Account, release of 25 April 2025** (public): three workbooks at BEA's addresses in
  `improved/inputs/SOURCES.tsv`. The page of the account is
  https://www.bea.gov/data/special-topics/integrated-industry-level-production-account-klems. It now shows the release of April 2026, one
  workbook of which serves a side comparison.
- **Annual Business Survey 2023, Table 74 of NSF 25-303** (public):
  https://ncses.nsf.gov/pubs/nsf25303/assets/data-tables/tables/nsf25303-tab074.xlsx.
- **Annual Business Survey 2019, table AB1800TCB01A** (public): https://www2.census.gov/programs-surveys/abs/data/2018/AB1800TCB01A.zip.

All addresses, dates and checksums are in `improved/inputs/SOURCES.tsv`. No input needs a sign-in or a key.

## Running

Python 3.11. From `improved/`:

    pip install -r requirements.txt
    sh run.sh      # downloads the inputs (about 3 MB), runs the chain and the checks; under a minute
