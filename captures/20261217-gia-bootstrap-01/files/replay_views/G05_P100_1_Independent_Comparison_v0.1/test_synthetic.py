"""Synthetic constructor test only, NOT independent verification."""
import csv, json, subprocess, tempfile, zipfile
from pathlib import Path
root=Path(__file__).resolve().parent
with (root/"G05_VDem_v16_USA_Executive_Corruption_1969-2025.csv").open() as f:
    baseline=list(csv.DictReader(f))
keys=["country_text_id","year","v2x_execorr","v2x_execorr_codelow","v2x_execorr_codehigh","v2x_execorr_sd"]
with tempfile.TemporaryDirectory() as td:
    td=Path(td); path=td/"synthetic_test_only.csv"; archive=td/"synthetic_test_only.zip"; out=td/"result.json"
    def run(rows, expected):
        with path.open("w",newline="") as f:
            w=csv.writer(f); w.writerow(keys); w.writerows(rows)
        with zipfile.ZipFile(archive,"w") as z: z.write(path,path.name)
        proc=subprocess.run(["python",str(root/"compare_v16.py"),str(archive),"--output",str(out)],capture_output=True,text=True)
        assert proc.returncode==expected,(proc.stdout,proc.stderr,expected)
        return json.loads(out.read_text()) if expected!=2 else None
    rows=[["USA",r["year"],r["estimate"],r["codelow"],r["codehigh"],""] for r in baseline]
    assert run(rows,0)["status"]=="EXACT_NUMERIC_MATCH"
    rows[-1][2]="0.045"
    assert run(rows,1)["status"]=="DISCREPANCY"
    rows[-1][2]="0.0444"
    assert run(rows,1)["status"]=="MATCH_AT_3DP_ONLY"
    assert run(rows[:-1],2) is None
    assert run(rows+[rows[0]],2) is None
print("5/5 synthetic tests passed. No independent data verified.")
