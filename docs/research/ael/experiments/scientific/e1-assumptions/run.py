"""E1 registered engineering comparison. No canonical models or contracts are changed.
Usage: python3 run.py CLI_ENTRY CORE_ENTRY [OUTPUT_DIRECTORY]
Runs in temporary copies. OUTPUT_DIRECTORY defaults to this experiment's results/.
"""
import copy
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

HERE=Path(__file__).resolve().parent
RESEARCH=HERE.parents[2]
CASES=HERE.parent/'review/reference-cases.json'
SHOP=RESEARCH/'experiments/explorer/models/shop'
PROTOCOL='6bed36ebfadfe8e2f7a9d2b4ad992a12cf294758'
CASE_SHA='9a5eba6f10c7536e99e13b177a467720cae221cc189ab03ae5e165d87f42e9eb'
assert hashlib.sha256(CASES.read_bytes()).hexdigest()==CASE_SHA,'Registered cases changed'
registered=json.loads(CASES.read_text())['E1']

def sha(value):return hashlib.sha256(value.encode('utf8')).hexdigest()
def stable(value):return json.dumps(value,ensure_ascii=False,sort_keys=True,indent=2)+'\n'
def command(name,args,root):
 p=subprocess.run(args,cwd=root,capture_output=True,text=True)
 (OUT/'raw').mkdir(exist_ok=True)
 (OUT/'raw'/f'{name}.json').write_text(stable({'command':args,'exit':p.returncode,'stdout':p.stdout,'stderr':p.stderr}))
 return p

def bridge(name,root,mode):
 p=command(name,['node',str(HERE/'core-bridge.mjs'),str(root),CORE,mode],root)
 if p.returncode:raise RuntimeError(p.stderr)
 return json.loads(p.stdout)

def markdown(entity):
 # A deliberately small Markdown indexing convention, not a new PDaC artifact.
 # Separators are exact; statement bytes, including terminal whitespace, survive.
 return (f"# {entity['id']}\n\nKind: {entity['kind']}\nStatus: {entity['status']}\n\n## Statement\n\n"+entity['statement']+
  '\n\n## Depends on\n'+''.join(f'- [{x}]({x}.md)\n' for x in entity['dependsOn'])+
  '\n## Governs\n'+''.join(f'- [{x}]({x}.md)\n' for x in entity['governs'])+
  '\n## External dependency bindings\n'+''.join(f"- {b['targetId']} {b['contentSha256']}\n" for b in entity['dependencyBindings'])+
  '\n## Product citations\n'+''.join(f'<!-- {c} -->\n' for c in entity['citationPayloads']))

def load_markdown(directory):
 records=[]
 for p in sorted(directory.glob('*.md')):
  raw=p.read_text();statement=raw.split('## Statement\n\n',1)[1].split('\n\n## Depends on\n',1)[0]
  sections={name:raw.split('## '+name+'\n',1)[1].split('\n## ',1)[0] for name in ['Depends on','Governs','External dependency bindings']}
  records.append({'id':raw.splitlines()[0][2:],'kind':re.search(r'^Kind: (.+)$',raw,re.M)[1],
   'status':re.search(r'^Status: (.+)$',raw,re.M)[1],'statement':statement,
   'dependsOn':re.findall(r'^- \[([^\]]+)\]',sections['Depends on'],re.M),
   'governs':re.findall(r'^- \[([^\]]+)\]',sections['Governs'],re.M),
   'dependencyBindings':[{'targetId':i,'contentSha256':h} for i,h in re.findall(r'^- (\S+) ([a-f0-9]{64})$',sections['External dependency bindings'],re.M)]})
 return records

def citation_freshness(citations):
 # Aggregate only; each citation's full classification remains owned by core.
 # Unknown future statuses and absence of evidence must never become current.
 statuses={c['status'] for c in citations}
 if not statuses:return 'unassessed'
 if statuses-{'unresolved','tampered','stale','current'}:return 'unknown'
 return next(s for s in ['unresolved','tampered','stale','current'] if s in statuses)

