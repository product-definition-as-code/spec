"""Replay the discovered false-current regression; separate from 12 registered cases.
Usage: python3 post-registration.py CORE_ENTRY [OUTPUT_DIRECTORY]
"""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent

def run(core_entry,output_directory=None):
 spec=importlib.util.spec_from_file_location('e1',HERE/'run.py');e1=importlib.util.module_from_spec(spec);spec.loader.exec_module(e1)
 out=Path(output_directory) if output_directory else HERE/'post-registration'
 out.mkdir(parents=True,exist_ok=True)
 args=['node',str(HERE/'citation-regression.mjs'),str(e1.SHOP),str(Path(core_entry).resolve())]
 native=subprocess.run(args,capture_output=True,text=True,check=True)
 (out/'native-core.json').write_text(e1.stable({'command':args,'exit':native.returncode,'stdout':native.stdout,'stderr':native.stderr}))
 statuses=json.loads(native.stdout)['results']
 entities=json.loads((HERE/'results/inputs/E1-chain/typed.json').read_text())['entities']
 case={'operation':'review','seeds':['A-CALENDAR']};products={p for e in entities for p in e['governs']}
 checks=[]
 for name in ['current','stale','tampered','unresolved']:
  result=e1.assess(entities,case,products,statuses[name]);observed=result['productCitationFreshness']
  checks.append({'id':'native-'+name,'expected':name,'observed':observed,'pass':observed==name})
 for names,expected in [(['current','stale','tampered'],'tampered'),(['tampered','unresolved'],'unresolved')]:
  observed=e1.citation_freshness([c for name in names for c in statuses[name]])
  checks.append({'id':'aggregate-precedence-'+'-'.join(names),'expected':expected,'observed':observed,'pass':observed==expected})
 for value,expected in [([], 'unassessed'),([{'status':'future-unknown-research-status'}],'unknown')]:
  observed=e1.citation_freshness(value)
  checks.append({'id':'absence-or-unknown-'+expected,'expected':expected,'observed':observed,'pass':observed==expected,'scope':'synthetic adapter control, not a native core status'})
 result={'postRegistration':True,'registeredCaseCountUnchanged':12,'checks':checks,'pass':all(c['pass'] for c in checks),'initialFailure':'failures/attempt-2/','scope':'Native citation statuses and adapter aggregation only; no new canonical product or citation carrier.'}
 (out/'results.json').write_text(e1.stable(result));print(e1.stable(result));return 0 if result['pass'] else 1
if __name__=='__main__':
 if len(sys.argv) not in [2,3]:raise SystemExit(__doc__)
 raise SystemExit(run(*sys.argv[1:]))
