#!/usr/bin/env python3
"""ProductShape → reviewed interpretation → verified/compiled Dafny → actual Python path."""
import argparse, copy, hashlib, json, shutil, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'12-mechanisms'))
from governance import Fixture, AUTHORITY
from experiment import digest


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def wrapper(footprint,lead):
    return f'''
// Generated only from the explicitly supplied synthetic interpretation, not prose.
method Current(capacity: int, used: int, state: int, days: int, owner: int, op: int)
  returns (accepted: bool, nextUsed: int, nextState: int, nextOwner: int)
  requires Inv(capacity, used, state, {footprint}) && 0 <= op <= 2
  ensures accepted == Enabled(capacity, used, state, days, {footprint}, {lead}, op)
  ensures Inv(capacity, nextUsed, nextState, {footprint})
  ensures nextOwner == owner
  ensures nextUsed == (if accepted then (if op == 0 then used + {footprint} else used - {footprint}) else used)
  ensures nextState == (if accepted then (if op == 0 then 1 else if op == 1 then 2 else 3) else state)
{{
  accepted, nextUsed, nextState, nextOwner := Step(capacity, used, state, days, owner, {footprint}, {lead}, op);
}}
'''

class Bridge(Fixture):
    def __init__(self,output,package,tools,authority_url):
        # Reuse the exact fixture gate implementation, with this decision's scope.
        AUTHORITY.update({'decision':authority_url,'scope':'new isolated implementation-bridge fixture only; baseline, lead and footprint changes','authorized_change_ids':['CHG-INITIAL','CHG-LEAD','CHG-FOOTPRINT']})
        super().__init__(output,package,tools)
        self.bridge_rows=[]
        self.dafny=tools/'dafny-lang/dafny/dafny';self.backend=tools/'dafny-lang/dafny/z3/bin/z3-4.12.1'
        self.job('dafny-version',[str(self.dafny),'--version'])
        self.job('backend-version',[str(self.backend),'--version'])
        # Pin the complete extracted Dafny distribution, including Boogie/compiler/runtime.
        self.tool_pins={str(p.relative_to(self.dafny.parent)):sha(p) for p in sorted(self.dafny.parent.rglob('*')) if p.is_file()}

    def job(self,name,command,expected=0):
        from run import run
        r=run(name,command,self.logs,cwd=self.repo)
        assert r.returncode==expected,(name,r.returncode,r.stdout.decode(),r.stderr.decode())
        return r

    def build(self,label,text,expected=0):
        folder=self.out/'implementation'/label;folder.mkdir(parents=True)
        source=folder/'booking.dfy';source.write_text(text)
        args=[str(self.dafny),'build' if expected==0 else 'verify','--cores','1','--solver-path',str(self.backend),'--verification-time-limit','20']
        if expected==0:args+=['--target','py','--include-runtime','--output',str(folder/'booking')]
        self.job(label+'-verify',args+[str(source)],expected)
        return folder

    def runtime(self,label,folder,semantics,expected=0):
        policy=self.out/'implementation'/(label+'-policy.json');policy.write_text(json.dumps(semantics,indent=2)+'\n')
        path=self.out/'implementation'/(label+'-runtime.json')
        self.job(label+'-runtime',[sys.executable,str(HERE/'runtime_check.py'),str(folder/'booking-py'),str(policy),str(path)],expected)
        return json.loads(path.read_text())

    def bridge(self,label):
        art=self.artifacts();stage=self.rows[-1];sem=self.semantics
        text=(HERE/'booking.dfy').read_text()+wrapper(sem['footprint'],sem['lead_days'])
        folder=self.build(label,text)
        runtime=self.runtime(label,folder,sem)
        generated={str(p.relative_to(folder)):sha(p) for p in sorted(folder.rglob('*')) if p.is_file() and '__pycache__' not in p.parts}
        record={'label':label,'product_revision':self.git('rev-parse','HEAD'),'source_pins':{i:digest(p) for i,p in art.items()},'semantic_interpretation':copy.deepcopy(sem),'contract_sha256':sha(folder/'booking.dfy'),'generated_sha256':generated,'runtime_cases':runtime['case_count'],'runtime_mismatches':runtime['mismatches'],'path_calls':runtime['path_calls'],'verification_receipt':label+'-verify','runtime_receipt':label+'-runtime','formal_dependencies':{'capacity-and-transition':['BR-A','TERM-A','LC-A','UC-A'],'structured-example':['SB-A'],'authority':['fixture-authority.json']},'scope':'booking path only; authorization identity/provider and adoption costs not verified'}
        # Keep formal trust metadata outside the closed v0.3 evidence envelope.
        destination=self.repo/'consumers'/(label+'-bridge.json');destination.write_text(json.dumps(record,indent=2)+'\n')
        revision=self.git('rev-parse','HEAD')
        ev={'format':'pdac-verification-evidence/v1alpha1','provider':'pdac-dafny-reference-bridge','run-id':label,'revision':revision,'results':[{'test-id':'booking/compiled-step','level':'domain','outcome':'passed','citations':[{'id':'SB-A','digest':digest(art['SB-A'])}]}]}
        evidence=self.repo/'evidence/history'/(label+'-implementation.json');evidence.write_text(json.dumps(ev,indent=2)+'\n')
        self.ps(label+'-implementation-evidence','evidence','verify',str(evidence))
        self.git('add','.');self.git('commit','-qm','Record verified compiled bridge '+label)
        record['record_revision']=self.git('rev-parse','HEAD');self.bridge_rows.append(record)
        return folder


