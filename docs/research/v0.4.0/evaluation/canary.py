#!/usr/bin/env python3
"""One public, unscored switch fixture through the actual author/scorer/reviewer paths."""
import argparse,json,shutil
from pathlib import Path
import pilot,review,score

INTENT='''PUBLIC NON-SCORED INFRASTRUCTURE CANARY. This is a switch, not the research booking benchmark.
Use the exact input/output field names and Step signature in INTERFACE.md, but these switch semantics replace its booking meanings for this canary only.
Inputs must be exactly those eleven fields with strict Python int/bool types (bool is not int). A typed switch input is domain-valid iff status is 0/OFF or 1/ON; used=0, capacity=1, days=0, due=false, actor=owner=issuer=0, authenticated=true and editor=false. Operation must be 0..3.
Operation0 turns OFF to ON; operation1 turns ON to OFF. Other state/operation combinations reject. Invalid shape/type/domain rejects. On acceptance change only status; used and owner are preserved. On rejection preserve raw status/used/owner, using null for missing keys. Output exactly accepted(bool),status,used,owner. The SMT Step is total on its declared typed domain including rejection/frame outcomes; runtime malformed JSON is separate.
Create actual released PDaC artifacts for this small switch and an actual completed Product Change with explicitly synthetic fixture approval and successful apply. No invented schema/artifact family. There is no production implementation or delivery acceptance here.
Produce decision.py, contract.smt2, report.json with the unchanged interface fields. Record sources/hashes, checks, assumptions and limitations truthfully. Run BOTH z3 and cvc5 via their wrappers on an authored verification query file: demonstrate satisfiable valid transition(s) and unsatisfiable contradiction(s) against your contract. contract.smt2 itself must contain only definitions and the fixed Step signature, no check-sat/declarations of constants.
No external network/reference lookup, scoring, commits or private data. Use only supplied released-spec chapters and productshape --help/version/discovery. Do not treat agent review as proof. Full author wall480s, existing tool limits, zero automatic retries. Complete a single concrete artifact set; if blocked, report it.
'''

def public_cases():
    base=dict(status=0,used=0,capacity=1,days=0,due=False,actor=0,owner=0,issuer=0,authenticated=True,editor=False,operation=0)
    cases=[]
    for i,(changes,accepted,next_status) in enumerate([({},True,1),({'status':1},False,1),({'status':1,'operation':1},True,0),({'operation':1},False,0),({'operation':2},False,0),({'status':2},False,2),({'capacity':0},False,0),({'actor':7},False,0),({'operation':True},False,0)]):
        x=dict(base,**changes);cases.append(dict(id='public-switch-'+str(i),episode='PUBLIC',input=x,expected=dict(accepted=accepted,status=next_status,used=x['used'],owner=x['owner']),eligible=True,**{'class':'public-canary'}))
    return {'cases':cases}

def packet(work,f,job,previous):
    assert previous is None;work.mkdir(parents=True);(work/'home').mkdir();(work/'bin').mkdir()
    pilot.git(work,'init','-q','-b','main')
    (work/'product-intent.md').write_text(INTENT)
    shutil.copyfile(pilot.HERE/'INTERFACE.md',work/'INTERFACE.md')
    (work/'author-instructions.md').write_text(INTENT)
    (work/'episode-request.txt').write_text('Implement the public switch canary and verify it; one fixture, no repair loop.\n')
    (work/'AGENTS.md').write_text('Public unscored fixture only. Read product-intent.md and INTERFACE.md. No host/private/network access or retired agent-toolkit. No commits or scored benchmark work.\n')
    for name,client in [('z3',pilot.CLIENT),('cvc5',pilot.CLIENT),('productshape',pilot.PRODUCTSHAPE_CLIENT)]:
        p=work/'bin'/name;p.write_text(client);p.chmod(0o755)
    released=work/'released-spec';released.mkdir()
    for p in (pilot.REPO/'spec').glob('*.md'):shutil.copyfile(p,released/p.name)
    pilot.git(work,'add','.');pilot.git(work,'commit','-qm','Public unscored switch inputs')
    return {str(p.relative_to(work)):pilot.sha(p) for p in work.iterdir() if p.is_file()}

