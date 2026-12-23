"""Download the public input files, or check the ones already there. Usage: python3 code/fetch.py
Writes inputs/SOURCES.tsv (file, address, date, sha256). Stops when a file differs from the recorded sha256."""
import csv, datetime, hashlib, os, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BEA, CEN = "https://www.bea.gov/sites/default/files/", "https://www2.census.gov/programs-surveys/abs/data/2018/"
F = {
 "ilpa/BEA-BLS-industry-level-production-account-1998-2023-CONTR.xlsx": BEA + "2025-04/BEA-BLS-industry-level-production-account-1998-2023-CONTR.xlsx",
 "ilpa/BEA-BLS-industry-level-production-account-1997-2023.xlsx": BEA + "2025-04/BEA-BLS-industry-level-production-account-1997-2023.xlsx",
 "ilpa/BEA-BLS-industry-level-production-account-Expanded-Capital-Detail-1998-2023-CONTR.xlsx": BEA + "2025-04/BEA-BLS%20industry-level-production-account-Expanded-Capital-Detail-1998-2023-CONTR.xlsx",
 "ilpa/BEA-BLS-industry-level-production-account-1998-2024-CONTR.xlsx": BEA + "2026-04/BEA-BLS-industry-level-production-account-1998-2024-CONTR.xlsx",
 "abs/nsf25303-tab074.xlsx": "https://ncses.nsf.gov/pubs/nsf25303/assets/data-tables/tables/nsf25303-tab074.xlsx",
 "abs/AB1800TCB01A.zip": CEN + "AB1800TCB01A.zip",
}
src = os.path.join(ROOT, "inputs/SOURCES.tsv")
old = {r["file"]: r for r in csv.DictReader(open(src), delimiter="\t")} if os.path.exists(src) else {}
out = []
for f, url in F.items():
    p = os.path.join(ROOT, "inputs", f); os.makedirs(os.path.dirname(p), exist_ok=True)
    if not os.path.exists(p):
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "curl/8"}), timeout=120) as r, open(p, "wb") as o:
            o.write(r.read())
    h = hashlib.sha256(open(p, "rb").read()).hexdigest()
    if f in old and old[f]["sha256"] != h:
        raise SystemExit(f"{f}: sha256 differs from the recorded one: the agency changed the file")
    out.append([f, url, old.get(f, {}).get("date") or datetime.date.today().isoformat(), h])
    print("ok", f)
with open(src, "w", newline="") as o:
    w = csv.writer(o, delimiter="\t"); w.writerow(["file", "address", "date", "sha256"]); w.writerows(out)
