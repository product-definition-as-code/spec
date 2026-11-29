#!/usr/bin/env python3
"""Finite runtime correspondence checks of the generated, formally checked path."""
import argparse, importlib, json, sys
from pathlib import Path


def expected(cap,used,state,days,owner,op,footprint,lead):
    enabled=(state==0 and 0<=days<=lead and used+footprint<=cap) if op==0 else state==1
    if not enabled:return [False,used,state,owner]
    return [True,used+footprint if op==0 else used-footprint,1 if op==0 else 2 if op==1 else 3,owner]


def check(generated,semantics,output):
    sys.path.insert(0,str(generated));code=importlib.import_module('module_')
    source=Path(code.__file__).resolve();assert source.parent==generated.resolve()
    calls={'Current':0,'Step':0}
    def profile(frame,event,arg):
        if event=='call' and Path(frame.f_code.co_filename).resolve()==source and frame.f_code.co_name in calls:calls[frame.f_code.co_name]+=1
    f=semantics['footprint'];lead=semantics['lead_days'];rows=[]
    cases=[]
    for cap in [1,2,3,5,10**30]:
        for used in sorted({0,cap-1,cap}):
            for state in range(4):
                if state==1 and used<f:continue
                for days in sorted({-1,0,30,31,60,61,lead,lead+1}):
                    for op in range(3):cases.append([cap,used,state,days,7,op])
    sys.setprofile(profile)
    try:
        for args in cases:
            actual=list(code.default__.Current(*args));want=expected(*args,f,lead)
            rows.append({'input':args,'expected':want,'actual':actual,'match':actual==want})
        # Actual sequential path excludes a second release and preserves ownership.
        sequence=[];used=0;state=0
        cap=max(2,f)
        for op in [0,1,2,0]:
            actual=list(code.default__.Current(cap,used,state,0,7,op))
            want=expected(cap,used,state,0,7,op,f,lead)
            sequence.append({'input':[cap,used,state,0,7,op],'actual':actual,'expected':want,'match':actual==want})
            _,used,state,_=actual
    finally:sys.setprofile(None)
    assert calls=={'Current':len(cases)+4,'Step':len(cases)+4},calls
    result={'kind':'finite public runtime tests, not universal implementation proof','generated_module':str(source),'policy':semantics,'path_calls':calls,'case_count':len(cases)+4,'mismatches':sum(not r['match'] for r in rows+sequence),'cases':rows,'sequence':sequence}
    output.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:result[k] for k in ['case_count','mismatches','path_calls']}))
    return 1 if result['mismatches'] else 0

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('generated',type=Path);p.add_argument('semantics',type=Path);p.add_argument('output',type=Path);a=p.parse_args();raise SystemExit(check(a.generated.resolve(),json.loads(a.semantics.read_text()),a.output.resolve()))
