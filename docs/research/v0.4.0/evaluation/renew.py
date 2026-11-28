#!/usr/bin/env python3
"""Bind one corrected execution to actual standing G2 authority; never synthesize owner approval."""
import argparse,hashlib,json
from pathlib import Path
from pilot import load,dump,sha,inputs,load_json_command

SEMANTIC=('INTERFACE.md','author-instructions.md','intent.json','product-intent.md','public-examples.json','tasks.json')
def qualified(current,preflight,canary):
    assert preflight['passed'] is True
    assert canary['status']=='complete-chain passed on public unscored fixture'
    expected=('pilot.py','solver_gateway.py','isolation.py','review.py','score.py','deterministic-worker.py')
    assert set(canary['execution_source_pins'])==set(expected),'incomplete canary runtime qualification'
    assert all(current['public_inputs'][n]==canary['execution_source_pins'][n] for n in expected),'canary exercised different runtime source'
    assert set(preflight['execution_source_pins'])=={'preflight.py','isolation.py'}
    assert all(current['public_inputs'][n]==h for n,h in preflight['execution_source_pins'].items()),'preflight exercised different source'
    assert all(current[k]==preflight[k] for k in ('codex_cli_version','codex_launcher_sha256'))
    assert {k:v['sha256'] for k,v in current['tools'].items()}=={k:v['sha256'] for k,v in canary['tools'].items()},'canary used different solvers'
    assert canary['public_cases']==canary['correct_cases']==9 and canary['heldout_inputs']==0
    assert canary['actual_agent_author_sessions']==canary['independent_agent_review_sessions']==1
    for k in ('author_configuration_sha256','author_receipt_sha256','independent_review_receipt_sha256'):
        assert len(canary[k])==64 and all(c in '0123456789abcdef' for c in canary[k])

def bind(output,original,decision,preflight,canary):
    current=load(output/'frozen-inputs.json');prior=load(original/'frozen-inputs.json');old=load(original/'approval.json')
    assert old['frozen_manifest_sha256']==sha(original/'frozen-inputs.json')
    assert current['public_inputs']==inputs()
    assert all(current['public_inputs'][n]==prior['public_inputs'][n] for n in SEMANTIC)
    for k in ('plan','limits','model_requested','reasoning_effort','codex_cli_version','codex_launcher_sha256','productshape_tree_sha256','productshape_lock_sha256','productshape_cli_sha256','custody_commitment'):
        assert current[k]==prior[k], 'approved protocol/implementation changed: '+k
    assert {k:v['sha256'] for k,v in current['tools'].items()}=={k:v['sha256'] for k,v in prior['tools'].items()}
    qualified(current,load(preflight),load(canary))
    repo=load_json_command(['gh','api','repos/product-definition-as-code/spec']);assert (repo['full_name'],repo['id'])==('product-definition-as-code/spec',1318490705)
    def comment(url,issue):
        prefix=f'https://github.com/product-definition-as-code/spec/issues/{issue}#issuecomment-';assert url.startswith(prefix)
        c=load_json_command(['gh','api','repos/product-definition-as-code/spec/issues/comments/'+url[len(prefix):]])
        assert c['html_url']==url and c['user']['login']=='juangcarmona';return c
    g1=comment(old['url'],130);assert 'G1 decision: approve' in g1['body'] and prior['source_revision'] in g1['body'] and old['frozen_manifest_sha256'] in g1['body']
    g2=comment(decision,135);assert 'G2 REVISE' in g2['body'] and 'one renewed' in g2['body']
    record={'url':decision,'source_revision':current['source_revision'],'frozen_manifest_sha256':sha(output/'frozen-inputs.json'),'comment_body_sha256':hashlib.sha256(g2['body'].encode()).hexdigest(),'renewal':{'one_trial':True,'original_g1_approval':old,'original_manifest_sha256':sha(original/'frozen-inputs.json'),'original_source_revision':prior['source_revision'],'preflight_sha256':sha(preflight),'public_canary_sha256':sha(canary),'unchanged_semantic_inputs':{k:current['public_inputs'][k] for k in SEMANTIC}},'authority_limitation':'G1 approved original intent/protocol. Actual subsequent owner G2 REVISE authorizes corrected execution and coordinator freeze, not a new owner signature on this manifest; GitHub receipt transcribes the active-session instruction.'}
    target=output/'approval.json';assert not target.exists();dump(target,record)
    print('Actual standing G2 authority bound to one corrected manifest; no new owner decision fabricated.')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);p.add_argument('--original',type=Path,required=True);p.add_argument('--owner-decision',required=True);p.add_argument('--preflight',type=Path,required=True);p.add_argument('--canary',type=Path,required=True);a=p.parse_args();bind(a.output,a.original,a.owner_decision,a.preflight,a.canary)
