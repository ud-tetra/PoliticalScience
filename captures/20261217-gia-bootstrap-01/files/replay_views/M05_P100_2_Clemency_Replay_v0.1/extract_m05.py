"""M05-A extraction from saved DOJ normalized Markdown.
Returns date-only entries / published group counts. No inference of favoritism.
"""
import csv, re, json, hashlib, collections, datetime as dt
from pathlib import Path
ROOT=Path(__file__).resolve().parent
SRC=ROOT/"sources"
DATE_RX=re.compile(r"^\|\s*(\d{1,2}/\d{1,2}/\d{4})\s*\|")
HDR_RX=re.compile(r"^(?:\|\s*)?#{2,6}\s+\**([A-Za-z]+\s+\d{1,2},\s*\d{4})\**(.*)$")
SLUGS={
"richard-nixon-1969-1974":"Nixon",
"gerald-ford-1974-1977":"Ford",
"jimmy-carter-1977-1981":"Carter",
"ronald-reagan-1981-1989":"Reagan",
"george-h-w-bush-1989-1993":"GHW Bush",
"william-j-clinton-1993-2001":"Clinton",
"george-w-bush-2001-2009":"GW Bush",
"barack-h-obama-2009-2017":"Obama",
"donald-j-trump-2017-2021":"Trump I",
"joseph-biden-2021-2025":"Biden",
"donald-j-trump-2025-present":"Trump II",
}
ROWS=[]; WARN=[]; META=[]
def cells(line):
    return [c.strip() for c in re.split(r"(?<!\\)\|",line)[1:-1]]
def clean(s):
    return re.sub(r"[*_#]","",s).strip()
def add(pres,kind,date,count,mode,src,lineno,amended=False):
    ROWS.append(dict(president=pres,date=date.isoformat(),kind=kind,count=count,mode=mode,source=src.name,line=lineno,amended=int(amended)))
