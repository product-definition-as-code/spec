// Actual current core result, fed to the E1 aggregate in a separate Python probe.
import fs from 'node:fs/promises';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
const core=await import(pathToFileURL('/tmp/ael-tooling-core/node_modules/@prodshape/core/dist/index.js'));
const root=path.resolve('docs/research/ael/experiments/explorer/models/shop');
const repo=await core.openRepository(root),baseline=await core.validateBaseline(repo);
const target=baseline.artifacts.find(a=>a.id==='BR-REFUND-001');
const citation={id:target.id,digest:target.digest,source:'reviewer-supplied-marker.md',line:1,form:'marker-block',embeddedText:'A deliberately altered projected refund rule.'};
const verified=core.verifyCitations([citation],baseline.artifacts).map(r=>({id:r.citation.id,status:r.status,diagnostics:r.diagnostics.map(d=>d.code)}));
await fs.writeFile(process.argv[2],JSON.stringify({input:citation,verified},null,2)+'\n');
console.log(JSON.stringify(verified));
