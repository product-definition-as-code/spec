#!/usr/bin/env python3
"""Audit public bridge evidence without executing compiler, generated code, solver or LLM."""
import argparse,hashlib,json,subprocess,tempfile
from pathlib import Path
import yaml


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def load(path):return json.loads(path.read_text())
def normalized(data):return 'sha256:'+hashlib.sha256(data.replace(b'\r\n',b'\n').replace(b'\r',b'\n')).hexdigest()


def audit(root):
    m=load(root/'run-manifest.json');assert m['llm_calls_by_runner']==m['automatic_retries']==0
    logs={p.stem:load(p) for p in (root/'logs').glob('*.json')}
    failures={'initial-draft-blocked':1,'rule-unaccounted-blocked':1,'domain-unaccounted-blocked':1,'effect-mutant-verify':4,'weak-frame-runtime':1,'old-after-rule-runtime':1,'old-after-domain-runtime':1}
    expected={'version','node-version','z3-version','cvc5-version','init','dafny-version','backend-version','chg-initial-create','initial-draft-blocked','chg-initial-overlay','chg-initial-acknowledged','initial-dry','initial-apply','baseline-validation','cite-proof-contract-uc-a','cite-proof-contract-sb-a','cite-proof-contract-sb-auth','cite-rule-contract-br-a','baseline-z3','baseline-cvc5','baseline-new-evidence','baseline-citations','effect-mutant-verify','weak-frame-verify','weak-frame-runtime','old-after-rule-runtime','old-after-domain-runtime','conventional-control-verify','conventional-control-runtime'}
    for stage,change in [('rule','chg-lead'),('domain','chg-footprint')]:
        expected.update(change+s for s in ['-create','-overlay','-acknowledged'])
        expected.update(stage+s for s in ['-draft-overlay','-unaccounted-blocked','-forecast','-apply','-validation','-old-evidence','-citations','-new-evidence'])
        expected.update(stage+'-'+phase+'-'+engine for phase in ['overlay','accepted'] for engine in ['z3','cvc5'])
    for label in ['baseline-bridge','rule-bridge','domain-bridge']:expected.update(label+s for s in ['-verify','-runtime','-implementation-evidence'])
    assert set(logs)==expected,(set(logs)-expected,expected-set(logs))
    def raw(name):return load(root/'logs'/(name+'.stdout'))
    query_count=0
    for name,r in logs.items():
        assert r['returncode']==failures.get(name,0) and r['failure_class'] is None,(name,r)
        for suffix in ['stdout','stderr']:assert sha(root/'logs'/(name+'.'+suffix))==r[suffix+'_sha256']
        for limit in ['RuntimeMaxSec=30','MemoryMax=2147483648','MemorySwapMax=0','TasksMax=64','KillMode=control-group']:assert limit in r['containment_command']
        for original,pin in r['input_sha256'].items():
            relative=Path(original).relative_to(Path(r['cwd']).parent);p=(root/relative).resolve();assert p.is_relative_to(root.resolve())
            assert sha(p)==pin
            if p.suffix=='.smt2':query_count+=p.read_text().count('(check-sat)')
    assert query_count==110
    for label in ['baseline-bridge','rule-bridge','domain-bridge','conventional-control','weak-frame']:
        r=logs[label+'-verify'];assert '--no-verify' not in r['command'] and r['command'][1]=='build'
        assert '--include-runtime' in r['command'] and '--target' in r['command'] and 'py' in r['command']
        assert '2 verified, 0 errors' in (root/'logs'/(label+'-verify.stdout')).read_text()
    for label in ['baseline-bridge','rule-bridge','domain-bridge','conventional-control','weak-frame','old-after-rule','old-after-domain']:
        result=load(root/'implementation'/(label+'-runtime.json'));rows=result['cases']+result['sequence'];sem=result['policy'];f=sem['footprint']
        assert len(rows)==result['case_count'] and result['path_calls']=={'Current':len(rows),'Step':len(rows)}
        assert result['mismatches']==sum(r['actual']!=r['expected'] for r in rows)
        assert all(r['match']==(r['actual']==r['expected']) for r in rows)
        # Never count observations outside current interpretation's preconditions.
        for row in rows:
            cap,used,state,days,owner,op=row['input'];assert cap>0 and 0<=used<=cap and 0<=state<=3 and (state!=1 or used>=f) and 0<=op<=2
        if label not in ['weak-frame','old-after-rule','old-after-domain']:assert result['mismatches']==0
        else:assert result['mismatches']>0
    for name,label in [('weak_frame_runtime_mismatches','weak-frame'),('old_rule_runtime_mismatches','old-after-rule'),('old_domain_runtime_mismatches','old-after-domain')]:
        assert m['negative_controls'][name]==load(root/'implementation'/(label+'-runtime.json'))['mismatches']
    assert m['negative_controls']['effect_mutant_verification_returncode']==logs['effect-mutant-verify']['returncode']==4
    assert load(root/'implementation/conventional-control-runtime.json')['cases']==load(root/'implementation/domain-bridge-runtime.json')['cases']
    expected_formal=['sat','unsat','unsat','unsat','unsat','sat','unsat','sat','unsat','sat','sat']
    for label in ['baseline','rule-overlay','rule-accepted','domain-overlay','domain-accepted']:
        for engine in ['z3','cvc5']:
            actual=[s for s in (root/'logs'/(label+'-'+engine+'.stdout')).read_text().splitlines() if s in ['sat','unsat','unknown']]
            assert actual==expected_formal
    for stage in ['rule','domain']:
        assert raw(stage+'-forecast')['dryRun'] and not raw(stage+'-apply')['dryRun']
        assert raw(stage+'-forecast')['affectedCitations']==raw(stage+'-apply')['affectedCitations']
        assert raw(stage+'-unaccounted-blocked')['applied'] is False
    with tempfile.TemporaryDirectory() as temp:
        subprocess.run(['git','clone','--quiet','--no-checkout',str(root/'history.bundle'),temp],check=True)
        def git(*args):return subprocess.check_output(['git',*args],cwd=temp)
        def artifacts(revision,prefix):
            by_id={}
            for path in git('ls-tree','-r','--name-only',revision,prefix).decode().splitlines():
                if not path.endswith('.md'):continue
                data=git('show',revision+':'+path)
                if not data.startswith(b'---'):continue
                front=yaml.safe_load(data.decode().split('---',2)[1])
                if 'id' in front:by_id[front['id']]=normalized(data)
            return by_id
        for row in m['bridge']:
            rev=row['product_revision'];assert artifacts(rev,'docs/product/model')==row['source_pins']
            folder=root/'implementation'/row['label'];assert sha(folder/'booking.dfy')==row['contract_sha256']
            for path,pin in row['generated_sha256'].items():assert sha(folder/path)==pin
            record=load(root/'implementation'/(row['label']+'-runtime.json'));assert record['mismatches']==row['runtime_mismatches']==0 and record['case_count']==row['runtime_cases']
            assert record['policy']==row['semantic_interpretation']
            evidence=json.loads(git('show',row['record_revision']+':evidence/history/'+row['label']+'-implementation.json'))
            assert evidence['revision']==rev and evidence['results'][0]['citations']==[{'id':'SB-A','digest':row['source_pins']['SB-A']}]
            assert raw(row['label']+'-implementation-evidence')['documents'][0]['runRevision']==rev
        for approval,row in zip(m['approvals'],m['stages']):
            revision=row['revision'];prefix='docs/product/changes/completed/'+approval['change'].lower()+'/'
            change=yaml.safe_load(git('show',revision+':'+prefix+'change.md').decode().split('---',2)[1]);assert change['status']=='applied'
            assert artifacts(revision,prefix+'proposed')==approval['proposed']
            live=artifacts(revision,'docs/product/model');assert all(live[i]==p for i,p in approval['proposed'].items())
            for path in git('ls-tree','-r','--name-only',revision,prefix).decode().splitlines():assert git('show',revision+':'+path)==git('show','HEAD:'+path)
            authority=git('show',revision+':fixture-authority.json');assert normalized(authority)=='sha256:'+approval['authority_sha256']
            assert json.loads(authority)==m['authority']
    return {'status':'consistent bounded bridge evidence; not proof authentication or prose-fidelity adjudication','tool_jobs':len(logs),'external_smt_queries':query_count,'verified_positive_wrappers':3,'actual_product_applies':3,'negative_jobs':failures,'llm_calls':0}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);a=p.parse_args();print(json.dumps(audit(a.output.resolve()),indent=2))
