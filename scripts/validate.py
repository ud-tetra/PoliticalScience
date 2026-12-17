"""Repository byte/provenance consistency checks. No empirical claim validation."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]

def require(condition, msg):
    if not condition:
        raise ValueError(msg)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def safe(name):
    p = PurePosixPath(name)
    return bool(name and not p.is_absolute() and str(p) == name and
                ".." not in p.parts and "\\" not in name and "." not in p.parts)

def check_zip(path):
    with zipfile.ZipFile(path) as z:
        entries = z.namelist()
        require(len(entries) == len(set(entries)), f"duplicate ZIP member: {path}")
        require(all(safe(n) and not n.endswith("/") for n in entries), f"unsafe ZIP member: {path}")
        require("SHA256SUMS" in entries, f"missing ZIP manifest: {path}")
        want = {}
        for line in z.read("SHA256SUMS").decode().splitlines():
            digest, name = line.split(maxsplit=1)
            require(safe(name) and name not in want and re.fullmatch(r"[0-9a-f]{64}", digest), f"bad ZIP manifest line {line}")
            want[name] = digest
        require(set(entries) == set(want) | {"SHA256SUMS"}, f"ZIP coverage mismatch: {path}")
        for n,h in want.items():
            require(sha(z.read(n)) == h, f"ZIP member mismatch: {path}:{n}")
    return len(want)

def check_capture(directory):
    manifest = json.loads((directory/"MANIFEST.json").read_text())
    require(manifest["capture_id"] == directory.name, "capture identity mismatch")
    seen=set()
    files = directory/"files"
    for e in manifest["files"]:
        n=e["path"]
        require(safe(n) and n.startswith("files/") and n not in seen, f"invalid manifest path {n}")
        seen.add(n)
        p=directory/n
        require(p.is_file() and not p.is_symlink() and directory.resolve() in p.resolve().parents, f"missing/unsafe file {p}")
        data=p.read_bytes()
        require(len(data)==e["bytes"] and sha(data)==e["sha256"],f"byte mismatch: {p}")
        require(bool(e["provenance"]) and bool(e["status"]),f"missing provenance/status: {p}")
        if "archive_path" in e:
            ap=e["archive_path"]
            require(safe(ap) and ap.startswith("files/"),f"invalid view origin: {ap}")
            a=directory/ap
            require(a.is_file() and not a.is_symlink(), f"missing view origin {a}")
            with zipfile.ZipFile(a) as z:
                require(z.read(e["archive_member"])==data,f"view differs: {p}")
    actual={str(p.relative_to(directory)) for p in files.rglob("*") if p.is_file()}
    require(seen==actual,f"manifest coverage mismatch in {directory}")
    packages=list(files.rglob("*.zip"))
    members=sum(check_zip(p) for p in packages)
    return len(seen),len(packages),members

def validate(root=ROOT, base=None):
    captures=list((root/"captures").glob("*/MANIFEST.json"))
    require(captures,"no capture manifests")
    count=packages=members=0
    for m in captures:
        a,b,c=check_capture(m.parent);count+=a;packages+=b;members+=c
    events=list((root/"events").glob("*.json"))
    require(events,"no events")
    referenced=set()
    for path in events:
        e=json.loads(path.read_text())
        require(e["event_id"]==path.stem,"event identity mismatch")
        for n in (e["manifest"], e["session_record"]):
            require(safe(n) and (root/n).is_file(),f"bad event reference {n}")
        referenced.add(e["manifest"])
    require({str(p.relative_to(root)) for p in captures} <= referenced,"manifest not referenced by event")
    state=json.loads((root/"state/status.json").read_text())
    require(state["CLAIM_PROMOTION"]==0 and all(state[k]=="OPEN" for k in ("G05","PATTERN","S01")), "bootstrap claim firewall changed: explicit reviewed protocol amendment required")
    require(state["integrity_baseline"]=="PRIMARY_ABSOLUTE" and state["historical_context"]=="SECONDARY_NON_NORMATIVE" and state["aggregate_ranking"]=="PROHIBITED","baseline firewall changed")
    if base:
        # Review exact base to current HEAD; immutable paths may only be added.
        rows=subprocess.check_output(["git","diff","--name-status","--no-renames",base,"HEAD","--","captures/","events/"],cwd=root,text=True).splitlines()
        require(all(r.split("\t",1)[0]=="A" for r in rows),"prior evidence or event altered")
    return {"verdict":"PASS_SCOPED","captures":len(captures),"files":count,"zip_packages":packages,"zip_manifest_members":members,"events":len(events),"append_only_base_check":"PASS" if base else "NOT_RUN_NO_BASE","scope":"byte integrity and structural consistency, not empirical claims or independent validation"}

if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--base",help="verified base commit for append-only check")
    a=parser.parse_args()
    print(json.dumps(validate(base=a.base),indent=2))
