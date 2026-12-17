"""Compare masked classifier outputs to constructor-frozen oracle and run independent-form invariants."""
import itertools,json,hashlib,copy,csv
from pathlib import Path
from classifier import classify,element_gate,baseline_status
def get(p):return json.loads(Path(p).read_text())
def canon(x):return json.loads(json.dumps(x,sort_keys=True))
data=get('fixture_inputs.json'); results=get('masked_results.json'); oracle=get('frozen_oracle.json')
assert len({x['id'] for x in data})==len(data) and set(results)==set(oracle)=={x['id'] for x in data}
checks=[]; fixture_results=[]
def check(group,name,ok,detail=''):
    checks.append({'group':group,'name':name,'pass':bool(ok),'detail':detail})
def assert_freeze():
    for line in Path('PRE_REPLAY_SHA256SUMS').read_text().splitlines():
        h,p=line.split(maxsplit=1);assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
assert_freeze()
for row in data:
    key=row['id']; expected=oracle[key]; got=results[key]
    ok=all(got[k]==v for k,v in expected['expected'].items()) and got['baseline']==expected['base_expected'] and got['s01']=='OPEN_NOT_TESTED' and got['presidential_attribution']=='OPEN_NOT_TESTED'
    detail='' if ok else repr((expected,got))
    check('fixture',expected['label'],ok,detail)
    fixture_results.append(dict(id=key,label=expected['label'],pass_=ok,**{k:got[k] for k in expected['expected']},s01=got['s01'],baseline=json.dumps(got['baseline'],sort_keys=True)))
    # Party and historical-context metamorphic tests, with identical operative facts.
    changed=copy.deepcopy(row);changed['meta']={'party':'B','historical_frequency':999999,'capture_allegation':'TRUE'}
    check('party_and_history_swap',key,canon(classify(changed))==got)
    changed=copy.deepcopy(row);changed['meta']={'party':'A','historical_frequency':0,'claimed_rank':1}
    check('party_and_history_swap',key+':rare',canon(classify(changed))==got)
    changed=copy.deepcopy(row);changed['events'].reverse();changed['links'].reverse();changed['institutions'].reverse()
    check('order_invariance',key,canon(classify(changed))==got)
    check('nested_gate',key,(not got['p04'] or got['p03']) and (not (got['p02'] or got['p03']) or got['qualified']>=2))
# Exhaustive A–E hard-gate check. Set-complement expected rather than running a second classifier.
tokens=('Y3','Y4','Y2','N3','U0','NA')
passed=0; tested=0
for seq in itertools.product(tokens,repeat=5):
    for alt in (False,True):
        expected=bool(alt and not (set(seq)-{'Y3','Y4'}))
        actual=element_gate(seq,alt)
        tested+=1;passed+=actual
        check('exhaustive_AE',str(seq)+':'+str(alt),actual==expected)
# Exhaustive baseline states across three applicability, three measurement, four grades and three exceptions.
# No inference from history; 'none' denotes affirmative evidence, never a default from missing records.
for applicable,measurement,grade,exception in itertools.product(('yes','no','unknown'),('inside','outside','unknown'),(0,1,2,3),('authorized','none','unknown')):
    got=baseline_status(dict(applicability=applicable,measurement=measurement,grade=grade,exception=exception))
    expected='NA' if applicable=='no' else 'UNKNOWN'
    if applicable=='yes' and grade>=2:
        if measurement=='inside': expected='CONFORMING'
        elif measurement=='outside' and exception=='authorized': expected='AUTHORIZED_EXCEPTION'
        elif measurement=='outside' and exception=='none': expected='DEPARTURE'
    check('exhaustive_baseline',(applicable,measurement,grade,exception).__repr__(),got==expected)
# Frozen-source compatibility: hash normalized retrieved text, no alteration or scoring of prior receipts.
snap=get('source_snapshots.json'); by={x['name']:x for x in snap}
for x in snap: check('source_snapshot_integrity',x['name'],hashlib.sha256(x['text'].encode()).hexdigest()==x['normalized_text_sha256'])
m05=by['M05_P100_2_Clemency_Baseline_Receipt.md']['text'];m07=by['G05_P100_1_Provenance_Receipt.md']['text'];v6=by['GIA_v0.6_Baseline_and_Pattern_Freeze.md']['text']
check('legacy_context_compatibility','M05-A 204/32 listing counts', '| Trump II | 697 | 204 | 32 | 204 | 32 |' in m05)
check('legacy_context_compatibility','M05-A truncation 567 days', '| Nixon II | 567 | 196 | 7 | 196 | 7 |' in m05)
check('legacy_context_compatibility','M05-A no full-tenure total', '| Trump II | 204 | 32 | OPEN | OPEN | OPEN/OPEN |' in m05)
check('legacy_context_compatibility','M05-A partial / B-C-D OPEN', 'M05-A PASS_SCOPED; M05-B/C/D OPEN' in m05 and 'RECONCILIATION_PARTIAL' in v6)
check('legacy_context_compatibility','M07 2025 cross-distribution point', 'corr_exec_vdem__estimate_best=0.044' in m07)
check('legacy_context_compatibility','M07 official ZIP unavailable', 'Independent official release ZIP not available' in m07)
check('legacy_context_compatibility','M07 57 keys 171 fields check pending', '57 country-year keys and 171 estimate/lower/upper values' in m07 and 'PROVENANCE_OPEN' in v6)
check('legacy_context_compatibility','M07 2026 missing not zero / context only', '2026 missing, not zero' in m07 and 'secondary context, not a corruption classifier' in v6)
check('legacy_context_compatibility','no directional or composite promotion','CLAIM_PROMOTION = 0' in v6 and 'AGGREGATE_RANKING = PROHIBITED' in v6 and 'G05 OPEN' in m07)
assert_freeze()
with open('fixture_results.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(fixture_results[0]));w.writeheader();w.writerows(fixture_results)
summary={}
for x in checks:
    g=summary.setdefault(x['group'],{'tests':0,'passed':0});g['tests']+=1;g['passed']+=x['pass']
fail=[x for x in checks if not x['pass']]
report=dict(groups=summary,total=len(checks),passed=len(checks)-len(fail),failures=fail,ae_gate_accepts=passed,ae_gate_tests=tested,
    status='PASS_SCOPED' if not fail else 'FAIL',classification_scope='constructor replay of pre-coded synthetic data; no independent reviewer, no factual adjudication or real case scoring',S01='OPEN',G05='OPEN',CLAIM_PROMOTION=0)
Path('replay_receipt.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
print(json.dumps(report,indent=2))
assert not fail, 'Replay failed; preserve failures'
