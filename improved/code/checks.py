"""All comparisons with the paper. Output: out/checks.txt and out/comparison.tsv. The published numbers sit here and nowhere
else: no other script reads them."""
import itertools, os
import numpy as np
import ai_use, estimate, panel
ROOT = ai_use.ROOT
# file name -> (paper's name, Table 3: full, nonAI pre, AI pre, nonAI post, AI post; Table 4: b, se, const, r2; Table 5: b, se)
P = {
 "Integrated TFP Growth": ("TFP", (.483,.472,.747,-.411,2.01), (2.146,.599,.454,.092), (.912,.987)),
 "Labor productivity": ("ALP", (1.467,1.241,2.912,.02,2.991), (1.300,.700,1.449,.159), (.550,.590)),
 "Gross Output": ("Gross Output", (1.687,.998,4.033,2.97,5.288), (-.717,.772,1.697,.324), (-1.391,.684)),
 "Capital": ("Total Capital", (.495,.331,1.288,.296,.796), (-.457,.374,.501,.517), (-.421,.296)),
 "Labor": ("Total Labor", (.247,.069,.742,.942,.856), (-.758,.242,.258,.368), (-.859,.254)),
 "Intermediate Inputs": ("Intermediate Input", (.462,.125,1.256,2.143,1.625), (-1.649,.585,.484,.196), (-1.024,.894)),
 "Software Capital": ("Software", (.101,.057,.287,.082,.36), (.0477,.130,.100,.706), (.0910,.100)),
 "R&D Capital": ("R&D", (.066,.047,.132,.095,.201), (.0205,.0269,.0661,.774), (.0234,.0229)),
 "IT Capital": ("IT Hardware", (.11,.056,.381,.014,.193), (-.145,.0333,.112,.608), (-.152,.0257)),
 "Computer hardware": ("Computers", (.063,.041,.186,.005,.07), (-.0808,.0388,.0642,.362), (-.0977,.0294)),
 "Communications equipment": ("Communication Equipment", (.047,.016,.195,.008,.123), (-.0642,.0261,.0474,.889), (-.0548,.0252)),
 "Instruments and other office equipment": ("Instruments", (.009,.007,.02,.01,.008), (-.0144,.0118,.00968,.711), (-.00454,.00983)),
 "Other equipment": ("Other Equipment", (.055,.06,.057,.012,-.025), (-.0339,.0771,.0558,.373), (-.00126,.0668)),
 "Structures, land, and inventories": ("Structures, Land, Inventories", (.096,.072,.205,.087,.106), (-.113,.0408,.0974,.282), (-.103,.0362)),
 "Transportation equipment": ("Transportation Equip", (.041,.031,.116,-.005,-.082), (-.161,.182,.0435,.359), (-.229,.146)),
 "Entertainment Originals Capital": ("Entertainment Originals", (.016,0,.09,.002,.034), (-.0580,.0426,.0166,.770), (-.0461,.0374)),
 "Other Capital": ("Other Capital", (.202,.171,.397,.103,.008), (-.322,.294,.206,.340), (-.337,.232)),
 "College Labor": ("College Labor", (.299,.177,.745,.507,.676), (-.399,.137,.305,.294), (-.410,.135)),
 "Non-College Labor": ("Non College Labor", (-.052,-.107,-.003,.435,.18), (-.359,.137,-.0468,.365), (-.449,.136)),
 "Energy": ("Energy Intermediates", (-.041,-.065,.013,.096,-.012), (-.187,.158,-.0388,.091), (-.205,.166)),
 "Materials": ("Materials Intermediates", (-.094,-.16,.136,.071,-.035), (-.402,.367,-.0884,.216), (-.403,.382)),
 "Purchased-services": ("Services Intermediates", (.597,.35,1.107,1.975,1.672), (-1.059,.504,.612,.120), (-.415,.795)),
}
L = []
def say(*a): s = " ".join(str(x) for x in a); print(s); L.append(s)
ok = lambda t: "ok" if t else "DIFFERS"

def groups(d, y, top="top2022"):
    g = lambda q: d.loc[q, y].mean()
    a, b = d[top] == 1, d.post == 1
    return (d[y].mean(), g(~a & ~b), g(a & ~b), g(~a & b), g(a & b))

