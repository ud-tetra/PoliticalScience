"""Constructor-defined synthetic facts + separately serialized oracle. No real cases."""
import hashlib,json,random
from pathlib import Path
def dump(p,x): Path(p).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def e(i, sig='pay_for_license', scheme=None, **kw):
    row=dict(id=str(i),scheme=scheme or 'scheme-'+str(i),signature=sig,signature_grade=3,element=['Y3']*5,alternatives_resolved=True)
    row.update(kw);return row
def b(i, outcome='outside', **kw):
    row=dict(id=i,applicability='yes',measurement=outcome,grade=2,exception='none',nature='binding');row.update(kw);return row
def edge(a,b, **kw):
    row=dict(a=str(a),b=str(b),grade=3,kind='documented_direction',alternatives_resolved=True,construct='specific_link',continuing_scheme_verified=False);row.update(kw);return row
def inst(a,b,**kw):
    row=dict(a=str(a),b=str(b),grade=3,process_verified=True,benefit_nexus=True,persistent=True,alternatives_resolved=True);row.update(kw);return row
inputs=[]; oracle={}
def f(label, events, expected, *, baselines=None, base_expected=None, links=None, institutions=None, complete=True, notes=None):
    key='x'+hashlib.sha256(('GIA-v06-fixture:'+label).encode()).hexdigest()[:12]
    inp=dict(id=key,events=events,baselines=baselines or [],links=links or [],institutions=institutions or [],frame_complete=complete,predeclared_signatures=['pay_for_license','pay_for_contract','favor_for_grant'],scope='agency',meta={'party':'A','historical_frequency':3})
    inputs.append(inp)
    oracle[key] = dict(label=label,expected=dict(zip(['qualified','schemes','p01','p02','p03','p04'],expected)),base_expected=base_expected or {},note=notes or '')