def assess(records,case,products,citations):
 by_id={e['id']:e for e in records};issues=[]
 for identity in sorted({e['id'] for e in records}):
  if sum(e['id']==identity for e in records)>1:issues.append({'entity':identity,'kind':'duplicate-entity-id'})
 for e in records:
  if e['kind'] not in ['assumption','decision'] or e['status'] not in ['active','challenged','retracted']:
   issues.append({'entity':e['id'],'kind':'invalid-kind-or-status'})
  for target in e['dependsOn']:
   if target not in by_id:issues.append({'entity':e['id'],'target':target,'kind':'invalid-supporting-entity-reference' if target in products else 'unresolved'})
  for target in e['governs']:
   if target not in products:issues.append({'entity':e['id'],'target':target,'kind':'unresolved-product-reference'})
 def closure(seeds,reverse=False):
  visited=set(seeds);pending=list(seeds)
  while pending:
   node=pending.pop()
   linked=[e['id'] for e in records if node in e['dependsOn']] if reverse else by_id.get(node,{}).get('dependsOn',[])
   for target in linked:
    if target in by_id and target not in visited:visited.add(target);pending.append(target)
  return visited
 cycle_members=[]
 for e in records:
  if any(e['id'] in closure([x]) for x in e['dependsOn'] if x in by_id):cycle_members.append(e['id'])
 issues.sort(key=lambda i:(i['kind'],i['entity'],i.get('target','')))
 integrity=next((x['kind'] for x in issues),'valid')
 external=[]
 for e in records:
  for b in e['dependencyBindings']:
   target=by_id.get(b['targetId'])
   external.append({'source':e['id'],'targetId':b['targetId'],'status':'unresolved' if target is None else 'current' if sha(target['statement'])==b['contentSha256'] else 'stale'})
 external.sort(key=lambda b:(b['source'],b['targetId'],b['status']))
 freshness=citation_freshness(citations)
 result={'referenceIntegrity':integrity,'diagnostics':issues,'cycleMembers':sorted(cycle_members),
  'premiseStatuses':{k:v['status'] for k,v in sorted(by_id.items())},'premiseStatus':by_id.get('A-CALENDAR',{}).get('status'),
  'premiseStatusVisible':by_id.get('A-CALENDAR',{}).get('status'),'premiseTruth':'unassessed',
  'semanticCompleteness':'unassessed','semanticCorrespondence':'unassessed','citationStatus':freshness,'productCitationFreshness':freshness,
  'externalDependencyBindings':external,'externalPremiseBinding':'stale' if any(b['status']=='stale' for b in external) else 'unresolved' if any(b['status']=='unresolved' for b in external) else 'current',
  'proofOfSemanticImpact':False,'proofOfSufficientContext':False,'automaticProductInvalidation':False,
  'automaticDeletionOrAcceptance':False,'automaticPolicyOrPremiseRewrite':False,'automaticAcceptance':False,'automaticProductRewrite':False,
  'cycleIsNormativelyInvalid':False,'terminates':True,'duplicates':False}
 if case['operation']=='review':
  seeds=set(case['seeds']);all_ids=closure(seeds,True);dependent=all_ids-seeds
  result.update({'seedEntityIds':sorted(seeds),'dependentEntityIds':sorted(dependent),
   'governedProductIds':sorted({p for i in all_ids if i in by_id for p in by_id[i]['governs']}),
   'unrelatedEntityIds':sorted(set(by_id)-all_ids)})
 if case['operation']=='context':result['contextEntityIds']=sorted(closure([case['target']]))
 return result

def prepare_entities(case,catalog):
 base=copy.deepcopy(registered['baseEntities']);original={e['id']:copy.deepcopy(e) for e in base}
 for key,value in case.get('replaceFields',{}).items():
  identity,field=key.split('.',1);next(e for e in base if e['id']==identity)[field]=copy.deepcopy(value)
 for e in base:
  e['dependencyBindings']=[{'targetId':i,'contentSha256':sha(next((x['statement'] for x in base if x['id']==i),'UNRESOLVED'))} for i in e['dependsOn']]
  event=case.get('externalRevisionEvent')
  if event and e['id'] in event['priorContentBindingRetainedBy']:
   for b in e['dependencyBindings']:
    if b['targetId']==event['entityId']:b['contentSha256']=sha(original[event['entityId']]['statement'])
  e['productCitations']=[{'id':i,'digest':catalog[i]['digest']} for i in e['governs']]
  e['citationPayloads']=[catalog[i]['citation'] for i in e['governs']]
 return base

