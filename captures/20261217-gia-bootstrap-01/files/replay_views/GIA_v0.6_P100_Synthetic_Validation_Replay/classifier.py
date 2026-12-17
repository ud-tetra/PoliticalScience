"""Strict audit gate for PRECODED synthetic facts; not a real-world evidence classifier."""
from collections import defaultdict
from itertools import combinations
import json,sys
from pathlib import Path

def baseline_status(x):
    if x['applicability']=='no': return 'NA'
    if x['applicability']!='yes' or x['grade']<2: return 'UNKNOWN'
    if x['measurement']=='inside': return 'CONFORMING'
    if x['measurement']!='outside': return 'UNKNOWN'
    if x['exception']=='authorized': return 'AUTHORIZED_EXCEPTION'
    if x['exception']=='none': return 'DEPARTURE'  # affirmative none, not missing file
    return 'UNKNOWN'

def element_gate(tokens, alternatives_resolved):
    return alternatives_resolved is True and len(tokens)==5 and all(t in ('Y3','Y4') for t in tokens)

def event_gate(row): return element_gate(row['element'],row['alternatives_resolved'])

def pair(a,b): return tuple(sorted((a,b)))

def classify(row):
    # No labels, historical frequency, party, political target, or expected outcome used.
    groups=defaultdict(list)
    for event in row['events']: groups[event['id']].append(event)
    # Duplicates of coded decision facts collapse. Unresolved conflicting codings fail closed.
    eligible={}; conflicts=[]; unresolved=[]
    for i, observations in groups.items():
        facts={json.dumps(x,sort_keys=True) for x in observations}
        if len(facts)>1:
            conflicts.append(i);unresolved.append(i);continue
        x=observations[0]
        if event_gate(x): eligible[i]=x
        elif not any(t in ('N3','N4') for t in x['element']): unresolved.append(i)
    signature_ok=lambda e: e['signature'] in row['predeclared_signatures'] and e['signature_grade']>=3
    recurrence=set()
    for a,b in combinations(sorted(eligible),2):
        x,y=eligible[a],eligible[b]
        if signature_ok(x) and signature_ok(y) and x['signature']==y['signature']: recurrence.add(pair(a,b))
    linked=set()
    specific_kinds={'documented_direction','shared_transaction','common_improper_beneficiary','verified_operational_link'}
    for link in row['links']:
        a,b=link['a'],link['b']
        if a==b or a not in eligible or b not in eligible: continue
        if link['grade']<3 or not link['alternatives_resolved'] or link['kind'] not in specific_kinds or link['construct']!='specific_link': continue
        p=pair(a,b)
        verified_scheme=link['continuing_scheme_verified'] and eligible[a]['scheme'] not in (None,'UNKNOWN') and eligible[a]['scheme']==eligible[b]['scheme']
        if p in recurrence or verified_scheme: linked.add(p)
    embedded=set()
    for link in row['institutions']:
        p=pair(link['a'],link['b'])
        if p in linked and link['grade']>=3 and all(link[k] is True for k in ('process_verified','benefit_nexus','persistent','alternatives_resolved')):
            embedded.add(p)
    if not eligible: p01='NO_QUALIFIED_EPISODE' # not an absence-of-corruption claim
    elif recurrence or linked: p01='NOT_ISOLATED'
    elif not row['frame_complete'] or unresolved or (len(eligible)>1 and any(not signature_ok(e) for e in eligible.values())): p01='OPEN_RECURRENCE'
    else: p01='ISOLATED_SCOPED'
    schemes={v['scheme'] for v in eligible.values() if v['scheme'] not in (None,'UNKNOWN')}
    return dict(qualified=len(eligible),schemes=len(schemes),p01=p01,p02=bool(recurrence),p03=bool(linked),p04=bool(embedded),
        baseline={x['id']:baseline_status(x) for x in row['baselines']},eligible_event_ids=sorted(eligible),
        unresolved_event_ids=sorted(unresolved),duplicate_conflict_ids=sorted(conflicts),
        recurrence_pairs=sorted(recurrence),linked_pairs=sorted(linked),embedded_pairs=sorted(embedded),
        s01='OPEN_NOT_TESTED',presidential_attribution='OPEN_NOT_TESTED',frame_complete=row['frame_complete'])

if __name__=='__main__':
    inputs=json.loads(Path(sys.argv[1]).read_text())
    masked=[{k:v for k,v in x.items() if k!='meta'} for x in inputs]
    out={x['id']:classify(x) for x in masked}
    Path(sys.argv[2]).write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
