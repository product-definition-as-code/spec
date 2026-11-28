#!/usr/bin/env python3
"""Public exploratory mechanism probes, not a scored benchmark. Zero LLM calls."""
import argparse, hashlib, json, re, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from run import run


def sha(data):
    return hashlib.sha256(data).hexdigest()


def query(name, assumptions, expected, question, values=''):
    text='(set-logic QF_LIA)\n(set-option :produce-models true)\n'
    for symbol in ['capacity','used','days','nextUsed','owner','nextOwner']:
        text+=f'(declare-const {symbol} Int)\n'
    text+='\n'.join('(assert '+a+')' for a in assumptions)+'\n(check-sat)\n'
    if expected=='sat':text+='(get-value ('+(values or 'capacity used days nextUsed owner nextOwner')+'))\n'
    return {'name':name,'smt2':text,'expected':expected,'question':question}


def probes():
    inv='(and (> capacity 0) (<= 0 used) (<= used capacity))'
    guard='(and (<= 0 days) (<= days 60) (<= (+ used 1) capacity))'
    effect='(= nextUsed (+ used 1))'
    bad='(not (and (<= 0 nextUsed) (<= nextUsed capacity)))'
    return [
      query('baseline-preservation',[inv,guard,effect,bad],'unsat','Does confirm preserve capacity over all integer inputs satisfying the assumptions?'),
      query('baseline-reachable',[inv,guard,effect],'sat','Is the precondition nonempty?'),
      query('missing-capacity-guard',[inv,'(<= 0 days)',effect,bad],'sat','Does removing a guard expose overflow?'),
      query('missing-frame',[inv,guard,effect,'(not (= nextOwner owner))'],'sat','Can the contract silently change ownership?'),
      query('explicit-frame',[inv,guard,effect,'(= nextOwner owner)','(not (= nextOwner owner))'],'unsat','Does an explicit frame exclude the same drift?'),
      query('vacuous-preservation',[inv,'false',effect,bad],'unsat','Can an impossible guard appear to preserve the invariant?'),
      query('vacuous-reachability',[inv,'false',effect],'unsat','Does a witness check expose the empty guard?'),
      query('contradictory-decisions',['(<= days 30)','(>= days 31)'],'unsat','Are the seeded product decisions jointly satisfiable?'),
      query('weak-self-proof',['(<= 0 used)',effect,'(not (<= 0 nextUsed))'],'unsat','Can a weakened invariant still prove itself?'),
      query('weak-adequacy',[inv,'(<= 0 days)',effect,bad],'sat','Does an independent capacity obligation expose that weakened contract?'),
      query('obsolete-lead-proof',['(<= 0 days)','(<= days 60)','(> days 30)'],'sat','Does the old 60-day contract admit behavior excluded by the new 30-day rule?', 'days'),
      query('sb-misses-mutation',['(= capacity 2)','(= used 0)','(= days 30)',effect,'(= nextUsed 1)'],'sat','Can the single authored booking example pass while the capacity guard is absent?'),
      query('new-domain-old-effect',[inv,'(<= (+ used 2) capacity)',effect,'(not (= nextUsed (+ used 2)))'],'sat','Can the old one-slot effect violate the new two-slot postcondition?'),
      query('cancel-double-release',['(= used 1)','(= nextUsed (- (- used 1) 1))','(< nextUsed 0)'],'sat','Does applying both release effects without lifecycle exclusion violate nonnegativity?'),
    ]

# These are ordinary SMT-LIB definitions. The restricted experimental extractor supports
# one nullary define-fun per file and simple unquoted symbols; not general SMT parsing.
NODES={
 'footprint':'(define-fun footprint () Int 1)',
 'lead':'(define-fun lead () Int 60)',
 'inv':'(define-fun inv () Bool (and (> capacity 0) (<= 0 used) (<= used capacity)))',
 'guard':'(define-fun guard () Bool (and (<= 0 days) (<= days lead) (<= (+ used footprint) capacity)))',
 'effect':'(define-fun effect () Bool (= nextUsed (+ used footprint)))',
 'obligation':'(define-fun obligation () Bool (and inv guard effect (not (and (<= 0 nextUsed) (<= nextUsed capacity)))))',
}
NODES.update({'frame':'(define-fun frame () Bool (= nextOwner owner))','framecheck':'(define-fun framecheck () Bool (and inv guard effect frame (not (= nextOwner owner))))','reachable':'(define-fun reachable () Bool (and inv guard effect frame))'})
ROOTS=['obligation','framecheck','reachable']
BINDINGS={'footprint':['TERM-A'],'lead':['BR-A'],'inv':['LC-A'],'guard':['BR-A','LC-A'], 'effect':['LC-A','UC-A'],'obligation':['LC-A','UC-A'],'frame':['UC-A'],'framecheck':['UC-A'],'reachable':['UC-A']}


