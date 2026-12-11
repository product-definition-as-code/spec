import pathlib,tempfile,shutil,sys,runpy,contextlib,io,json
root=pathlib.Path('/home/juan/.codex/worktrees/ael-research/spec/docs/research/ael/experiments')
with tempfile.TemporaryDirectory(prefix='ael-acceptance-assertion-') as td:
 p=pathlib.Path(td);dst=p/'acceptance-simulation';dst.mkdir();shutil.copy2(root/'acceptance-simulation/run.py',dst/'run.py');shutil.copytree(root/'explorer/models/shop',p/'explorer/models/shop');sys.argv=[str(dst/'run.py'),'/tmp/ael-explorer-tools/node_modules/@prodshape/cli/dist/bin.js']
 with contextlib.redirect_stdout(io.StringIO()):mod=runpy.run_path(str(dst/'run.py'))
 candidate=p/'probe';shutil.copytree(p/'explorer/models/shop/docs/product/model',candidate/'docs/product/model');(candidate/'.product').mkdir();shutil.copy2(p/'explorer/models/shop/.product/config.yaml',candidate/'.product/config.yaml')
 rule=candidate/'docs/product/model/business-rules/br-refund-001.md';rule.write_text(rule.read_text().replace('type: business-rule','type: unsupported-artifact'))
 observed=mod['validate'](candidate);assert observed['exit']!=0
 fp=mod['fingerprint'](candidate);state=mod['Simulator']('state0','old');result=state.accept('forged-input',{'base':'state0','candidate':fp},candidate,{'candidate':fp,'exit':0},{'id':'simulated-owner','authenticated':True});assert result['outcome']=='simulated-recorded'
 receipt={'name':'forged-validation-assertion-is-not-verified','actualCliValidation':observed,'forgedExit':0,'simulatedOutcome':result,'interpretation':'Expected trust-boundary negative, not an authenticated acceptance mechanism; runner-supplied result cannot be trusted as remote evidence.'}
 (root/'review/followup/acceptance-assertion-boundary.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps({'actualCliExit':observed['exit'],'forgedResultAccepted':result['outcome']}))
