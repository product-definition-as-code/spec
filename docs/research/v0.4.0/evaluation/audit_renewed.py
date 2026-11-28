"""Audit renewed-trial public provenance/accounting without an LLM, model worker or solver."""
import argparse,collections,hashlib,importlib.util,json,re,subprocess,tarfile,tempfile
from pathlib import Path

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_text())

def audit(folder):
    result=load(folder/'result.json');archive=folder/'public-evidence.tar.gz'
    assert sha(archive)==result['public_archive_sha256']
    with tempfile.TemporaryDirectory(prefix='pdac-renewed-audit-') as temp:
        root=Path(temp)
        with tarfile.open(archive) as tar:
            assert all(m.isfile() or m.isdir() for m in tar.getmembers())
            tar.extractall(root,filter='data')
        index=load(root/'manifest.json');assert sha(root/'manifest.json')==result['public_file_manifest_sha256']
        assert {str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}==set(index)|{'manifest.json'}
        for name,pin in index.items():assert sha(root/name)==pin,name
        frozen=load(root/'frozen-inputs.json');approval=load(root/'approval.json');freeze=load(root/'output-freeze.json')
        assert sha(root/'frozen-inputs.json')==result['frozen_manifest_sha256']==approval['frozen_manifest_sha256']==freeze['frozen_manifest_sha256']
        assert frozen['source_revision']==result['source_commit']==approval['source_revision']
        assert sha(root/'submissions.json')==freeze['submissions_sha256']
        for name,pin in frozen['public_inputs'].items():assert sha(root/'source'/name)==pin,name
        for name,pin in freeze['files'].items():assert sha(root/name)==pin,name
        receipts=[load(p) for p in (root/'attempts').glob('*/receipt.json')]
        assert len(receipts)==64
        statuses=collections.Counter(x['status'] for x in receipts)
        launched=[x for x in receipts if 'wall_seconds' in x]
        assert dict(statuses)==result['author_statuses'] and len(launched)==result['launched_author_sessions']
        histories=0
        for receipt in launched:
            target=root/'attempts'/receipt['job']['id'];work=target/'work'
            assert sha(target/'events.jsonl')==receipt['events_sha256']
            for name,pin in receipt['input_pins'].items():assert sha(work/name)==pin
            for name,pin in receipt['outputs'].items():assert sha(work/name)==pin
            # Frozen coordinator-created bundles; disable hooks/fsmonitor and do not check out/run authored code.
            assert re.fullmatch('[a-f0-9]{40}',receipt['revision'])
            history=root/('verify-history-'+str(histories))
            subprocess.run(['git','-c','core.hooksPath=/dev/null','-c','core.fsmonitor=false','clone','--quiet','--no-checkout',str(work/'history.bundle'),str(history)],check=True,timeout=15)
            subprocess.run(['git','-C',str(history),'cat-file','-e',receipt['revision']+'^{commit}'],check=True,timeout=15)
            for name,pin in {**receipt['input_pins'],**receipt['outputs']}.items():
                data=subprocess.check_output(['git','-C',str(history),'show',receipt['revision']+':'+name],timeout=15)
                assert hashlib.sha256(data).hexdigest()==pin,name
            if receipt['job']['cohort']==4 and receipt['status']=='completed' and receipt['job']['episode_index']:
                job=receipt['job'];prior=next(x for x in frozen['plan'] if x['seed']==job['seed'] and x['cohort']==4 and x['episode_index']==job['episode_index']-1)
                previous=root/'attempts'/prior['id']/'work/docs/product/changes/completed'
                for p in previous.rglob('*'):
                    if p.is_file():assert sha(work/'docs/product/changes/completed'/p.relative_to(previous))==sha(p)
            histories+=1
        materialized=load(root/'apply-materialization.json')['changes'];assert len(materialized)==8
        for item in materialized:
            target=root/'attempts'/item['attempt'];receipt_path=root/item['command_receipt'];command=load(receipt_path)
            args=command['gateway_request']['args']
            assert command['returncode']==0 and args[:3]==['change','apply',item['change']]
            assert not any(x in ('--help','-h','--dry-run') or x.startswith('--dry-run=') for x in args)
            stdout=receipt_path.with_suffix('.stdout');assert sha(stdout)==command['stdout_sha256']==item['applied_output_sha256']
            body=load(stdout);assert body['dryRun'] is False
            move=next(x for x in body['actions'] if x['kind']=='move-change');completed=target/'work'/move['to']
            assert re.search(r'^status:\s*applied\s*$',(completed/'change.md').read_text(),re.M)
            changed=body['diff']['added']+body['diff']['modified'];assert len(changed)==item['changed_artifacts'] and not body['diff']['removed']
            for artifact in changed:
                action=next(x for x in body['actions'] if x.get('to')==artifact['file'])
                proposal=completed/Path(action['from']).relative_to(move['from'])
                for p in (target/'work'/artifact['file'],proposal):
                    data=p.read_bytes().replace(b'\r\n',b'\n').replace(b'\r',b'\n')
                    assert 'sha256:'+hashlib.sha256(data).hexdigest()==artifact['digest']
        spec=importlib.util.spec_from_file_location('frozen_renewed_scorer',root/'source/score.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        rows=load(root/'score/public-rows.json');stored=load(root/'score/summary.json');recomputed=module.summarize(rows)
        assert len(rows)==4656
        for key in ('counts','comparisons','primary_screen_both_schedules'):assert recomputed[key]==stored[key],key
        sort=lambda items:sorted(items,key=lambda x:(x['seed'],x['episode'],x['id']))
        assert sort(recomputed['paired_4_vs_3'])==sort(stored['paired_4_vs_3'])
        scorepins=load(root/'score/inputs.json');assert scorepins['manifest_sha256']==sha(root/'submissions.json')
        assert scorepins['cases_sha256']==frozen['custody_commitment']['private_commitments']['cases.json']
        assert scorepins['scorer_sha256']==sha(root/'source/score.py') and scorepins['worker_sha256']==sha(root/'source/deterministic-worker.py')
        # Independent row counts avoid the legacy formal_unknown outcome/flag key collision.
        totals=collections.defaultdict(collections.Counter)
        for row in rows:
            c=totals[str(row['cohort'])];c['eligible']+=1;c[row['outcome']]+=1
            for k in ('formal_applicable','formal_unknown','formal_mismatch'):c[k]+=bool(row.get(k))
        actual={k:dict(v) for k,v in totals.items()};assert actual==result['row_totals']
        assert len(list((root/'reviews').glob('*/receipt.json')))==9
        for receipt in (root/'reviews').glob('*/receipt.json'):
            value=load(receipt);assert sha(receipt.parent/'events.jsonl')==value['events_sha256']
            for name,pin in value['input_pins'].items():assert sha(receipt.parent/'work'/name)==pin
        safe_index=load(root/'score/scoring-receipts-index.json')
        for item in safe_index['transformations']:assert sha(root/'score'/item['public_file'])==item['public_sha256']
        ledger=safe_index['scientific_solver_ledger'];assert ledger['call_limit']==64 and ledger['query_limit']==7776
        assert len({x['id'] for x in ledger['reservations']})==len(ledger['reservations'])
        assert sum(x['calls'] for x in ledger['reservations'])==result['scoring']['reserved_solver_processes']<=64
        assert sum(x['queries'] for x in ledger['reservations'])==result['scoring']['reserved_solver_queries']<=7776
        recorded=safe_index['receipts'];assert len(recorded)==result['scoring']['completed_python_worker_processes']+result['scoring']['completed_solver_processes']
        assert all(x['returncode']==0 and not x['failure'] and x['automatic_retries']==0 for x in recorded)
        solver_receipts=[x for x in recorded if x['command'][0]=='/solver']
        assert len(solver_receipts)==sum(x['calls'] for x in ledger['reservations'])
        summary={'audit':'passed','planned_slots':64,'launched_authors':len(launched),'histories_verified':histories,'materialized_changes_verified':len(materialized),'observations':len(rows),'row_totals':actual,'primary_screen_both_schedules':stored['primary_screen_both_schedules'],'LLM_calls':0,'solver_calls':0,'authored_programs_executed':0,'scope':'public provenance/accounting only; private oracle faithfulness, hidden assumptions and universal correctness are not proved'}
        print(json.dumps(summary,indent=2));return summary

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('result_folder',type=Path);a=p.parse_args();audit(a.result_folder)
