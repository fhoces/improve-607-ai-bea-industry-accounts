"""The second check: the main estimate once more, by another route, from the same public files. It uses none of the other scripts,
and its first line uses no number of the paper (the third line tries the cut of 7.1 percent that the paper prints).
Output: out/second_check.txt. Route: ordinary least squares with a full set of industry and year dummies, and
the imputation estimator from the same dummies fitted on the untreated observations. Then the same with other sets of sectors."""
import os, re, warnings
import numpy as np, pandas as pd
warnings.filterwarnings("ignore")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); IN = os.path.join(ROOT, "inputs/")
ACC = IN + "ilpa/BEA-BLS-industry-level-production-account-1998-2023-CONTR.xlsx"
use = {}                                                 # sector -> percent of companies that used or tested AI in 2022
for _, r in pd.read_excel(IN + "abs/nsf25303-tab074.xlsx", header=None).iterrows():
    code = str(r[1]).replace("\u2013", "-").removesuffix(".0").strip()
    if re.fullmatch(r"\d\d(-\d\d)?", code): use[code] = round(float(r[8]) + float(r[10]), 1)
use = pd.Series(use).sort_values(); assert len(use) == 19

def sector(naics):
    two = int(str(naics).strip()[:2])
    return next(k for k in use.index if int(k[:2]) <= two <= int(k[-2:]))

g = pd.read_excel(ACC, sheet_name="Contributions to GO growth", header=2)
w = g[g.component.astype(str).str.strip() == "Integrated TFP Growth"].drop(columns="component").set_index("Industry Description").astype(float)
w.columns = [int(c) for c in w.columns]; w.index = [" ".join(i.split()) for i in w.index]
n = pd.read_excel(ACC, sheet_name="NAICS codes", header=None).iloc[4:]
naics = {" ".join(str(a).split()): b for a, b in zip(n[0], n[2])}
naics["Publishing industries, except internet (includes software)"] = 511         # two names are written otherwise in the first sheet
naics["Data processing, internet publishing, and other information services"] = 518
w = w.drop(index=["Federal", "State and local"]); s = pd.Series({i: sector(naics[i]) for i in w.index})
assert w.shape == (61, 26) and w.notna().all().all()

def estimate(w, top):
    L = w.stack().reset_index(); L.columns = ["i", "t", "y"]; sec = L.i.map(s); y = L.y.to_numpy()
    d = (sec.isin(top) & (L.t >= 2022)).to_numpy(float)
    X = np.column_stack([d, pd.get_dummies(L.i, dtype=float), pd.get_dummies(L.t, dtype=float).iloc[:, 1:]])
    A = np.linalg.inv(X.T @ X); b = A @ X.T @ y; e = y - X @ b
    u = np.array([X[sec == q].T @ e[sec == q] for q in sec.unique()]); G, N, K = len(u), len(y), 1 + w.shape[1]
    se = np.sqrt((A @ u.T @ u @ A)[0, 0] * G / (G - 1) * (N - 1) / (N - K))
    c = np.linalg.lstsq(X[d == 0][:, 1:], y[d == 0], rcond=None)[0]
    return b[0], se, (y - X[:, 1:] @ c)[d == 1].mean(), int(d.sum()), N

out = ["sectors with high AI use | effect, dummy regression | standard error | effect, imputation | treated | observations"]
def line(label, *a): b = estimate(*a); out.append(f"{label} | {b[0]:.6f} | {b[1]:.4f} | {b[2]:.6f} | {b[3]} | {b[4]}")
top = list(use.index[-5:])
line("the five highest (" + ", ".join(sorted(top)) + ")", w, top)
line("above the 15th ordered value of 19, not at it (sector 55 leaves)", w, list(use.index[use > use.iloc[14]]))
line("at or above 7.1 percent (sectors 52 and 71 enter)", w, list(use.index[use >= 7.1]))
for k in sorted(top): line(f"the five highest, sector {k} left out of the data", w[s != k], [x for x in top if x != k])
print("\n".join(out)); open(os.path.join(ROOT, "out/second_check.txt"), "w").write("\n".join(out) + "\n")