def main():
    res, _ = ai_use.main(); d = panel.build()
    say("D1. AI use by firms (percent), paper Table 1 and Table 2")
    for y, t in (("2022", (70.2, 5.2, 24.6)), ("2018", (89.9, 3.4, 6.7))):
        o = [round(v, 1) for v in res[y]["all"]]
        say(f"  {y} not used / used / don't know: {o} against {list(t)}", *[ok(abs(a - b) < .05) for a, b in zip(o, t)])
    for y, t in (("2022", (["51","53","54","55","61"], ["11","21","23","48-49","72"], 2.1, 7.1)), ("2018", (["51","52","53","54","55"], ["11","21","23","71","81"], 2.0, 3.8))):
        r = res[y]
        say(f"  {y} highest quartile {r['top']}", ok(r["top"] == t[0]), f"| lowest {r['low']} against {t[1]}", ok(r["low"] == t[1]), f"| cuts {r['q1']}, {r['q3']} against {t[2]}, {t[3]}")
    a, b = d.top2022 == 1, d.post == 1
    n = [len(d), (~a & ~b).sum(), (a & ~b).sum(), (~a & b).sum(), (a & b).sum()]
    say("D2. observations", [int(x) for x in n], "against [1586, 1200, 264, 100, 22]", ok(n == [1586, 1200, 264, 100, 22]))
    say("\nD3. Table 3 means (ours | paper), D4. Table 4 (ours | paper), Table 5 (ours | paper)")
    out = [["component", "statistic", "ours", "paper"]]; c3 = c4 = n3 = n4 = c5 = n5 = 0; miss = []
    for y, (name, t3, t4, t5) in P.items():
        g = groups(d, y); imp, nt = estimate.imputation(d, y); w = estimate.two_way(d, y); w5 = estimate.two_way(d, y, "top2018")
        assert abs(imp - w["b"]) < 1e-9 and abs(imp - ((g[4] - g[2]) - (g[3] - g[1]))) < 1e-9 and nt == 22
        o4 = (w["b"], w["se"], w["const"], w["r2"]); o5 = (w5["b"], w5["se"])
        for lab, o, t in zip(("full", "nonAI to 2021", "AI to 2021", "nonAI after", "AI after"), g, t3):
            out.append([name, "T3 " + lab, f"{o:.4f}", t]); n3 += 1; hit = abs(o - t) <= .005; c3 += hit
            if not hit: miss.append((name, "T3 " + lab, round(o, 4), t))
        for lab, o, t in zip(("interaction", "standard error", "constant", "R2"), o4, t4):
            out.append([name, "T4 " + lab, f"{o:.4f}", t]); n4 += 1; hit = abs(o - t) <= .005; c4 += hit
            if not hit: miss.append((name, "T4 " + lab, round(o, 4), t))
        for lab, o, t in zip(("interaction", "standard error"), o5, t5):
            out.append([name, "T5 " + lab, f"{o:.4f}", t]); n5 += 1; c5 += abs(o - t) <= .005
        say(f"  {name:30s} T3", " ".join(f"{o:.3f}|{t}" for o, t in zip(g, t3)), "| T4", " ".join(f"{o:.3f}|{t}" for o, t in zip(o4, t4)), "| T5", " ".join(f"{o:.3f}|{t}" for o, t in zip(o5, t5)))
    say(f"  cells within 0.005: Table 3 {c3} of {n3}, Table 4 {c4} of {n4}, Table 5 {c5} of {n5}")
    for m in miss: say("   beyond 0.005:", *m)
    y = "Integrated TFP Growth"; imp, _ = estimate.imputation(d, y); w = estimate.two_way(d, y)
    say("\nMAIN. TFP interaction, imputation estimator:", f"{imp:.6f} against 2.146, ratio {imp / 2.146:.5f}", "MATCH" if 2.146 * .96 <= imp <= 2.146 * 1.04 else "MISS")
    say(f"  standard error (two-way regression, 19 clusters) {w['se']:.4f} against 0.599; rounds to 2.146: {round(imp, 3) == 2.146}")
    say("\nDiagnostics (not the main number)")
    new = panel.attach(panel.components(panel.NEW))
    b2, _ = estimate.imputation(new, y); w2 = estimate.two_way(new, y)
    say(f"  release of April 2026, years to 2023: {b2:.4f} (standard error {w2['se']:.4f})")
    s = sorted(set(d.sector)); e = []
    for c in itertools.combinations(s, 5):
        d["alt"] = d.sector.isin(c).astype(int); g = groups(d, y, "alt"); e.append((g[4] - g[2]) - (g[3] - g[1]))
    e = np.array(e)
    say(f"  all {len(e)} sets of five sectors: {int(((e >= 2.146*.96) & (e <= 2.146*1.04)).sum())} pass the 4 percent rule, {int((np.abs(e - 2.146) < .0005).sum())} round to 2.146; zero effect fails")
    open(os.path.join(ROOT, "out/checks.txt"), "w").write("\n".join(L) + "\n")
    open(os.path.join(ROOT, "out/comparison.tsv"), "w").write("\n".join("\t".join(map(str, r)) for r in out) + "\n")

if __name__ == "__main__": main()
