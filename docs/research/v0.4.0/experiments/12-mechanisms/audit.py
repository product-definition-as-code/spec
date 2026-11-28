#!/usr/bin/env python3
"""Offline consistency audit: no LLM, solver, package or submitted code execution."""
import argparse, hashlib, json, subprocess, tempfile
from pathlib import Path
import yaml


def sha(data):return hashlib.sha256(data).hexdigest()
def normalized(data):return 'sha256:'+sha(data.replace(b'\r\n',b'\n').replace(b'\r',b'\n'))
def load(path):return json.loads(path.read_text())
def statuses(path):return [s for s in path.read_text().splitlines() if s in ['sat','unsat','unknown']]


def receipts(root):
    records={p.stem:load(p) for p in (root/'logs').glob('*.json')}
    assert records
    queries=0
    for name,record in records.items():
        for suffix in ['stdout','stderr']:assert sha((root/'logs'/(name+'.'+suffix)).read_bytes())==record[suffix+'_sha256']
        assert record['failure_class'] is None
        assert record['llm_calls_by_runner']==record['automatic_retries']==0
        for bound in ['MemoryMax=2147483648','RuntimeMaxSec=30','MemorySwapMax=0','KillMode=control-group']:assert bound in record['containment_command']
        for original,pin in record['input_sha256'].items():
            path=Path(original)
            # Formal files lie inside this retained attempt; no arbitrary external reads.
            relative=path.relative_to(Path(record['cwd']).parent) if Path(record['cwd']).name=='workspace' else None
            if relative is None:
                candidates=[p for p in root.rglob(path.name) if sha(p.read_bytes())==pin]
                assert len(candidates)>=1
                source=candidates[0]
            else:source=root/relative
            assert source.is_relative_to(root) and sha(source.read_bytes())==pin
            queries+=source.read_text().count('(check-sat)')
    return records,queries


def audit(mechanism,governance):
    m=load(mechanism/'result.json');g=load(governance/'result.json')
    mr,mq=receipts(mechanism);gr,gq=receipts(governance)
    assert len(mr)==38 and mq==m['queries']==52
    assert set(mr)=={n+'-'+e for n in [r['name'] for r in m['probes']]+list(m['dependencies']['prototypes']) for e in ['z3','cvc5']}|{'z3-version','cvc5-version'}
    for row in m['probes']:
        path=mechanism/'models'/(row['name']+'.smt2');assert sha(path.read_bytes())==row['input_sha256']
        for engine in ['z3','cvc5']:
            name=row['name']+'-'+engine
            assert mr[name]['returncode']==0 and statuses(mechanism/'logs'/(name+'.stdout'))==row['observed'][engine]['statuses']==[row['expected']]
    for variant,row in m['dependencies']['prototypes'].items():
        assert sha((mechanism/'representations'/variant/'model.smt2').read_bytes())==row['smt_sha256']
        for engine in ['z3','cvc5']:
            assert statuses(mechanism/'logs'/(variant+'-'+engine+'.stdout'))==row['observed'][engine]['statuses']==['unsat','unsat','sat']
    blocked={'initial-draft-blocked','scope-unaccounted-blocked','rule-unaccounted-blocked'}
    assert {n for n,r in gr.items() if r['returncode']!=0}==blocked
    def raw(name):return load(governance/'logs'/(name+'.stdout'))
    for name in blocked:
        assert gr[name]['returncode']==1 and raw(name)['applied'] is False
    for name in blocked-{'initial-draft-blocked'}:assert any(d['code']=='PRODUCT034' for d in raw(name)['diagnostics'])
    assert g['out_of_scope_approval_rejected'] and len(g['approvals'])==len(g['stages'])==3
    assert gq==110
    expected=['sat','unsat','unsat','unsat','unsat','sat','unsat','sat','unsat','sat','sat']
    for row in g['stages']:
        label='baseline' if row['stage']=='baseline' else row['stage']+'-overlay'
        for phase,checks in [(label,row['formal'])]+([] if row['stage']=='baseline' else [(row['stage']+'-accepted',row['post_apply_full_recheck'])]):
            for engine in ['z3','cvc5']:
                assert statuses(governance/'logs'/(phase+'-'+engine+'.stdout'))==checks[engine]['statuses']==expected
        if row['stage']!='baseline':
            name=row['stage'];forecast=raw(name+'-forecast');applied=raw(name+'-apply')
            assert forecast['dryRun'] and not applied['dryRun'] and gr[name+'-apply']['returncode']==0
            assert forecast['affectedCitations']==applied['affectedCitations']==row['forecast']
    assert raw('initial-dry')['dryRun'] and gr['initial-apply']['returncode']==0 and not raw('initial-apply')['dryRun']
    with tempfile.TemporaryDirectory() as temp:
        subprocess.run(['git','clone','--quiet','--no-checkout',str(governance/'history.bundle'),temp],check=True)
        def git(*args):return subprocess.check_output(['git',*args],cwd=temp)
        for approval,row in zip(g['approvals'],g['stages']):
            revision=row['revision'];id=approval['change'].lower();prefix='docs/product/changes/completed/'+id+'/'
            change=git('show',revision+':'+prefix+'change.md');front=yaml.safe_load(change.decode().split('---',2)[1]);assert front['status']=='applied'
            authority=git('show',revision+':fixture-authority.json');assert sha(authority)==approval['authority_sha256'] and json.loads(authority)==g['authority']
            assert approval['change'] in g['authority']['authorized_change_ids']
            assert json.loads(git('show',revision+':'+prefix+'fixture-approval.json'))==approval
            artifacts={}
            for path in git('ls-tree','-r','--name-only',revision,prefix+'proposed').decode().splitlines():
                data=git('show',revision+':'+path);id=yaml.safe_load(data.decode().split('---',2)[1])['id'];artifacts[id]=normalized(data)
                assert data==git('show','HEAD:'+path)
            assert artifacts==approval['proposed']
            destinations={}
            for path in git('ls-tree','-r','--name-only',revision,'docs/product/model').decode().splitlines():
                data=git('show',revision+':'+path)
                if not data.startswith(b'---'):continue
                frontmatter=yaml.safe_load(data.decode().split('---',2)[1])
                if 'id' in frontmatter:destinations[frontmatter['id']]=normalized(data)
            assert all(destinations[id]==pin for id,pin in artifacts.items())
            assert all(entry['reason'].strip() for entry in front['unaffected'])
            if approval['change']=='CHG-SCOPE':assert len(front['unaffected'])==1 and front['unaffected'][0]['scope']=='product'
    return {'status':'consistent public evidence; not provider authentication or independent intent adjudication','mechanism_queries':mq,'governance_queries':gq,'actual_applies':3,'expected_gate_refusals':3,'receipt_count':len(mr)+len(gr),'held_out_access':False,'llm_calls':0}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mechanism',type=Path);p.add_argument('governance',type=Path);a=p.parse_args();print(json.dumps(audit(a.mechanism.resolve(),a.governance.resolve()),indent=2))
