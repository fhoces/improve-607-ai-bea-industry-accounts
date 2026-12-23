"""AI use by sector in 2022 and 2018 from the Annual Business Survey tables, and the quartiles of the 19 sectors.
Output: out/ai_use.tsv. AI use = every positive answer, tests included; "don't know" stays in the base."""
import csv, io, math, os, zipfile
import openpyxl
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECTORS = ["11", "21", "22", "23", "31-33", "42", "44-45", "48-49", "51", "52", "53", "54", "55", "56", "61", "62", "71", "72", "81"]

USED_2018 = ["Tested, but did not use in production or service", "Low use", "Moderate use", "High use"]  # "Total use" is a subtotal

def read_2022():
    """Table 74 of NSF 25-303: percent of companies, by answer. Returns {sector: (not used, used, don't know)}."""
    ws = openpyxl.load_workbook(os.path.join(ROOT, "inputs/abs/nsf25303-tab074.xlsx"), data_only=True).active
    out = {}
    for r in ws.iter_rows(min_row=5, values_only=True):
        if r[0] is None or r[1] is None: continue
        code = str(r[1]).replace("\u2013", "-").removesuffix(".0")
        key = "all" if str(r[0]).strip() == "All industries" else code
        if key == "all" or key in SECTORS:
            na, no, test, used, dk = (float(r[i]) for i in (4, 6, 8, 10, 12))
            out[key] = (na + no, test + used, dk)
    return out

def read_2018():
    """AB1800TCB01A: number of firms by answer (codes B01 to B06), United States."""
    n = {}
    with zipfile.ZipFile(os.path.join(ROOT, "inputs/abs/AB1800TCB01A.zip")) as z:
        for r in csv.DictReader(io.TextIOWrapper(z.open("AB1800TCB01A.dat"), "utf-8", errors="replace"), delimiter="|"):
            if r["GEO_TTL"] != "United States" or not r["TECHUSE_TTL"].startswith("Artificial Intelligence"): continue
            key = "all" if r["NAICS2017"] == "00" else r["NAICS2017"]
            if key == "all" or key in SECTORS:
                n.setdefault(key, {})[r["TECHUSE_TTL"].split(": ", 1)[1]] = (r["FIRMPDEMP"], r["FIRMPDEMP_F"], r["FIRMPDEMP_PCT"])
    out = {}
    for k, d in n.items():
        g = lambda a: float(d[a][2] or 0)
        out[k] = (g("Did not use"), sum(g(a) for a in USED_2018),
                  sum(g(a) for a in d if a.lower().startswith("don")))
    return out, n

def quartile_cut(values, p):
    """k-th ordered value, k = n x p rounded up."""
    v = sorted(values); return v[math.ceil(len(v) * p) - 1]

def main():
    y22, (y18, raw18) = read_2022(), read_2018()
    rows, res = [], {}
    for name, y in (("2022", y22), ("2018", y18)):
        assert set(y) == set(SECTORS) | {"all"}, set(SECTORS) ^ set(y)
        use = {s: round(y[s][1], 6) for s in SECTORS}
        q1, q3 = quartile_cut(use.values(), .25), quartile_cut(use.values(), .75)
        res[name] = dict(all=y["all"], use=use, q1=q1, q3=q3, low=[s for s in SECTORS if use[s] <= q1], top=[s for s in SECTORS if use[s] >= q3])
    with open(os.path.join(ROOT, "out/ai_use.tsv"), "w") as o:
        o.write("sector\tai_use_2022\ttop_2022\tai_use_2018\ttop_2018\n")
        for s in SECTORS:
            o.write(f"{s}\t{res['2022']['use'][s]:.1f}\t{int(s in res['2022']['top'])}\t{res['2018']['use'][s]:.1f}\t{int(s in res['2018']['top'])}\n")
    return res, raw18

if __name__ == "__main__":
    res, raw = main()
    for y, r in res.items(): print(y, r)
    print(raw["all"])
