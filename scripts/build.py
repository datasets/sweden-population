"""Build Sweden's population, births, deaths, migration, marriages and divorces every year since 1749 from
Statistics Sweden (SCB) table BE0101G/BefUtvKon1749 through its PxWeb API, with rates per 1,000 people.

Writes data/population.csv (both sexes, with rates) and data/population-by-sex.csv (men, women, total).
Standard library only. Run: python3 scripts/build.py
"""
import csv
import itertools
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.scb.se/OV0104/v1/doris/en/ssd/BE/BE0101/BE0101G/BefUtvKon1749"
QUERY = {"query": [{"code": "Kon", "selection": {"filter": "item", "values": ["1", "2", "1+2"]}}],
         "response": {"format": "json-stat2"}}
COLS = {"Population": "population", "Births": "births", "Deaths": "deaths", "Immigrations": "immigrations",
        "Emigrations": "emigrations", "Citizenship Changes": "citizenship_changes", "Marriages": "marriages",
        "Divorces": "divorces"}
SEXES = {"1": "Men", "2": "Women", "1+2": "Total"}
RATES = ["births", "deaths", "immigrations", "emigrations", "marriages", "divorces"]


def main():
    req = urllib.request.Request(API, data=json.dumps(QUERY).encode(), headers={
        "Content-Type": "application/json", "User-Agent": "datahub-commons-refresh/1.0 (+https://github.com/datasets)"})
    d = json.load(urllib.request.urlopen(req, timeout=120))
    dims = d["dimension"]
    keys = [sorted(dims[i]["category"]["index"], key=dims[i]["category"]["index"].get) for i in d["id"]]
    assert d["id"] == ["Kon", "ContentsCode", "Tid"], d["id"]
    rec = dict(zip(itertools.product(*keys), d["value"]))
    label = dims["ContentsCode"]["category"]["label"]
    codes = {COLS[label[c]]: c for c in keys[1]}
    years = keys[2]
    assert years[0] == "1749" and len(years) > 270, years[:3]
    get = lambda sex, col, y: rec[(sex, codes[col], y)]
    total, by_sex = [], []
    for i, y in enumerate(years):
        row = {"year": y, **{c: get("1+2", c, y) for c in COLS.values()}}
        # Rates per 1,000 people use the mean of the start- and end-of-year population (end of year for 1749)
        prev = get("1+2", "population", years[i - 1]) if i else row["population"]
        mean_pop = (prev + row["population"]) / 2
        for c in RATES:
            v = row[c]
            row[RATE_NAMES[c]] = "" if v is None else round(v / mean_pop * 1000, 2)
        row["natural_increase"] = row["births"] - row["deaths"]
        total.append(row)
        for sex in ("1", "2", "1+2"):
            by_sex.append({"year": y, "sex": SEXES[sex],
                           **{c: get(sex, c, y) for c in ["population", "births", "deaths", "immigrations", "emigrations"]}})
    head = ["year", *COLS.values(), "natural_increase", *RATE_NAMES.values()]
    for name, header, rows in [("population", head, total),
                               ("population-by-sex", ["year", "sex", "population", "births", "deaths", "immigrations", "emigrations"], by_sex)]:
        with open(ROOT / "data" / f"{name}.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=header, lineterminator="\n")
            w.writeheader()
            w.writerows({k: ("" if v is None else v) for k, v in r.items()} for r in rows)
    print(f"{len(total)} years, {len(by_sex)} year-sex rows, {years[0]}-{years[-1]}")


RATE_NAMES = {"births": "birth_rate", "deaths": "death_rate", "immigrations": "immigration_rate",
              "emigrations": "emigration_rate", "marriages": "marriage_rate", "divorces": "divorce_rate"}

if __name__ == "__main__":
    main()