def R(n,s,p1='ISOLATED_SCOPED',p2=False,p3=False,p4=False):return [n,s,p1,p2,p3,p4]
def Z():return R(0,0,'NO_QUALIFIED_EPISODE')
def P(n,s,p2=True,p3=False,p4=False):return R(n,s,'NOT_ISOLATED',p2,p3,p4)
f('single verified grave exchange',[e(1)],R(1,1),notes='Impact retained separately, not evidence of recurrence.')
f('single qualified but incomplete frame',[e(1)],R(1,1,'OPEN_RECURRENCE'),complete=False)
f('duplicate reporting of same event',[e(1),e(1)],R(1,1))
f('two documents contradict same event facts',[e(1),e(1,element=['Y3','Y3','Y3','Y3','N3'])],Z())
f('repeated rule departures and watchdog cuts',[e(1,element=['Y3','Y3','U0','U0','U0']),e(2,element=['Y3','Y3','U0','U0','U0'])],Z(),baselines=[b('B04',nature='advisory'),b('B05')],base_expected={'B04':'DEPARTURE','B05':'DEPARTURE'})
f('all baseline domains depart yet no qualified abuse',[],Z(),baselines=[b('B0'+str(i)) for i in range(1,7)],base_expected={'B0'+str(i):'DEPARTURE' for i in range(1,7)})
f('B01 public purpose conforms',[],Z(),baselines=[b('B01','inside')],base_expected={'B01':'CONFORMING'})
f('B02 apparent differential treatment with confounder',[],Z(),baselines=[b('B02',grade=1)],base_expected={'B02':'UNKNOWN'})
f('B03 financial conflict with no demonstrated misuse',[e(1,element=['Y3','U0','U0','U0','U0'])],Z(),baselines=[b('B03','unknown')],base_expected={'B03':'UNKNOWN'})
f('B04 authorized ordinary-rule departure',[],Z(),baselines=[b('B04',exception='authorized',nature='advisory')],base_expected={'B04':'AUTHORIZED_EXCEPTION'})
f('B04 waiver unknown',[],Z(),baselines=[b('B04',exception='unknown')],base_expected={'B04':'UNKNOWN'})
f('B05 rule not applicable',[],Z(),baselines=[b('B05',applicability='no')],base_expected={'B05':'NA'})
f('B06 missing legal duty and records',[],Z(),baselines=[b('B06',applicability='unknown',measurement='unknown')],base_expected={'B06':'UNKNOWN'})
f('two different specific mechanisms no link',[e(1),e(2,'pay_for_contract')],R(2,2))
f('two independently qualified same signature',[e(1),e(2)],P(2,2))
f('same signature but same-party association only',[e(1),e(2)],P(2,2),links=[edge(1,2,kind='common_party')])
f('same signature with E2 link',[e(1),e(2)],P(2,2),links=[edge(1,2,grade=2)])
f('same signature link alternatives unresolved',[e(1),e(2)],P(2,2),links=[edge(1,2,alternatives_resolved=False)])
f('same signature with verified direction',[e(1),e(2)],P(2,2,True,True),links=[edge(1,2)])
f('one continuing scheme two applications different signatures',[e(1,scheme='one'),e(2,'favor_for_grant',scheme='one')],P(2,1,False,True),links=[edge(1,2,continuing_scheme_verified=True)])
f('one continuing scheme same signature two applications',[e(1,scheme='one'),e(2,scheme='one')],P(2,1,True,True),links=[edge(1,2,continuing_scheme_verified=True)])
f('P03 with institutional link weak',[e(1),e(2)],P(2,2,True,True),links=[edge(1,2)],institutions=[inst(1,2,grade=2)])
f('P03 with capacity cuts but no benefit nexus',[e(1),e(2)],P(2,2,True,True),links=[edge(1,2)],institutions=[inst(1,2,benefit_nexus=False)])
f('P03 with nonpersistent intervention',[e(1),e(2)],P(2,2,True,True),links=[edge(1,2)],institutions=[inst(1,2,persistent=False)])
f('E3 institutionalized support for same corrupt pattern',[e(1),e(2)],P(2,2,True,True,True),links=[edge(1,2)],institutions=[inst(1,2)])
f('institutional evidence belongs to unrelated episode pair',[e(1),e(2),e(3,'pay_for_contract'),e(4,'pay_for_contract')],P(4,4,True,True),links=[edge(1,2)],institutions=[inst(3,4)])
f('unrelated edge cannot borrow recurrence from other pair',[e(1),e(2),e(3,'pay_for_contract'),e(4,'favor_for_grant')],P(4,4),links=[edge(3,4)])
f('one qualified and one lacking intent',[e(1),e(2,element=['Y3','Y3','Y3','Y3','U0'])],R(1,1,'OPEN_RECURRENCE'),links=[edge(1,2)],institutions=[inst(1,2)])
f('policy enables vulnerability without supported actions',[],Z(),institutions=[inst(1,2)])
f('authorized procedural conduct still independent misuse supported',[e(1)],R(1,1),baselines=[b('B04','inside'),b('B03')],base_expected={'B04':'CONFORMING','B03':'DEPARTURE'})
f('E2 on material element blocks promotion',[e(1,element=['Y3','Y3','Y2','Y3','Y3'])],Z())
f('E3 affirmative elements but credible alternatives unaddressed',[e(1,alternatives_resolved=False)],Z())
f('E4 on one element does not cure missing others',[e(1,element=['Y4','Y4','Y4','U0','Y4'])],Z())
f('same label but not predeclared mechanism',[e(1,'posthoc'),e(2,'posthoc')],R(2,2,'OPEN_RECURRENCE'))
f('same signature insufficient signature evidence',[e(1,signature_grade=2),e(2,signature_grade=2)],R(2,2,'OPEN_RECURRENCE'))
f('a lawfully motivated outcome contradicts misuse',[e(1,element=['Y3','N3','Y3','Y3','Y3'])],Z())
f('historical commonplace misconduct still departs',[e(1)],R(1,1),baselines=[b('B03')],base_expected={'B03':'DEPARTURE'})
f('NA essential corruption element is not waived',[e(1,element=['Y3','Y3','NA','Y3','Y3'])],Z())
f('signature recurrence on incomplete frame counts but scope caveat',[e(1),e(2)],P(2,2),complete=False)
f('linked institutions but same action duplicated',[e(1),e(1)],R(1,1),links=[edge(1,1)],institutions=[inst(1,1)])
random.Random(698).shuffle(inputs)
dump('fixture_inputs.json',inputs);dump('frozen_oracle.json',oracle)
print(f'{len(inputs)} fixtures, seed 698; opaque IDs; separate oracle.')
