// Research bridge to published ProductShape; no product/citation parser is reimplemented.
import fs from 'node:fs/promises';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
const [root,coreEntry,mode='assess']=process.argv.slice(2);
const core=await import(pathToFileURL(path.resolve(coreEntry)).href);
const repo=await core.openRepository(root);
const baseline=await core.validateBaseline(repo);
const diagnostics=[...repo.configDiagnostics,...baseline.diagnostics];
if(core.blockingDiagnostics(diagnostics,repo.config.validation['warnings-as-errors']).length)throw new Error(JSON.stringify(diagnostics));
const catalog=baseline.artifacts.map(a=>({id:a.id,path:a.file,digest:a.digest,body:a.body,
 citation:core.emitCitation({id:a.id,digest:a.digest,form:'payload'})}));
if(mode==='catalog')process.stdout.write(core.stableJson({catalog,graph:core.buildGraphJson(baseline.graph)}));
else{
 const parsed=await core.scanCitations(path.join(root,'supporting'),root);
 const typed=JSON.parse(await fs.readFile(path.join(root,'typed.json'),'utf8'));
 // Direct research API records, not a new normative JSON citation carrier.
 const records=typed.entities.flatMap(e=>e.productCitations.map((c,i)=>({...c,source:'typed.json',line:i+1,form:'inline'})));
 const simplify=results=>results.map(r=>({id:r.citation.id,status:r.status,diagnostics:r.diagnostics.map(d=>d.code)})).sort((a,b)=>a.id.localeCompare(b.id)||a.status.localeCompare(b.status));
 process.stdout.write(core.stableJson({canonicalDiagnostics:diagnostics,markdownCitationParseDiagnostics:parsed.diagnostics,
  markdownCitations:simplify(core.verifyCitations(parsed.records,baseline.artifacts)),typedCitations:simplify(core.verifyCitations(records,baseline.artifacts)),
  graphNodeCount:baseline.graph.nodes.length}));
}