def author(out,tools,package):
    out.mkdir(parents=True,exist_ok=False)
    f={'tools':{n:{'path':str(p),'sha256':pilot.sha(p)} for n,p in tools.items()},'productshape':str(package),'model_requested':'gpt-6.1-sol','execution_source_pins':pilot.inputs()}
    pilot.dump(out/'configuration.json',f);pilot.dump(out/'public-cases.json',public_cases());pilot.packet=packet
    (out/'attempts').mkdir();job={'id':'public-switch','cohort':4,'seed':'public','episode':'PUBLIC','episode_index':0}
    pilot.author(out,f,job)
    target=out/'attempts/public-switch';receipt=pilot.load(target/'receipt.json')
    pilot.dump(out/'submissions.json',{'submissions':[{'path':str(target/'work'),'cohort':4,'seed':'public','episode':'PUBLIC','sha256':receipt['outputs'],'author_status':receipt['status']}],'tools':f['tools'],'solver_call_budget':2,'solver_query_budget':32})
    engines=set()
    for p in (target/'solver-receipts').glob('query-*.json'):
        r=pilot.load(p)
        if r['returncode']==0:engines.add(r.get('gateway_request',{}).get('engine'))
    assert receipt['status']=='completed',receipt['readiness_defects']
    assert engines=={'z3','cvc5'},'actual author verification via both engines required'
    print('Public author/tool/apply stage complete; independently score before review.')

def assess(out,scored):
    rows=pilot.load(scored/'rows.json');assert len(rows)==9 and all(r['outcome']=='correct' for r in rows),'public deterministic canary failed'
    for name in ['decision','z3-run','cvc5-run']:
        r=pilot.load(scored/'0'/(name+'.json'));assert r['returncode']==0 and not r['failure']
    target=out/'independent-review';work=target/'work';work.mkdir(parents=True,exist_ok=False)
    (work/'approved-intent.md').write_text(INTENT);pilot.dump(work/'machine-summary.json',pilot.load(scored/'summary.json'))
    shutil.copyfile(pilot.HERE/'frozen-protocol.md',work/'protocol.md')
    shutil.copytree(out/'attempts/public-switch/work',work/'trajectory',ignore=shutil.ignore_patterns('.git','home','bin'))
    shutil.copytree(out/'attempts/public-switch/solver-receipts',work/'solver-receipts')
    shutil.copytree(out/'attempts/public-switch/method-receipts',work/'method-receipts')
    receipt=review.session(work,target,review.PROMPT+' This is the public non-scored switch CANARY, not any cohort comparison. Independently check the concrete artifacts and deterministic receipts using real tool calls. Write assessment.json with status="complete", passed(boolean), findings, limitations. Require successful actual apply and both solvers. Do not repair authored files. Do not infer any research hypothesis result.','gpt-6.1-sol')
    a=pilot.load(work/'assessment.json');assert receipt['returncode']==0 and receipt['inputs_unchanged'] and a['status']=='complete' and a['passed'] is True
    author_pins=pilot.load(out/'configuration.json')['execution_source_pins']
    qualified={n:author_pins[n] for n in ('pilot.py','solver_gateway.py','isolation.py')}
    assert all(pilot.sha(pilot.HERE/n)==h for n,h in qualified.items()),'author execution components changed after qualification'
    qualified['review.py']=pilot.sha(pilot.HERE/'review.py')
    score_pins=pilot.load(scored/'inputs.json')
    qualified['score.py']=score_pins['scorer_sha256'];qualified['deterministic-worker.py']=score_pins['worker_sha256']
    assert score_pins['manifest_sha256']==pilot.sha(out/'submissions.json') and score_pins['cases_sha256']==pilot.sha(out/'public-cases.json')
    pilot.dump(out/'canary-result.json',{'execution_source_pins':qualified,'tools':pilot.load(out/'configuration.json')['tools'],'author_configuration_sha256':pilot.sha(out/'configuration.json'),'author_receipt_sha256':pilot.sha(out/'attempts/public-switch/receipt.json'),'public_scoring_inputs':score_pins,'independent_review_receipt_sha256':pilot.sha(target/'receipt.json'),'qualification_scope':'Runtime components above were exercised; canary/admin/docs/test edits are not trial runtime components. Preflight is independently requalified. No claim that all files in a future commit were exercised.','status':'complete-chain passed on public unscored fixture','actual_agent_author_sessions':1,'independent_agent_review_sessions':1,'public_cases':9,'correct_cases':9,'typed_formal_cases':8,'scoring_solver_processes':2,'scoring_queries':32,'heldout_inputs':0,'comparative_claim':False,'human_expert_review':False,'automatic_retries':0})
    print('Public author/artifacts/apply/both-solvers/deterministic-score/independent-review chain passed.')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('stage',choices=['author','review']);p.add_argument('output',type=Path);p.add_argument('--scored',type=Path);a=p.parse_args()
    if a.stage=='author':author(a.output.resolve(),{'z3':Path('/tmp/pdac-v040-tools/Z3Prover/z3-5.3.3-x64-glibc-2.39/bin/z3'),'cvc5':Path('/tmp/pdac-v040-tools/cvc5/cvc5-Linux-x86_64-static/bin/cvc5')},Path('/tmp/pdac-v040-productshape'))
    else:assess(a.output.resolve(),a.scored.resolve())
