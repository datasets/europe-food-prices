#!/usr/bin/env python3
"""What food costs in 35 European countries, by product and month since 2017, from Eurostat's consumer price index
(table prc_hicp_minr).

python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
Python standard library only.
"""
import csv, datetime, gzip, io, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
API = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/prc_hicp_minr/"
PRODUCTS = {"CP011": "all_food", "CP01113": "bread_and_bakery", "CP01115": "pasta", "CP01122": "fresh_meat", "CP01131": "fresh_fish", "CP01141": "whole_milk", "CP01145": "cheese", "CP01148": "eggs",
            "CP01152": "butter", "CP01151": "vegetable_oils", "CP0116": "fruit_and_nuts", "CP0117": "vegetables", "CP01175": "potatoes", "CP01181": "sugar", "CP01185": "chocolate", "CP0122": "coffee"}
TABLES = {"food": ("M.I15." + "+".join(PRODUCTS) + ".?format=TSV&startPeriod=2015-01", "prc_hicp_minr-food.tsv.gz", "freq,unit,coicop18,geo", "M,I15")}
# Eurostat code: (our code, name)
GEO = {"EU27_2020": ("EU27", "European Union"), "EA21": ("EA21", "Euro area"), "AL": ("AL", "Albania"), "AT": ("AT", "Austria"), "BE": ("BE", "Belgium"), "BG": ("BG", "Bulgaria"), "CH": ("CH", "Switzerland"), "CY": ("CY", "Cyprus"), "CZ": ("CZ", "Czechia"), "DE": ("DE", "Germany"), "DK": ("DK", "Denmark"), "EE": ("EE", "Estonia"), "EL": ("GR", "Greece"),
       "ES": ("ES", "Spain"), "FI": ("FI", "Finland"), "FR": ("FR", "France"), "HR": ("HR", "Croatia"), "HU": ("HU", "Hungary"), "IE": ("IE", "Ireland"), "IS": ("IS", "Iceland"), "IT": ("IT", "Italy"), "LT": ("LT", "Lithuania"), "LU": ("LU", "Luxembourg"), "LV": ("LV", "Latvia"), "ME": ("ME", "Montenegro"), "MK": ("MK", "North Macedonia"), "MT": ("MT", "Malta"), "NL": ("NL", "Netherlands"), "NO": ("NO", "Norway"), "PL": ("PL", "Poland"),
       "PT": ("PT", "Portugal"), "RO": ("RO", "Romania"), "RS": ("RS", "Serbia"), "SE": ("SE", "Sweden"), "SI": ("SI", "Slovenia"), "SK": ("SK", "Slovakia"), "TR": ("TR", "Turkey")}
LEFT_OUT = {"EA", "EA19", "EA20", "EU", "EEA", "GE", "XK"}   # older or changing make-ups of the areas; Georgia and Kosovo have no figures for 2019
live = "--offline" not in sys.argv; V = {}
for t, (path, raw, head, fixed) in TABLES.items():
    f = ROOT / "archive" / raw
    if live:
        for i in range(5):
            try: b = urllib.request.urlopen(urllib.request.Request(API + path, headers={"User-Agent": "DataHub (+https://datahub.io)"}), timeout=180).read(); break
            except OSError:
                if i == 4: raise
                time.sleep(15 * (i + 1))
        b = gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b; assert b.startswith(head.encode()) and b.count(b"\n") > 500, ("not the table", t, b[:200]); f.write_bytes(gzip.compress(b, 9, mtime=0)); time.sleep(2)
    r = csv.reader(io.TextIOWrapper(gzip.open(f), "utf-8"), delimiter="\t"); h = next(r); assert h[0] == head + "\\TIME_PERIOD", h[0]
    for line in r:
        key, code, geo = line[0].rsplit(",", 2); t = PRODUCTS[code]; assert key == fixed and (t, geo) not in V, line[0]; V[t, geo] = {}
        for p, v in zip(h[1:], line[1:]):
            v = v.split()
            if v and v[0] != ":":
                V[t, geo][p.strip()] = float(v[0])
got = {g for t, g in V if t == "all_food" and V[t, g]}; assert got == set(GEO) | LEFT_OUT, ("countries changed", got ^ (set(GEO) | LEFT_OUT))
# an early estimate may cover some products only: stop at the last month for which the EU has them all
end = min(max(V[t, "EU27_2020"]) for t in PRODUCTS.values()); num = lambda m: int(m[:4]) * 12 + int(m[5:]); rows = []
for g, (code, name) in sorted(GEO.items(), key=lambda t: (t[1][0] not in ("EU27", "EA21"), t[1][1])):
    k = sorted(m for m in V["all_food", g] if "2017-01" <= m <= end); X = {}
    assert k[0] == "2017-01" and num(k[-1]) - num(k[0]) == len(k) - 1, ("month missing", g)
    if live: assert (datetime.date.today() - datetime.date.fromisoformat(k[-1] + "-01")).days <= (100 if code in ("EU27", "EA21", "DE", "FR", "IT", "ES", "PL") else 200), ("source has stopped", g, k[-1])
    for t in PRODUCTS.values():   # set the average of 2019 to 100
        s = V.get((t, g), {}); y = [s.get(f"2019-{i:02d}") for i in range(1, 13)]; assert all(5 < v < 6000 for v in s.values()), ("not plausible", t, g)
        X[t] = {m: 100 * s[m] / (sum(y) / 12) for m in s} if None not in y else {}
    assert X["all_food"], ("no figures for 2019", g)
    for m in k: rows.append({"month": m + "-01", "country_code": code, "country": name, **{t: f"{X[t][m]:.1f}" if m in X[t] else "" for t in PRODUCTS.values()}})
with open(ROOT / "data" / "monthly.csv", "w", newline="") as h: w = csv.DictWriter(h, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
print(len(rows), "rows,", len(GEO), "areas, to", max(x["month"] for x in rows))
