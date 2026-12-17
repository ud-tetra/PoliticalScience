"""Construct matched 697-day / full term and administration tables from minimal dated observations.
Count listed observations, not unique beneficiaries or corrupt acts.
"""
import csv,datetime as dt,re,json
from pathlib import Path
R=Path(__file__).resolve().parent
D=dt.date.fromisoformat
ROWS=list(csv.DictReader((R/"M05_Dated_Grant_Observations.csv").open()))
TERMS=[
("Nixon I","Nixon","1969-01-20","1973-01-19"),
("Nixon II","Nixon","1973-01-20","1974-08-09"),
("Ford","Ford","1974-08-09","1977-01-20"),
("Carter","Carter","1977-01-20","1981-01-20"),
("Reagan I","Reagan","1981-01-20","1985-01-19"),
("Reagan II","Reagan","1985-01-20","1989-01-20"),
("GHW Bush","GHW Bush","1989-01-20","1993-01-20"),
("Clinton I","Clinton","1993-01-20","1997-01-19"),
("Clinton II","Clinton","1997-01-20","2001-01-20"),
("GW Bush I","GW Bush","2001-01-20","2005-01-19"),
("GW Bush II","GW Bush","2005-01-20","2009-01-20"),
("Obama I","Obama","2009-01-20","2013-01-19"),
("Obama II","Obama","2013-01-20","2017-01-20"),
("Trump I","Trump I","2017-01-20","2021-01-20"),
("Biden","Biden","2021-01-20","2025-01-20"),
("Trump II","Trump II","2025-01-20","2026-12-17")]
assert len({(x["source"],x["line"],x["kind"],x["mode"]) for x in ROWS})==len(ROWS)
assert all((x["count"] and int(x["count"])>0) or (not x["count"] and x["mode"]=="categorical_instrument_unknown_beneficiaries") for x in ROWS)
assert len({x["source"] for x in ROWS})==21
SEP={"exact_duplicate_row","superseding_named_row","conditional_not_effectuated"}
def counts(r):
    def total(k,exclude=False):
        return sum(int(x["count"]) for x in r if x["kind"]==k and x["count"] and not(exclude and(x["mode"] in SEP or x["amended"]=="1")))
    return {"listed_p":total("P"),"listed_c":total("C"),
            "sensitivity_p":total("P",True),"sensitivity_c":total("C",True),
            "linked_categorical_entries":sum(not x["count"] for x in r)}
def output(filename,rows):
    with (R/filename).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
matched=[]
for term,pres,start,end in TERMS:
    s,e=D(start),D(end);stop=min(e,s+dt.timedelta(days=696))
    assigned=[x for x in ROWS if x["president"]==pres and s<=D(x["date"])<=e]
    m=counts([x for x in assigned if D(x["date"])<=stop]);full=counts(assigned)
    matched.append({"term":term,"start":start,"matched_end":str(stop),"matched_calendar_dates":(stop-s).days+1,
        **{f"matched_{k}":v for k,v in m.items()},"full_term_end_or_cutoff":end,
        **{f"full_{k}":v for k,v in full.items()},
        "status":"ONGOING_LIST_SNAPSHOT_UPDATED_2026-12-14" if term=="Trump II" else "TRUNCATED" if term=="Nixon II" else "LIST_SCOPE_ONLY"})
output("M05_Matched_697_Window_and_Term_Counts.csv",matched)
stats=(R/"sources"/"clemency-statistics.md").read_text()
mapping={"Joseph R. Biden":"Biden","Donald J. Trump":"Trump I","Barack H. Obama":"Obama",
         "George W. Bush":"GW Bush","William J. Clinton":"Clinton","George H.W. Bush":"GHW Bush",
         "Ronald Reagan":"Reagan","Jimmy Carter":"Carter","Gerald R. Ford":"Ford","Richard M. Nixon":"Nixon"}
official={}
for b in stats.split("\n## ")[1:]:
    title=b.splitlines()[0]
    if title not in mapping: continue
    lines=[x for x in b.splitlines() if re.match(r"^\|\s*\*\*Total\b",x)]
    assert len(lines)==1,(title,lines)
    cells=[x.strip() for x in lines[0].split("|")[1:-1]]
    off=7 if title in ("Joseph R. Biden","Donald J. Trump") else 5
    official[mapping[title]]=tuple(int(re.sub(r"[*,]","",cells[i])) for i in range(off,off+3))
assert len(official)==10
full=[]
for pres in dict.fromkeys(x[1] for x in TERMS):
    c=counts([x for x in ROWS if x["president"]==pres]);o=official.get(pres,(None,None,None))
    full.append({"administration":pres,**c,"doj_warrant_p":o[0],"doj_warrant_c":o[1],"doj_warrant_other":o[2],
                 "listed_minus_warrant_p":None if o[0] is None else c["listed_p"]-o[0],
                 "listed_minus_warrant_c":None if o[1] is None else c["listed_c"]-o[1],
                 "status":"ONGOING_NO_DOJ_FULL_TOTAL" if o[0] is None else "MATCH_LIST_SCOPE" if o[:2]==(c['listed_p'],c['listed_c']) else "SOURCE_UNIT_OR_COVERAGE_DISCREPANCY_OPEN"})
output("M05_Full_Administration_Reconciliation.csv",full)
assert len(matched)==16 and len(full)==11
assert sum(x["matched_calendar_dates"]==697 for x in matched)==15
assert next(x for x in matched if x["term"]=="Trump II")["matched_end"]=="2026-12-17"
assert sum(x["full_listed_p"] for x in matched)==sum(x["listed_p"] for x in full)
assert sum(x["full_listed_c"] for x in matched)==sum(x["listed_c"] for x in full)
print("16 terms, 11 administrations, matched calendar-date and full-list sum checks PASS")
for x in matched: print(x["term"],x["matched_calendar_dates"],x["matched_listed_p"],x["matched_listed_c"],x["matched_sensitivity_p"],x["matched_sensitivity_c"],x["full_listed_p"],x["full_listed_c"])
for x in full: print(x["administration"], x["listed_p"],x["listed_c"],x["doj_warrant_p"],x["doj_warrant_c"],x["status"])
