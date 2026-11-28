#!/usr/bin/env python3
"""Explicitly scoped synthetic approval fixture; real released ProductShape gates."""
import argparse, copy, hashlib, json, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'11-evolution'))
from experiment import Experiment, digest, fm, amend

AUTHORITY={
 'decision':'https://github.com/product-definition-as-code/spec/issues/135#issuecomment-7246092759',
 'kind':'coordinator-authored synthetic fixture delegation under owner exploratory authorization; not human product acceptance',
 'scope':'new isolated disposable repository only; synthetic initial, product-wide constraint and lead change',
 'authorized_change_ids':['CHG-INITIAL','CHG-SCOPE','CHG-LEAD'],
 'actor':'research fixture driver',
 'required_gates':'released ProductShape overlay validation, explicit cause judgments with exact pins, dry-run before apply, post-apply validation',
 'prohibitions':['real product approval','normative changes','automatic product acceptance outside this fixture','claiming semantic review by ProductShape'],
}

class Fixture(Experiment):
    def __init__(self,*args):
        super().__init__(*args)
        self.authority_path=self.repo/'fixture-authority.json'
        self.authority_path.write_text(json.dumps(AUTHORITY,indent=2)+'\n')
        self.approvals=[]

    def authorize(self,id):
        assert id in AUTHORITY['authorized_change_ids'],'No synthetic approval delegation for '+id
        assert self.repo==self.out/'workspace' and self.repo.is_relative_to(self.out)
        assert json.loads(self.authority_path.read_text())==AUTHORITY

    def approve_fixture(self,d,reason):
        id=fm(d/'change.md')['id'];self.authorize(id)
        # Bind the exact proposed bytes before changing the synthetic approval state.
        proposed={fm(p)['id']:digest(p) for p in (d/'proposed').glob('*.md')}
        report=self.ps(d.name+'-overlay','change','validate',id)
        assert not report['summary']['errors']
        art=self.artifacts();future={fm(p)['id']:p for p in (d/'proposed').glob('*.md')}
        causes=[x for x in report['diagnostics'] if x['code']=='PRODUCT029']
        ledger=[]
        for cause in causes:
            common={'cause':cause['target'],'relationship':cause['field'],'cause-digest':digest(future[cause['target']]),'reason':reason}
            if 'artifact' in cause:
                common.update({'id':cause['artifact'],'digest':digest(art[cause['artifact']])})
            else:
                assert cause['field']=='applies-to'
                common['scope']='product'
            ledger.append(common)
        amend(d/'change.md',lambda data,body:({**data,'status':'approved','unaffected':ledger},body))
        verified=self.ps(d.name+'-acknowledged','change','validate',id)
        assert not verified['summary']['errors'] and not any(x['code']=='PRODUCT029' for x in verified['diagnostics'])
        receipt={'change':id,'authority_sha256':hashlib.sha256(self.authority_path.read_bytes()).hexdigest(),'proposed':proposed,'explicit_review_reason':reason,'accounted_causes':causes,'claim':'synthetic fixture approval only; externally imposed test judgments, not inferred semantic equivalence'}
        (d/'fixture-approval.json').write_text(json.dumps(receipt,indent=2)+'\n');self.approvals.append(receipt)
        return causes


def main(package,tools,output):
    e=Fixture(output,package,tools)
    denied=False
    try:e.authorize('CHG-REAL-PRODUCT')
    except AssertionError:denied=True
    assert denied
    e.initialize()
    constraint=b'''---
id: CON-FIXTURE
type: constraint
title: Synthetic product decision authority
status: draft
---

## Constraint

Only the research fixture driver may install the explicitly scoped synthetic approval states listed in fixture-authority.json in this disposable product. No real product approval is implied.

## Rationale

Exercise the released product-wide constraint accounting, with no applies-to narrowing.

## Consequences

Product Changes remain required. Every affected unchanged artifact requires explicit cause accounting.
'''
    e.stage('scope','CHG-SCOPE',{'CON-FIXTURE':constraint},copy.deepcopy(e.semantics),'Synthetic review for this fixed public scope constraint: every existing artifact remains compatible because its policy is unchanged; execution governance is bounded to this disposable fixture. This is an authored judgment, not mathematical certification.')
    sem=copy.deepcopy(e.semantics);sem['lead_days']=30
    old=e.artifacts()['BR-A'].read_text();assert 'at most 60 days' in old
    e.stage('rule','CHG-LEAD',{'BR-A':old.replace('at most 60 days','at most 30 days').encode()},sem,'Synthetic lead-change review: inclusive day 30 SB remains valid; generic lifecycle/use-case delegate to BR-A; CON-FIXTURE retains the same synthetic authority boundary. All computed causes are explicitly pinned.')
    e.git('bundle','create',str(output/'history.bundle'),'--all')
    result={'authority':AUTHORITY,'out_of_scope_approval_rejected':denied,'approvals':e.approvals,'stages':e.rows,'llm_calls':0,'automatic_retries':0,'driver_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'shared_driver_sha256':e.driver_sources}
    (output/'result.json').write_text(json.dumps(result,indent=2)+'\n')
    assert len(e.approvals)==3
    assert len(e.rows[1]['one_hop_causes'])==1 and 'artifact' not in e.rows[1]['one_hop_causes'][0]
    for row in e.rows[1:]:assert row['forecast']==json.loads((e.logs/(row['stage']+'-apply.stdout')).read_text())['affectedCitations']

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--productshape',type=Path,required=True);p.add_argument('--tools',type=Path,required=True);p.add_argument('output',type=Path);a=p.parse_args();main(a.productshape.resolve(),a.tools.resolve(),a.output.resolve())