def main(package,tools,output):
    authority='https://github.com/product-definition-as-code/spec/issues/135#issuecomment-7249844575'
    paths=[HERE/'bridge.py',HERE/'booking.dfy',HERE/'runtime_check.py',HERE.parent/'12-mechanisms/governance.py',HERE.parent/'11-evolution/experiment.py',HERE.parent/'11-evolution/formal.py',HERE.parent/'run.py']
    sources={str(p.relative_to(HERE.parent)):sha(p) for p in paths}
    e=Bridge(output,package,tools,authority);e.initialize();baseline=e.bridge('baseline-bridge')
    # Defect retained as a negative verification result; do not compile unsafe code.
    text=(HERE/'booking.dfy').read_text()
    e.build('effect-mutant',text.replace('nextUsed := used + footprint;','nextUsed := used + footprint + 1;'),expected=4)
    # A weakened contract may verify an unwanted ownership change. Runtime intent oracle exposes it.
    weak=(text+wrapper(1,60)).replace('  ensures nextOwner == owner\n','').replace('nextUsed, nextState, nextOwner := used, state, owner;','nextUsed, nextState, nextOwner := used, state, owner + 1;')
    folder=e.build('weak-frame',weak);weak_result=e.runtime('weak-frame',folder,e.semantics,expected=1)
    assert weak_result['mismatches']>0
    sem=copy.deepcopy(e.semantics);sem['lead_days']=30
    e.stage('rule','CHG-LEAD',{'BR-A':e.artifacts()['BR-A'].read_text().replace('at most 60 days','at most 30 days').encode()},sem,'Synthetic review: existing inclusive day-30 SB remains valid; UC/LC defer to the changed rule. New wrapper explicitly uses lead 30; old proof remains historical.')
    old=e.runtime('old-after-rule',baseline,sem,expected=1);assert old['mismatches']>0
    rule=e.bridge('rule-bridge')
    sem=copy.deepcopy(e.semantics);sem['footprint']=2;sem['example']={'capacity':2,'next_used':2}
    current=lambda id:e.artifacts()[id].read_text()
    proposed={'TERM-A':current('TERM-A').replace('one indivisible room slot','two indivisible room slots'), 'SB-A':current('SB-A').replace('Capacity is 1','Capacity is 2').replace('used slots are 1','used slots are 2'),'UC-A':current('UC-A').replace('releasing exactly one slot','releasing the footprint defined by TERM-A'),'LC-A':current('LC-A').replace('CONFIRMED holds one','CONFIRMED holds the footprint defined by TERM-A')}
    e.stage('domain','CHG-FOOTPRINT',{i:t.encode() for i,t in proposed.items()},sem,'Synthetic review: TERM, concrete SB and explicit one-slot UC/LC meanings change together. New wrapper uses footprint 2; old executable remains historical, never silently renewed.')
    old_domain=e.runtime('old-after-domain',rule,sem,expected=1);assert old_domain['mismatches']>0
    e.bridge('domain-bridge')
    # Strong non-PDaC control: identical source, verifier, compiler and runtime inputs.
    control=e.build('conventional-control',(output/'implementation/domain-bridge/booking.dfy').read_text())
    control_result=e.runtime('conventional-control',control,e.semantics)
    assert control_result['cases']==json.loads((output/'implementation/domain-bridge-runtime.json').read_text())['cases']
    e.git('bundle','create',str(output/'history.bundle'),'--all')
    assert sources=={str(p.relative_to(HERE.parent)):sha(p) for p in paths}, 'Input source changed during execution; retain outputs as mixed, not qualified'
    assert e.tool_pins=={str(p.relative_to(e.dafny.parent)):sha(p) for p in sorted(e.dafny.parent.rglob('*')) if p.is_file()}, 'Tool distribution changed during execution'
    result={'kind':'public bounded implementation reference; not cohort evaluation','source_main':'6784f50ed376ac5cd08113fff082a2ed552017d4','source_sha256':sources,'authority':AUTHORITY,'tool_distribution_sha256':e.tool_pins,'tool_versions':{'dafny':'4.11.0','backend':'bundled Z3 4.12.1','productshape':'0.26.1'},'stages':e.rows,'bridge':e.bridge_rows,'approvals':e.approvals,'negative_controls':{'effect_mutant_verification_returncode':4,'weak_frame_runtime_mismatches':weak_result['mismatches'],'old_rule_runtime_mismatches':old['mismatches'],'old_domain_runtime_mismatches':old_domain['mismatches']},'control_runtime_cases':control_result['case_count'],'automatic_retries':0,'llm_calls_by_runner':0,'trust':['supplied interpretation/association/fixture judgments','Dafny resolver/verifier/Boogie and bundled Z3','Dafny Python compiler/runtime and CPython','host, driver, Git, ProductShape and package dependencies'],'limits':['single atomic booking; no auth/provider/concurrency/IO/deployment proof','runtime tests finite; proof conditional on valid preconditions','generic method proof remains valid for old parameters; current binding must be reviewed','no human expert validation or independent agent maintenance benefit measured']}
    (output/'run-manifest.json').write_text(json.dumps(result,indent=2)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--productshape',type=Path,required=True);p.add_argument('--tools',type=Path,required=True);p.add_argument('output',type=Path);a=p.parse_args();main(a.productshape.resolve(),a.tools.resolve(),a.output.resolve())
