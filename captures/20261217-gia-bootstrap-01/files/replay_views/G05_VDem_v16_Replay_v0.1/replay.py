"""Reproduce G05 M07 extraction from archived provider response, no network."""
import csv
import json
from decimal import Decimal
from pathlib import Path

root=Path(__file__).resolve().parent
raw=json.loads((root/"source_response.json").read_text())
result=raw["provider_response"]["data_result"]["data"]
meta=raw["provider_response"]["metadata_result"]["data"]
rows=sorted(result["records"],key=lambda r:r["year"])
assert result["complete"] is True
assert len(rows)==57
assert [r["year"] for r in rows]==list(range(1969,2026))
assert all(r["iso3"]=="USA" and r["variable"]=="v2x_execorr" and r["version"]=="v16" for r in rows)
for r in rows:
    assert Decimal(0)<=Decimal(r["codelow"])<=Decimal(r["value"])<=Decimal(r["codehigh"])<=Decimal(1)
csvfile=root/"G05_VDem_v16_USA_Executive_Corruption_1969-2025.csv"
with csvfile.open("w", newline="") as f:
    w=csv.writer(f,lineterminator="\n")
    w.writerow(["year","iso3","variable","source_version","estimate","codelow","codehigh"])
    for r in rows:
        w.writerow([r["year"],r["iso3"],r["variable"],r["version"],r["value"],r["codelow"],r["codehigh"]])
last=Decimal(rows[-1]["value"])
prior=rows[:-1]
summary={
    "scope":"annual USA estimates; not matched 697-day windows",
    "rows":len(rows),
    "source_version_as_reported":result["source_version"],
    "source_release_date":result["source_release_date"],
    "retrieved_at":result["retrieved_at"],
    "change_2024_to_2025":str(last-Decimal(rows[-2]["value"])),
    "prior_years_above_2025":[r["year"] for r in prior if Decimal(r["value"])>last],
    "prior_years_equal_2025":[r["year"] for r in prior if Decimal(r["value"])==last],
    "peak_year":max(rows,key=lambda r:Decimal(r["value"]))["year"],
    "peak_estimate":max(rows,key=lambda r:Decimal(r["value"]))["value"],
    "year_2026":"MISSING_NOT_ZERO",
    "metadata_warnings":meta["warnings"],
    "crosscheck":raw["crosscheck"]["status"],
    "G05":"OPEN"
}
(root/"result.json").write_text(json.dumps(summary,indent=2)+"\n")
print(json.dumps(summary,indent=2))
