"""Compare the frozen provider extract with an independently acquired V-Dem country-year ZIP/CSV.
No network, no inferred rows, no fitted tolerances. Python 3 standard library.
"""
import argparse, csv, hashlib, io, json, sys, zipfile
from decimal import Decimal, ROUND_HALF_EVEN
from pathlib import Path

root = Path(__file__).resolve().parent
KEYS = {"estimate":"v2x_execorr", "codelow":"v2x_execorr_codelow", "codehigh":"v2x_execorr_codehigh"}
YEARS = set(range(1969, 2026))
SD = "v2x_execorr_sd"
REQUIRED = {"country_text_id","year",*KEYS.values()}

def sha256(path):
    with path.open("rb") as f:
        h = hashlib.sha256()
        for block in iter(lambda:f.read(1024*1024),b""):
            h.update(block)
        return h.hexdigest()

def read_official(stream):
    reader = csv.DictReader(stream)
    if not REQUIRED.issubset(reader.fieldnames or []):
        raise ValueError("Missing required official fields: " + str(REQUIRED - set(reader.fieldnames or [])))
    found = {}
    for row in reader:
        if row["country_text_id"] != "USA":
            continue
        year = int(row["year"])
        if year not in YEARS:
            continue
        if year in found:
            raise ValueError(f"Duplicate USA year {year}")
        found[year] = row
    if set(found) != YEARS:
        raise ValueError(f"Missing USA years: {sorted(YEARS - set(found))}")
    return found

def main():
    p = argparse.ArgumentParser()
    p.add_argument("official", type=Path, help="Independent V-Dem country-year v16 CSV or ZIP")
    p.add_argument("--baseline",type=Path,default=root/"G05_VDem_v16_USA_Executive_Corruption_1969-2025.csv")
    p.add_argument("--output",type=Path,default=Path("comparison.json"))
    args = p.parse_args()
    try:
        with args.baseline.open(newline="",encoding="utf-8-sig") as f:
            baseline_rows = list(csv.DictReader(f))
        if len(baseline_rows) != 57 or {int(r["year"]) for r in baseline_rows} != YEARS:
            raise ValueError("Invalid frozen baseline years")
        if any(r["iso3"] != "USA" or r["variable"] != "v2x_execorr" or r["source_version"] != "v16" for r in baseline_rows):
            raise ValueError("Unexpected frozen baseline country, variable or reported version")
        if zipfile.is_zipfile(args.official):
            with zipfile.ZipFile(args.official) as z:
                candidates = []
                for name in z.namelist():
                    if not name.lower().endswith(".csv"):
                        continue
                    with z.open(name) as b:
                        line = b.readline().decode("utf-8-sig")
                        header = next(csv.reader([line]))
                    if REQUIRED.issubset(header):
                        candidates.append(name)
                if len(candidates) != 1:
                    raise ValueError(f"Expected exactly one matching country-year CSV; found {candidates}")
                member = candidates[0]
                with z.open(member) as b, io.TextIOWrapper(b,encoding="utf-8-sig",newline="") as f:
                    official = read_official(f)
        else:
            member = args.official.name
            with args.official.open(newline="",encoding="utf-8-sig") as f:
                official = read_official(f)
        diffs, rounded_diffs, sds = [], [], []
        for row in baseline_rows:
            year = int(row["year"])
            raw = official[year]
            triple = [Decimal(raw[k]) for k in KEYS.values()]
            if not all(x.is_finite() for x in triple) or not Decimal(0)<=triple[1]<=triple[0]<=triple[2]<=Decimal(1):
                raise ValueError(f"Invalid official estimate/bounds for {year}")
            for k, field in KEYS.items():
                observed, actual = Decimal(row[k]), Decimal(raw[field])
                if observed != actual:
                    diffs.append({"year":year,"field":field,"provider":str(observed),"official":str(actual)})
                if observed != actual.quantize(Decimal("0.001"),rounding=ROUND_HALF_EVEN):
                    rounded_diffs.append({"year":year,"field":field})
            sds.append({"year":year,"official_sd":raw.get(SD) or None})
        status = "EXACT_NUMERIC_MATCH" if not diffs else ("MATCH_AT_3DP_ONLY" if not rounded_diffs else "DISCREPANCY")
        report = {"status":status,"official_sha256":sha256(args.official),"baseline_sha256":sha256(args.baseline),
                  "official_member":member,"n_years":57,"n_fields_compared":171,
                  "exact_differences":diffs,"three_decimal_differences":rounded_diffs,
                  "rounding_rule":"Decimal half-even to 0.001; separate from exact verdict",
                  "official_sd":sds,"version_scope":"Source/version authentication requires independent acquisition receipt; filename/content comparison alone does not prove release provenance.",
                  "G05":"OPEN","claim_promotion":0}
        args.output.write_text(json.dumps(report,indent=2)+"\n")
        print(status)
        return 0 if not diffs else 1
    except Exception as e:
        print(f"BLOCKED: {e}",file=sys.stderr)
        return 2

if __name__=="__main__":
    sys.exit(main())
