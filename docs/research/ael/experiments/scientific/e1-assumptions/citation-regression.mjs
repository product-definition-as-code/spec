// Post-registration adapter regression: native core owns each citation status.
import fs from 'node:fs/promises';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
const [root,coreEntry]=process.argv.slice(2);
const core=await import(pathToFileURL(path.resolve(coreEntry)).href);
const repo=await core.openRepository(root),baseline=await core.validateBaseline(repo);
if(core.blockingDiagnostics([...repo.configDiagnostics,...baseline.diagnostics],repo.config.validation['warnings-as-errors']).length)throw new Error('Invalid baseline');
const target=baseline.artifacts.find(a=>a.id==='BR-REFUND-001');
const citation={id:target.id,digest:target.digest,source:'research-regression.md',line:1,form:'inline'};
const inputs={current:citation,stale:{...citation,digest:'sha256:'+'0'.repeat(64)},
 tampered:{...citation,form:'marker-block',embeddedText:'A deliberately altered projected refund rule.'},
 unresolved:{...citation,id:'BR-MISSING-RESEARCH'}};
const results=Object.fromEntries(Object.entries(inputs).map(([name,value])=>[name,core.verifyCitations([value],baseline.artifacts).map(r=>({id:r.citation.id,status:r.status,diagnostics:r.diagnostics.map(d=>d.code)}))]));
process.stdout.write(JSON.stringify({inputs,results},null,2)+'\n');