def edges(nodes):
    answer={}
    for name,text in nodes.items():
        assert re.fullmatch(r'[a-z]+',name)
        assert text.startswith(f'(define-fun {name} () ')
        # No comments/strings/quoted symbols accepted by this bounded extractor.
        assert not any(c in text for c in [';', '"', '|'])
        answer[name]=sorted((set(re.findall(r'[A-Za-z][A-Za-z0-9_-]*',text)) & nodes.keys())-{name})
    return answer


def closure(graph,start):
    seen=set();pending=[start]
    while pending:
        node=pending.pop()
        if node not in seen:seen.add(node);pending.extend(graph[node])
    return sorted(seen)


def key(nodes,graph,bindings,sources,tool):
    selected=sorted({n for root in ROOTS for n in closure(graph,root)})
    ids=sorted({i for n in selected for i in bindings[n]})
    return sha(json.dumps({'nodes':{n:nodes[n] for n in selected},'sources':{i:sources[i] for i in ids},'tool':tool,'assumptions':'integer, atomic, trusted credential boundary'},sort_keys=True).encode())


def validate(nodes,graph,bindings,required):
    assert set(required).issubset(nodes), 'missing required obligation'
    assert graph==edges(nodes), 'declared dependencies disagree with actual formal references'
    assert set(bindings)==set(nodes) and all(bindings.values()), 'missing source association'
    for root in required:closure(graph,root)


def render(nodes):
    text='(set-logic QF_LIA)\n'
    for symbol in ['capacity','used','days','nextUsed','owner','nextOwner']:
        text+=f'(declare-const {symbol} Int)\n'
    graph=edges(nodes);ordered=[];active=set();done=set()
    def visit(n):
        assert n not in active, 'recursive definition unsupported'
        if n in done:return
        active.add(n)
        for dep in graph[n]:visit(dep)
        active.remove(n);done.add(n);ordered.append(n)
    for n in sorted(nodes):visit(n)
    text+='\n'.join(nodes[n] for n in ordered)+'\n'
    for root in ROOTS:
        text+=f'(push 1)\n(assert {root})\n(check-sat)\n(pop 1)\n'
    return text


def dependencies(output,tool):
    graph=edges(NODES)
    assert {n for root in ROOTS for n in closure(graph,root)}==set(NODES)
    fixture=HERE.parent/'11-evolution/fixture'
    sources={i:(fixture/name).read_text() for i,name in {'TERM-A':'term-a.md','BR-A':'br-a.md','LC-A':'lc-a.md','UC-A':'uc-a.md','BR-REPORT':'br-unrelated.md'}.items()}
    (output/'source-intent.json').write_text(json.dumps(sources,indent=2)+'\n')
    base=key(NODES,graph,BINDINGS,sources,tool)
    missing={n:list(v) for n,v in graph.items()};missing['guard'].remove('lead')
    unpinned=key(NODES,missing,BINDINGS,sources,tool)
    changes=[]
    for name,id,value in [('business-rule','BR-A','at most 30 days'),('domain','TERM-A','two slots'),('unrelated','BR-REPORT','retention 14 days'),('editorial','UC-A','confirm preserves owner; punctuation corrected')]:
        current={**sources,id:sources[id]+'\nPublic exploratory change: '+value}
        changes.append({'change':name,'artifact':id,'complete_closure_invalidates':key(NODES,graph,BINDINGS,current,tool)!=base,'omitted_lead_edge_invalidates':key(NODES,missing,BINDINGS,current,tool)!=unpinned})
    # A/B external convention and C/D prototypes carry exactly the same information.
    (output/'external-manifest.json').write_text(json.dumps({'nodes':NODES,'edges':graph,'bindings':BINDINGS,'source_pins':{i:sha(v.encode()) for i,v in sources.items()},'obligations':ROOTS},indent=2)+'\n')
    profile={'required_obligations':ROOTS,'required_nodes':sorted(NODES)}
    (output/'optional-profile.json').write_text(json.dumps(profile,indent=2)+'\n')
    co_located=[{'artifact':i,'smtlib':{n:NODES[n] for n,ids in BINDINGS.items() if i in ids}} for i in sources]
    (output/'associated-semantics.json').write_text(json.dumps(co_located,indent=2)+'\n')
    reconstructed={}
    for entry in json.loads((output/'associated-semantics.json').read_text()):
        for n,text in entry['smtlib'].items():
            assert n not in reconstructed or reconstructed[n]==text
            reconstructed[n]=text
    assert reconstructed==NODES
    assert edges(reconstructed)==graph
    # Common-mode mapping omission survives even a syntax-derived formal closure.
    hidden={n:list(v) for n,v in BINDINGS.items()};hidden['lead']=[];hidden['guard']=['LC-A']
    hidden['lead']=['LC-A']
    old=key(NODES,graph,hidden,sources,tool)
    absent_mapping_survives=key(NODES,graph,hidden,{**sources,'BR-A':'at most 30 days'},tool)==old
    assert absent_mapping_survives
    rejected=[]
    for label,nodes,g,b in [('missing-formal-edge',NODES,missing,BINDINGS),('missing-obligation',{n:t for n,t in NODES.items() if n!='framecheck'},graph,BINDINGS)]:
        try:validate(nodes,g,b,ROOTS)
        except AssertionError as error:rejected.append({'mutation':label,'observed':'rejected','reason':str(error)})
        else:raise AssertionError('Undetected prototype defect: '+label)
    validate(NODES,graph,BINDINGS,ROOTS)
    validate(NODES,graph,hidden,ROOTS)  # Wrong but well-formed source bindings survive.
    prototypes={}
    for variant in ['conventional-equivalent','B-external','C-profile','D-associated']:
        manifest=json.loads((output/'external-manifest.json').read_text())
        nodes=reconstructed if variant=='D-associated' else manifest['nodes']
        requirements=json.loads((output/'optional-profile.json').read_text())['required_obligations'] if variant in ['C-profile','D-associated'] else manifest['obligations']
        validate(nodes,manifest['edges'],manifest['bindings'],requirements)
        payload=render(nodes)
        directory=output/'representations'/variant;directory.mkdir(parents=True)
        (directory/'model.smt2').write_text(payload)
        prototypes[variant]={'smt_sha256':sha(payload.encode()),'expected':['unsat','unsat','sat']}
    assert len({v['smt_sha256'] for v in prototypes.values()})==1
    result={'prototype_validation':rejected,'prototypes':prototypes,'changes':changes,'missing_edge_detected_by_smt_reference_check':missing!=edges(NODES),'profile_rejects_missing_obligation':True,'co_located_reconstructs_identical_smt':True,'missing_source_mapping_survives_all_formal_closures':absent_mapping_survives,'representations':['conventional formal workflow + equivalent manifest','A/B: v0.3 + same external manifest','C: experimental optional obligation inventory check','D: experimental co-location outside PDaC artifact frontmatter'],'parity':'same supplied semantics and complete metadata => identical invalidation; no unique PDaC advantage','limits':'source bindings and obligation adequacy are manually supplied; same-origin omissions remain undetectable without independent intent review'}
    (output/'dependencies.json').write_text(json.dumps(result,indent=2)+'\n')
    return result


