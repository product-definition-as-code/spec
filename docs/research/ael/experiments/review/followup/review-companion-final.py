"""Independent checks against a separately replayed disposable companion workspace."""
import pathlib,json,subprocess,shutil,tempfile
HERE=pathlib.Path(__file__).resolve().parent
EXPERIMENTS=HERE.parent.parent
replayed=pathlib.Path('/tmp/ael-companion-independent-final-20261211')
summary=json.loads((replayed/'results.json').read_text());workspace=pathlib.Path(summary['workspace']);shop=workspace/'shop';ael=workspace/'ael'
cli=['node',str(EXPERIMENTS/'companion/check.mjs'),str(shop),'/tmp/ael-tooling-core/node_modules/@prodshape/core/dist/index.js',str(ael),'/home/juan/.codex/worktrees/ael-research/tools/native/package/bin/ael']
manifest=json.loads((replayed/'wrong-clock-origin-manifest.json').read_text());plain=shop/'docs/research/companion.md'
cases=[]
def run(name,data,expected):
 with tempfile.TemporaryDirectory(prefix='companion-check-review-') as td:
  path=pathlib.Path(td)/'manifest.json';path.write_text(json.dumps(data));p=subprocess.run(cli+[str(path),str(plain)],capture_output=True,text=True)
  assert p.returncode==expected,(name,p.returncode,p.stdout,p.stderr)
  cases.append({'name':name,'exit':p.returncode,'stdout':p.stdout,'stderr':p.stderr})
  return json.loads(p.stdout) if p.stdout else None
forged=json.loads(json.dumps(manifest));forged['pdac']['sourceRepository']='https://example.invalid/forged-origin';forged['pdac']['sourceRevision']='0'*40
r=run('forged-upstream-origin-remains-unverified-claim',forged,0);assert r['mechanicallyConsistent'] and r['originClaimsAuthenticated'] is False
empty=json.loads(json.dumps(manifest));empty['bindings']=[];run('empty-binding-refused',empty,2)
graph=shop/'.product/generated/product-graph.json';old=graph.read_bytes()
try:
 changed=json.loads(old);changed['edges'][0]['kind']='forged-relationship';graph.write_text(json.dumps(changed));run('tampered-generated-edge-refused',manifest,2)
finally:graph.write_bytes(old)
run('after-restoring-generated-graph',manifest,0)
shutil.copytree(replayed,HERE/'companion-replay-final',dirs_exist_ok=True)
(HERE/'companion-adverse-final.json').write_text(json.dumps({'independentReplay':summary,'cases':cases},indent=2)+'\n')
print(json.dumps({'replayCommands':summary['commandRecords'],'replayCases':len(summary['cases']),'adverse':[{k:c[k] for k in ('name','exit')} for c in cases]},indent=2))