def by_page(src):
    file=src.name.removesuffix(".md")
    slug=next((s for s in SLUGS if file.endswith(s)),None)
    if slug is None: return
    pres=SLUGS[slug]
    kind="P" if file.startswith("pardons") else "C" if file.startswith("commutations") else None
    content=src.read_text()
    META.append({"source":src.name,"sha256_normalized_markdown":hashlib.sha256(src.read_bytes()).hexdigest()})
    date=None; mode=None; header_counts=None; header_line=0; actual_rows=0; amended=False
    def flush():
        nonlocal actual_rows
        if pres=="Trump II" and date and header_counts is not None:
            if sum(header_counts.values()) != actual_rows:
                WARN.append(f"{src.name}:{header_line}: heading/row discrepancy expected={header_counts} actual={actual_rows}")
            for k,v in header_counts.items():
                if v: add(pres,k,date,v,"heading_verified_rows",src,header_line,amended)
        actual_rows=0
    seen_direct=set()
    lines=content.splitlines()
    for i,original in enumerate(lines,1):
        line=original.replace("\xa0"," ").strip()
        date_direct=DATE_RX.match(line)
        if date_direct:
            d=dt.datetime.strptime(date_direct[1],"%m/%d/%Y").date()
            fields=cells(line)
            if len(fields)<2 or not fields[1]: WARN.append(f"{src.name}:{i}: missing name field")
            else:
                duplicate=line in seen_direct
                add(pres,kind,d,1,"exact_duplicate_row" if duplicate else "named_row",src,i)
                seen_direct.add(line)
            continue
        h=HDR_RX.match(line)
        if h:
            flush()
            date=dt.datetime.strptime(h[1],"%B %d, %Y" if len(h[1].split()[0])>3 or h[1].split()[0].lower()=="may" else "%b %d, %Y").date()
            mode=None;header_line=i;amended="amended" in h[2].lower()
            if pres=="Trump II":
                header_counts={k:sum(int(n) for n in re.findall(r"(\d+)\s+(?:Posthumous\s+)?"+term+r"s?\b",h[2],re.I)) for k,term in [("P","Pardon"),("C","Commutation")]}
                if sum(header_counts.values())==0:
                    header_counts=None
                    add(pres,"MIXED" if date==dt.date(2025,1,20) else "P",date,None,"categorical_instrument_unknown_beneficiaries",src,i)
            continue
        if not date or not line.startswith("|"): continue
        c=cells(line)
        if not c: continue
        a=clean(c[0])
        if a.upper().startswith("NAME") and a.upper() in ("NAME","NAME AND WARRANT"):
            mode="horizontal";continue
        if a.upper()=="DESCRIPTION":
            mode="description"; continue
        if not a and len(c)==2 and c[1] and i<len(lines) and re.match(r"^\|\s*[*_]*Offenses?[*_]*\s*:[*_]*\s*\|",lines[i],re.I):
            # In the DOJ vertical layout, a nonempty second cell of an otherwise
            # empty first cell names one recipient, including aliases.
            if pres!="Trump II":
                flag="conditional_not_effectuated" if "not effectuated" in c[1].lower() else "named_vertical"
                add(pres,kind,date,1,flag,src,i)
            continue
        if pres=="Obama" and kind=="P" and len(c)==1 and re.fullmatch(r"\*\*.+\*\*",c[0]):
            # The 2016-01-16 pardon table uses one-cell bold names.
            add(pres,kind,date,1,"named_single_cell",src,i)
            continue
        if not a or re.fullmatch(r"[-: ]+",a): continue
        if mode=="description":
            # explicit published aggregate beneficiaries, separate from named rows
            group=re.fullmatch(r"Commutation granted to ([\d,]+) individuals",a,re.I)
            if group:
                add(pres,kind,date,int(group[1].replace(",","")),"published_group_count",src,i)
            else:
                WARN.append(f"{src.name}:{i}: unclassified DESCRIPTION row")
            continue
        if mode!="horizontal":continue
        if len(c)<4 or "This clemency grant supersedes" in a:continue
        if pres=="Trump II":
            actual_rows+=1; continue
        # explicit multi-person row on Biden page; class row is not a numeric person count.
        if pres=="Biden" and kind=="P" and date==dt.date(2025,1,19):
            if a.startswith("The Members of Congress"):
                add(pres,kind,date,None,"categorical_instrument_unknown_beneficiaries",src,i)
                continue
            if a.startswith("Francis W. Biden") and len(a.split("<br>"))==5:
                add(pres,kind,date,5,"explicit_named_group",src,i)
                continue
        # DOJ explicitly notes the June 13 2022 listing supersedes an April grant.
        superseding=(pres=="Biden" and kind=="C" and date==dt.date(2022,6,13)
                     and "This clemency grant supersedes" in content)
        add(pres,kind,date,1,"superseding_named_row" if superseding else "named_row",src,i)
    flush()
listing_sources=[src for src in sorted(SRC.glob("*.md"))
                 if any(src.stem.endswith(slug) for slug in SLUGS)]
if len(listing_sources)!=21:
    raise SystemExit("BLOCKED: all 21 original listing Markdown sources are required; date-only archive left intact")
for src in listing_sources: by_page(src)
if len(META)!=21 or WARN:
    raise SystemExit(f"BLOCKED: source/format discrepancies; inspect before overwriting date observations: {WARN}")
fields=["president","date","kind","count","mode","source","line","amended"]
with (ROOT/"M05_Dated_Grant_Observations.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(ROWS)
(ROOT/"extraction_receipt.json").write_text(json.dumps({"sources":META,"warnings":WARN,"observations":len(ROWS)},indent=2)+"\n")
for p in SLUGS.values():
    print(p, {k:sum(r["count"] or 0 for r in ROWS if r["president"]==p and r["kind"]==k) for k in ["P","C"]}, "categorical",sum(r["count"] is None and r["president"]==p for r in ROWS))
print("Warnings", WARN)
