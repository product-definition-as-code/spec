"""Supplementary release smoke: exact qualified AEL0.2.0, disposable fixture only."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

here=Path(__file__).resolve().parent
binary=Path(sys.argv[1]).resolve()
provenance=json.loads((here/'provenance.json').read_text())
assert hashlib.sha256(binary.read_bytes()).hexdigest()==provenance['binarySha256']
root=Path(tempfile.mkdtemp(prefix='ael-020-assumption-'))
shutil.copytree(here.parents[1]/'ael-cli/fixture',root,dirs_exist_ok=True)
records=[]
def run(label,args,expected=0):
 p=subprocess.run(args,cwd=root,capture_output=True,text=True,timeout=60)
 records.append({'label':label,'command':[str(x) for x in args],'exit':p.returncode,'expected':expected,'stdout':p.stdout,'stderr':p.stderr})
 (here/'results.json').write_text(json.dumps({'postRegistration':True,'fixtureRoot':str(root),'records':records},indent=2)+'\n')
 assert p.returncode==expected,(label,p.stdout,p.stderr)
 return p
def ael(label,*args,expected=0):return run(label,[str(binary),'--no-daemon','--root',str(root),*args],expected)
run('git-init',['git','init','-q'])
run('git-identity-name',['git','config','user.name','Isolated AEL research'])
run('git-identity-email',['git','config','user.email','research@example.invalid'])
ael('init','init','--name','assumption_refresh','--ignore','tests/**')
source=root/'.ael/system.k'
base=source.read_text().replace('governs = [ref.component("core")]','governs = [ref.component("core")]\n    assumes = [ref.assumption("stable_runtime")]')+'''
ael.Assumption("stable_runtime") {
    title = "Stable execution environment"
    statement = "The deployment runtime preserves the selected arithmetic semantics."
    if_broken = "The declared answer invariant can no longer be trusted across runtime upgrades."
    status = "active"
}
'''
source.write_text(base)
ael('lock','lock')
run('git-add',['git','add','.'])
run('git-commit',['git','commit','-q','-m','Qualified assumptions fixture'])
ael('active-check','check','--strict','--json')
ael('decision-inspect','inspect','decision.core_independent','--json')
source.write_text(base.replace('status = "active"','status = "challenged"'))
challenged=ael('challenged-check','check','--yes','--strict','--json',expected=1)
assert 'lint/challenged-assumption' in challenged.stdout
source.write_text(base.replace('status = "active"','status = "retracted"'))
invalid=ael('external-status-is-not-native','check','--yes','--strict','--json',expected=1)
assert 'model/schema' in invalid.stdout
print(json.dumps({'records':len(records),'expectedExitsObserved':True,'fixtureRoot':str(root)}))