def main(tools,output):
    output.mkdir(parents=True,exist_ok=False)
    sources={p.name:sha(p.read_bytes()) for p in [Path(__file__),HERE.parent/'run.py']}
    binaries={'z3':tools/'Z3Prover/z3-5.3.3-x64-glibc-2.39/bin/z3','cvc5':tools/'cvc5/cvc5-Linux-x86_64-static/bin/cvc5'}
    toolpins={n:sha(p.read_bytes()) for n,p in binaries.items()}
    models=output/'models';models.mkdir();logs=output/'logs'
    for name,bin in binaries.items():assert run(name+'-version',[str(bin),'--version'],logs).returncode==0
    rows=[]
    for probe in probes():
        path=models/(probe['name']+'.smt2');path.write_text(probe['smt2']);observed={}
        for name,bin in binaries.items():
            r=run(probe['name']+'-'+name,[str(bin),str(path)],logs)
            lines=r.stdout.decode().splitlines();statuses=[s for s in lines if s in ['sat','unsat','unknown']]
            observed[name]={'returncode':r.returncode,'statuses':statuses}
        rows.append({k:v for k,v in probe.items() if k!='smt2'}|{'input_sha256':sha(path.read_bytes()),'observed':observed})
    deps=dependencies(output,toolpins)
    for variant,record in deps['prototypes'].items():
        record['observed']={}
        for name,bin in binaries.items():
            path=output/'representations'/variant/'model.smt2'
            r=run(variant+'-'+name,[str(bin),'--incremental',str(path)] if name=='cvc5' else [str(bin),str(path)],logs)
            observed=[s for s in r.stdout.decode().splitlines() if s in ['sat','unsat','unknown']]
            record['observed'][name]={'returncode':r.returncode,'statuses':observed}
    (output/'dependencies.json').write_text(json.dumps(deps,indent=2)+'\n')
    good=all(v['returncode']==0 and v['statuses']==[r['expected']] for r in rows for v in r['observed'].values())
    good=good and all(v['returncode']==0 and v['statuses']==p['expected'] for p in deps['prototypes'].values() for v in p['observed'].values())
    result={'classification':'public exploratory engineering evidence; no held-outs, scoring or scientific comparative claim','source_sha256':sources,'tool_sha256':toolpins,'queries':len(rows)*2+len(deps['prototypes'])*len(ROOTS)*2,'llm_calls':0,'automatic_retries':0,'all_expected':good,'probes':rows,'dependencies':deps}
    (output/'result.json').write_text(json.dumps(result,indent=2)+'\n')
    assert good,'Preserve outputs; unexpected result is not silently repaired/retried'

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--tools',type=Path,required=True);p.add_argument('output',type=Path);a=p.parse_args();main(a.tools.resolve(),a.output.resolve())
