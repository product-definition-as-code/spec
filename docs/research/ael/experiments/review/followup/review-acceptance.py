import pathlib,tempfile,shutil,sys,runpy,contextlib,io,json
root=pathlib.Path('/home/juan/.codex/worktrees/ael-research/spec/docs/research/ael/experiments')
with tempfile.TemporaryDirectory(prefix='ael-acceptance-review-') as td:
 p=pathlib.Path(td);dst=p/'acceptance-simulation';dst.mkdir();shutil.copy2(root/'acceptance-simulation/run.py',dst/'run.py');shutil.copytree(root/'explorer/models/shop',p/'explorer/models/shop')
 sys.argv=[str(dst/'run.py'),'/tmp/ael-explorer-tools/node_modules/@prodshape/cli/dist/bin.js']
 with contextlib.redirect_stdout(io.StringIO()):mod=runpy.run_path(str(dst/'run.py'))
 receipt={'independentReplay':json.loads((dst/'results.json').read_text()),'adverseCases':[]}
 candidate=p/'probe';shutil.copytree(p/'explorer/models/shop/docs/product/model',candidate/'docs/product/model');(candidate/'.product').mkdir();shutil.copy2(p/'explorer/models/shop/.product/config.yaml',candidate/'.product/config.yaml')
 fp=mod['fingerprint'];validation=mod['validate'](candidate);principal={'id':'simulated-owner','authenticated':True};review={'base':'state0','candidate':fp(candidate)}
 state=mod['Simulator']('state0',fp(candidate));first=state.accept('same-id',review,candidate,validation,principal)
 reviewed_before=dict(review);review['candidate']='sha256:changed-after-accept';replay=state.accept('same-id',review,candidate,validation,principal)
 receipt['adverseCases'].append({'name':'mutable-review-payload-alias','before':reviewed_before,'after':dict(review),'outcome':replay['outcome'],'storedPayload':state.receipts['same-id']['payload'],'returnedReceipt':replay.get('receipt')})
 review={'base':'state0','candidate':fp(candidate)};state=mod['Simulator']('state0',fp(candidate));first=state.accept('same-id',review,candidate,validation,principal);original_candidate=first['receipt']['candidate'];first['receipt']['candidate']='sha256:forged-client-mutation';replay=state.accept('same-id',review,candidate,validation,principal)
 receipt['adverseCases'].append({'name':'mutable-returned-receipt-alias','actualDefinition':state.definition,'originalReceiptCandidate':original_candidate,'replayedReceipt':replay.get('receipt')})
 (root/'review/followup/acceptance-before.json').write_text(json.dumps(receipt,indent=2)+'\n')
 print(json.dumps({'replayCases':len(receipt['independentReplay']['cases']),'adverse':receipt['adverseCases']},indent=2))
