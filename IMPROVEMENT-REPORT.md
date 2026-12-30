# Improvement report: Early Estimates of the Impact of AI Within BEA's Industry Economic Accounts

| | |
|---|---|
| Study | Early Estimates of the Impact of AI Within BEA's Industry Economic Accounts |
| Authors | Tina Highfill and Jon D. Samuels, 2026 |
| Version used | BEA Working Paper WP2026-3, February 2026, https://doi.org/10.66137/PEVZ1322 |
| Census score before | 2 of 6: code and data not published; the inputs are public tables of statistical agencies, which count as raw data |
| Census score after | 6 of 6: the whole chain runs from the agencies' public tables and gives the published number; mark "our code" |
| Date | 23 December 2026 |
| Done by | Claude Opus 5.6, under the census project's improvement protocol; the second check was made by another run of the same model |
| Cost | 3.91 dollars at API list prices: 2.03 for the searches, the code and its checks and 1.88 for the second check and this repository |

## 1. Summary
The paper names its public sources and its equation, but publishes no code and does not say which release of the accounts or which survey
table it used. This work identifies both and adds Python code from the public files to the main table. The main estimate comes out at 2.1461
against the published 2.146 (Table 4, row 1), which moves the study from 2 to 6 of 6.

The code starts from productivity growth by industry as the accounts publish it, ready made. It counts as a start from raw data because the
census treats an agency's published tables as raw. The regression and the sorting of industries by AI use are the paper's own calculation,
and those are redone here.

## 2. What the authors published
The paper only. Searched on 22 and 23 December 2026:
- BEA: the page of the paper, the authors' pages and the page of the accounts hold no code and no data file of this paper.
- GitHub, DataCite (Harvard Dataverse, openICPSR, Zenodo, Dryad), Zenodo, and Hugging Face (22 December): nothing.
- OSF: nothing on 22 December. It was not asked again on 23 December, because it refuses scripts.
- One author's own website shows an empty page to a script, so it was not checked. The authors were not contacted.

## 3. What was improved
- The release of the accounts: 25 April 2025, the only one that ends in 2023. Archived copies of BEA's page from July 2025, January 2026 and
  March 2026 link it. BEA still serves the files.
- The table of AI use: Table 74 of NSF 25-303 (Annual Business Survey 2023). For 2018: table AB1800TCB01A of the Census Bureau (Annual
  Business Survey 2019).
- `improved/code/`: AI use by sector, the panel of 61 industries and 26 years, the two estimators, the comparison with the paper, and a second
  computation of the main number that shares no code with the first.

## 4. How it was checked
The rule (within 4 percent of 2.146, same sign) and the choices were written before any mean or regression was computed. The second check
confirmed this from the time-stamped record of the work and the checksum of the plan. The first estimate is the one reported, and nothing was
changed after it. Before it, one error of this code was corrected (a subtotal of the 2018 survey counted twice).
- Main number: 2.1461 against 2.146. It also rounds to the printed digits. Standard error 0.5988 against 0.599.
- AI use in 2022: 70.2, 5.2 and 24.6 percent, as printed in Table 1. The five sectors with the highest use are those of the paper's Table 2.
- Observations: 1586, 1200, 264, 100 and 22, as printed under Table 3.
- 22 of the paper's 38 outcomes can be computed from public files. For these, all 110 means of Table 3 agree within 0.005. So do the 88
  numbers of Table 4 that were compared (interaction, its standard error, constant, R-squared) and 44 of Table 5 (interaction and its standard
  error). On a stricter count, 235 of the 242 equal the printed digits. The other 7 are all in the row for labor productivity, off by less than
  0.002; that growth rate is computed here from an index, and the difference is not explained.

The second check, by another run that did not build the code:
- It downloaded the six files again from the agencies' own addresses. All six checksums are the recorded ones. The three workbooks
  of the accounts behind the estimates state the release date of 25 April 2025.
- It wrote its own regression from those files (`code/second_check.py`). It gives 2.146090 and a standard error of 0.5988.
- It replaced the published numbers of Tables 3 to 5 in the comparison script with false ones. The estimates did not move. The scripts that
  compute the estimates hold no number of the paper.
- The rule is not loose: of all 11,628 sets of five sectors, 159 give a number that would pass it, and 3 round to 2.146.

What fell short:
- The upper quartile value of AI use in 2022 is 7.5 percent here and 7.1 in the paper (note to Table 2). The five sectors are the same. The
  difference is not explained. In the survey table, finance and insurance (7.2) and arts and entertainment (7.1) also reach 7.1, and the
  paper's Table 2 does not list them. With those two added, the estimate is 1.215 (standard error 0.859).
- For 2018, the shares "not used" and "don't know" are 91.3 and 5.3 against 89.9 and 6.7. The share that used AI agrees (3.4).
- For 2018, one of the five lowest sectors differs (accommodation and food services instead of mining), and the lower quartile value is 2.1
  against 2.0. The five highest sectors agree, so Table 5 does too. None of the 2018 numbers enters the main estimate.

## 5. What it does not do
- It does not say that AI caused the difference. Two years after and eleven AI-intensive industries carry the estimate. With one of the five
  sectors left out of the data, it ranges from 1.77 to 2.55.
- It does not rebuild productivity growth from output and inputs. The accounts publish it ready made, and this code starts from there.
- It does not cover 16 of the 38 outcomes (rows 3 to 18 of Table 4). They compare workers by age and education and come from an internal labor
  database that is not public. The paper's findings on younger and less educated workers rest on them and are not checked here.
- The number depends on the release: with the April 2026 revision of the accounts and the same years, it is 2.469 (standard error 0.687).

## 6. Choices the paper does not state
The release, the survey table, the percentile rule and the sector of each industry. Each is in `improved/out/choices.tsv` with its reason.
- The percentile rule takes the 15th of the 19 ordered values and counts the sector at that value as AI intensive. When it was written, the
  sector shares and the paper's list of five sectors were both known, but no estimate was. Without the sector at the cut (management of
  companies), the estimate is 1.943. The paper lists that sector.
- The paper cites the imputation estimator of Borusyak, Jaravel and Spiess (2024). In this panel it gives the same coefficient as the ordinary
  two-way regression. The printed standard errors are those of the ordinary regression, clustered by sector.

## 7. How to get the data
All six files are public, with no sign-in and no key. `improved/code/fetch.py` downloads them from the Bureau of Economic Analysis, the
National Center for Science and Engineering Statistics and the Census Bureau, and checks each against its recorded sha256. The repository
holds no data.

## 8. How to run it
Python 3.11 with the packages of `improved/requirements.txt`. From the folder `improved/`:

    pip install -r requirements.txt
    sh run.sh

It downloads about 3 MB and takes under a minute.

## 9. Files
`improved/`: `code/`, `run.sh`, `requirements.txt`, `README.md`, `inputs/SOURCES.tsv`, and `out/` with `checks.txt`, `second_check.txt`,
`comparison.tsv`, `choices.tsv` and `ai_use.tsv`. Running the code also writes `out/panel.csv`, the agencies' numbers in one table, which
is not kept here. The authors' paper is not here: the top `README.md` says where it is.

## Note of 29 December 2026: the 10 percent match rule

On 29 December 2026 the project lead changed the census project's match rule: a re-run number matches when it is within 10 percent of the printed number and in the same direction. The condition that it also round to the printed digits was dropped, and a printed bound is compared as the printed number. The rules for a match stated in this file are those in force when it was written (within 4 percent, and in some cases rounding to the printed digits). Under the new rule the level of this study, 6 of 6, does not change.
