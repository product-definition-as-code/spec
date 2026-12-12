"""Post-registration independent probes of the loaded E1 comparison functions.
Usage: python3 adversarial-e1.py OUTPUT_JSON
No canonical models or experiment-author files are changed.
"""
import copy,hashlib,importlib.util,json,tempfile
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
IMPL=HERE.parent/'e1-assumptions'
spec=importlib.util.spec_from_file_location('e1reviewed',IMPL/'run.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
base=json.loads((HERE/'reference-cases.json').read_text())['E1']['baseEntities']
products={'BR-REFUND-001','BR-PAYMENT','UC-REQUEST-REFUND','QR-REFUND-AUDIT'}
# Actual core-verified current statuses from independent registered replay, not an empty set.
citations=json.loads(json.loads((HERE/'replay-e1/raw/E1-chain-core.json').read_text())['stdout'])['markdownCitations']
def make():
 records=copy.deepcopy(base)
 for e in records:
  e['dependencyBindings']=[{'targetId':i,'contentSha256':m.sha(next(x['statement'] for x in records if x['id']==i))} for i in e['dependsOn']]
  e['citationPayloads']=[]
 return records
case={'operation':'review','seeds':['A-CALENDAR']}
rows=[]
def probe(identity,records,check):
 typed=m.assess(records,case,products,citations)
 with tempfile.TemporaryDirectory(prefix='pdac-e1-review-') as td:
  root=Path(td)
  for i,e in enumerate(records):(root/f'{i}.md').write_text(m.markdown(e))
  indexed=m.assess(m.load_markdown(root),case,products,citations)
 rows.append({'id':identity,'typed':typed,'markdown':indexed,'parity':typed==indexed,'expectationMatched':typed==indexed and check(typed)})
r=make();r[0]['dependsOn']=['D-REQUEST'];r[0]['dependencyBindings']=[{'targetId':'D-REQUEST','contentSha256':m.sha(r[2]['statement'])}]
probe('R-E1-cycle-through-seed',r,lambda x:x['dependentEntityIds']==['D-REQUEST','D-WINDOW'] and bool(x['cycleMembers']))
r=make();r.append(copy.deepcopy(r[1]));r[-1]['statement']='Conflicting duplicate identity'
probe('R-E1-duplicate-entity-id',r,lambda x:any('duplicate' in d.get('kind','') for d in x['diagnostics']))
r=make();r[0]['statement']+=' '
probe('R-E1-exact-premise-whitespace',r,lambda x:x['externalPremiseBinding']=='stale' and x['productCitationFreshness']=='current')
r=make();r[0]['statement']='Prémise';r[1]['dependencyBindings'][0]['contentSha256']=m.sha(r[0]['statement']);r[0]['statement']='Pre\u0301mise'
probe('R-E1-unicode-normalization',r,lambda x:x['externalPremiseBinding']=='stale')
r=make();r[2]['governs']=[]
probe('R-E1-existing-but-omitted-governs',r,lambda x:x['referenceIntegrity']=='valid' and x['semanticCompleteness']=='unassessed' and x['governedProductIds']==['BR-REFUND-001'])
r=make();r[2]['dependencyBindings'].append({'targetId':'A-CALENDAR','contentSha256':'0'*64})
probe('R-E1-unused-stale-binding',r,lambda x:any('orphan' in d.get('kind','') or 'non-dependency' in d.get('kind','') for d in x['diagnostics']))
result={'postRegistration':True,'registrationCommit':'6bed36ebfadfe8e2f7a9d2b4ad992a12cf294758','citationInputs':'Actual core-verified current statuses loaded from independent registered replay E1-chain-core; product sources remain unchanged by these external-record probes.','hashes':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [IMPL/'run.py',IMPL/'core-bridge.mjs']},'rows':rows}
Path(sys.argv[1]).write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'cases':len(rows),'matches':sum(x['expectationMatched'] for x in rows),'disagreements':[x['id'] for x in rows if not x['expectationMatched']]}))