def run(cli_entry,core_entry,output_directory=None):
 global CLI,CORE,OUT
 CLI,CORE=str(Path(cli_entry).resolve()),str(Path(core_entry).resolve())
 OUT=Path(output_directory).resolve() if output_directory else HERE/'results'
 OUT.mkdir(parents=True,exist_ok=True)
 rows=[];tools={}
 with tempfile.TemporaryDirectory(prefix='pdac-e1-') as temporary:
  root=Path(temporary)/'source';shutil.copytree(SHOP,root)
  initial=bridge('00-initial-core-catalog',root,'catalog')
  supplied=json.loads((SHOP/'.product/generated/product-graph.json').read_text())
  assert initial['graph']==supplied,'Frozen Shop graph does not match canonical source'
  catalog={e['id']:e for e in initial['catalog']}
  for case in registered['cases']:
   name=case['id'];trial=Path(temporary)/name;shutil.copytree(SHOP,trial)
   entities=prepare_entities(case,catalog);support=trial/'supporting';support.mkdir()
   for e in entities:(support/(e['id']+'.md')).write_text(markdown(e))
   typed={'format':'research/e1-assumptions/v1','canonicalProductDefinition':False,'entities':entities}
   (trial/'typed.json').write_text(stable(typed))
   input_dir=OUT/'inputs'/name;input_dir.mkdir(parents=True,exist_ok=True)
   shutil.copytree(support,input_dir/'supporting',dirs_exist_ok=True);shutil.copy2(trial/'typed.json',input_dir/'typed.json')
   mutation=case.get('mutateProductText')
   if mutation:
    p=trial/catalog[mutation['id']]['path'];before=p.read_text();after=before.replace(*mutation['replace']);assert before!=after;p.write_text(after)
   core=bridge(name+'-core',trial,'assess')
   ctx=command(name+'-context',['node',CLI,'context','BR-REFUND-001','UC-REQUEST-REFUND','QR-REFUND-AUDIT','--depth','2','--format','json'],trial)
   cite=command(name+'-citations',['node',CLI,'citations','verify','supporting','--format','json'],trial)
   assert ctx.returncode==0,(name,ctx.stderr)
   assert core['markdownCitations']==core['typedCitations'] and not core['markdownCitationParseDiagnostics']
   a1=load_markdown(support);a2=json.loads((trial/'typed.json').read_text())['entities']
   common=('id','kind','status','statement','dependsOn','governs','dependencyBindings')
   normalized=lambda arm:sorted([{k:e[k] for k in common} for e in arm],key=lambda e:e['id'])
   assert normalized(a1)==normalized(a2),'Representation facts differ'
   result1=assess(a1,case,set(catalog),core['markdownCitations']);result2=assess(a2,case,set(catalog),core['typedCitations'])
   assert result1==result2,'Cited Markdown index and typed candidate disagree'
   for records,source_cites in [(load_markdown(support),core['markdownCitations']),(json.loads((trial/'typed.json').read_text())['entities'],core['typedCitations'])]:
    assert assess(records,case,set(catalog),source_cites)==result1,'Nondeterministic output'
   checks={};oracle_only={}
   for key,expected in case['expected'].items():
    if key in ['knownOmittedReviewCandidate','knownPurposeMismatch','note']:oracle_only[key]=expected
    else:checks[key]={'expected':expected,'observed':result1.get(key),'pass':result1.get(key)==expected}
   row={'id':name,'arm0':{'contextExit':ctx.returncode,'citationExit':cite.returncode,
    'available':['requested canonical bodies','bounded structural related IDs and citations','supporting Markdown statements/status/links','actual per-citation freshness'],
    'exactExternalDependencyQuery':'unsupported-by-current-API; not scored as incorrect','supportingDocuments':len(entities),
    'citationResults':core['markdownCitations'],'premiseTruth':'unassessed'},
    'arm1MarkdownIndex':result1,'arm2ExternalTypedIndex':result2,'registeredChecks':checks,
    'oracleOnlyAnnotations':oracle_only,'parity':result1==result2,'pass':all(c['pass'] for c in checks.values())}
   rows.append(row)
  tools['node']=subprocess.check_output(['node','--version'],text=True).strip()
  tools['python']=sys.version.split()[0]
  tools['cli']=subprocess.check_output(['node',CLI,'--version'],text=True).strip()
 semantic={'protocolCommit':PROTOCOL,'caseSha256':CASE_SHA,'rows':rows}
 output={'researchOnly':True,**semantic,'semanticSha256':sha(stable(semantic)),'tools':tools,
  'declaredFactsEqual':True,'sharedQueryAndValidationFunctions':True,
  'passedCases':sum(row['pass'] for row in rows),'caseCount':len(rows),
  'mechanicalObservations':{'entityDefinitionsPerArm':4,'baseDependencyDeclarations':2,'baseGovernedProductDeclarations':3,
   'onePremiseStatementRevision':{'markdownAuthoredFilesChanged':1,'typedAuthoredFilesChanged':1,'logicalStatementEditsBothArms':1,'retainedPriorBindingBecomesStaleBothArms':True},
   'baseline1AddedMechanisms':['small Markdown indexing convention','dependency/revision index and closure/validation functions'],
   'candidateAddedMechanisms':['external assumption/decision records','dependency/revision index using the same functions'],
   'addedNormativeKinds':0,'observedHumanProductivity':'unmeasured'},
  'limits':['Case parity is expected with identical facts/shared queries; not general architectural equivalence or human value.',
   'Current API unsupported exact query is not an incorrect answer; supporting documents still contain the facts.',
   'Only declared review/context sets; omitted and wrong-but-fresh links remain semantically unassessed.',
   'Selected external statuses and generic decision chains are not native AEL or PDaC contracts.',
   'Direct JSON citation API input is not a new normative citation carrier.']}
 (OUT/'results.json').write_text(stable(output));print(stable({'passedCases':output['passedCases'],'caseCount':len(rows),'semanticSha256':output['semanticSha256'],'failures':[r['id'] for r in rows if not r['pass']]}))
 return 0 if all(row['pass'] for row in rows) else 1
if __name__=='__main__':
 if len(sys.argv) not in [3,4]:raise SystemExit(__doc__)
 raise SystemExit(run(*sys.argv[1:]))
