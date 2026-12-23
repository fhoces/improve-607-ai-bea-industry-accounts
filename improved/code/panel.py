"""The panel: 61 private industries by 26 years (1998 to 2023), one column per component of output growth.
Growth is log growth in percentage points, as printed in the accounts. Output: out/panel.csv"""
import math, os, re
import openpyxl, pandas as pd
import ai_use
ROOT = ai_use.ROOT
D = os.path.join(ROOT, "inputs/ilpa/")
MAIN = D + "BEA-BLS-industry-level-production-account-1998-2023-CONTR.xlsx"
CAPITAL = D + "BEA-BLS-industry-level-production-account-Expanded-Capital-Detail-1998-2023-CONTR.xlsx"
LEVELS = D + "BEA-BLS-industry-level-production-account-1997-2023.xlsx"
NEW = D + "BEA-BLS-industry-level-production-account-1998-2024-CONTR.xlsx"
TFP = "Integrated TFP Growth"
# the industry names of the growth sheet that differ from the sheet "NAICS codes"
ALIAS = {"Publishing industries, except internet (includes software)": "Publishing industries (includes software)",
         "Data processing, internet publishing, and other information services": "Information and data processing services",
         "Federal": "Federal government", "State and local": "State and local government"}

def sheet_rows(path, sheet):
    return list(openpyxl.load_workbook(path, data_only=True)[sheet].iter_rows(values_only=True))

def sector_of(naics):
    two = str(naics).strip()[:2]
    return {"31": "31-33", "32": "31-33", "33": "31-33", "44": "44-45", "45": "44-45", "48": "48-49", "49": "48-49"}.get(two, two)

def industry_sectors(path=MAIN):
    out = {}
    for r in sheet_rows(path, "NAICS codes"):
        if r[0] and len(r) > 2 and r[2] and r[0] != "Descriptions":
            out[" ".join(str(r[0]).split())] = "public" if str(r[2]).strip() == "NA" else sector_of(r[2])
    return out

def components(path, last=2023):
    """The sheet "Contributions to GO growth" as a long table: industry, year, component, value."""
    rows = sheet_rows(path, "Contributions to GO growth")
    head = next(i for i, r in enumerate(rows) if r[0] == "Industry Description")
    years = [int(y) for y in rows[head][2:] if y is not None]
    out = []
    for r in rows[head + 1:]:
        if r[1] is None: continue
        for y, v in zip(years, r[2:]):
            if y <= last: out.append((" ".join(str(r[0]).split()), y, str(r[1]).strip(), float(v)))
    d = pd.DataFrame(out, columns=["industry", "year", "component", "value"])
    assert not d.duplicated(["industry", "year", "component"]).any()
    return d.pivot(index=["industry", "year"], columns="component", values="value").reset_index()

def labor_productivity():
    rows = sheet_rows(LEVELS, "Integrated Labor Productivity")
    head = next(i for i, r in enumerate(rows) if r[0] == "Industry Description")
    years = [int(y) for y in rows[head][1:] if y is not None]
    out = []
    for r in rows[head + 1:]:
        if r[0] is None or r[1] is None or len(r) < 3: continue
        v = [float(x) for x in r[1:len(years) + 1]]
        out += [(" ".join(str(r[0]).split()), y, 100 * math.log(b / a)) for y, a, b in zip(years[1:], v, v[1:])]
    return pd.DataFrame(out, columns=["industry", "year", "Labor productivity"])

def attach(d):
    sec, use = industry_sectors(), ai_use.main()[0]
    d["sector"] = [sec[ALIAS.get(i, i)] for i in d.industry]
    d = d[d.sector != "public"].copy()
    d["top2022"] = d.sector.isin(use["2022"]["top"]).astype(int)
    d["top2018"] = d.sector.isin(use["2018"]["top"]).astype(int)
    d["post"] = (d.year >= 2022).astype(int)
    return d.sort_values(["industry", "year"]).reset_index(drop=True)

def build():
    d = components(MAIN)
    c = components(CAPITAL)
    extra = [x for x in c.columns if x not in d.columns]
    d = d.merge(c[["industry", "year"] + extra], on=["industry", "year"], validate="1:1")
    lp = labor_productivity()
    m = d.merge(lp, on=["industry", "year"], how="left", validate="1:1")
    return attach(m)

if __name__ == "__main__":
    p = build(); p.to_csv(os.path.join(ROOT, "out/panel.csv"), index=False)
    print(p.shape, p.industry.nunique(), "industries", p.year.min(), p.year.max(), "missing cells:", int(p.isna().sum().sum()))
    print(p.drop_duplicates("industry").groupby(["top2022", "sector"]).industry.count())
