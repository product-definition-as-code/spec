// Disposable research projection: reuse the published compiler and refuse stale joins.
import fs from 'node:fs/promises';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
const coreEntry=process.env.PRODUCTSHAPE_CORE_ENTRY||'/tmp/ael-tooling-core/node_modules/@prodshape/core/dist/index.js';
const core=await import(pathToFileURL(coreEntry).href);
const here=path.dirname(new URL(import.meta.url).pathname);
const models={};
for(const name of ['shop','self','lifecycle']){
 const root=path.join(here,'models',name);
 const graph=JSON.parse(await fs.readFile(path.join(root,'.product/generated/product-graph.json'),'utf8'));
 const repo=await core.openRepository(root);
 const baseline=await core.validateBaseline(repo);
 const diagnostics=[...repo.configDiagnostics,...baseline.diagnostics];
 const blocking=core.blockingDiagnostics(diagnostics,repo.config.validation['warnings-as-errors']);
 if(blocking.length)throw new Error('Blocking model diagnostics: '+name+' '+JSON.stringify(blocking));
 if(JSON.stringify(core.buildGraphJson(baseline.graph))!==JSON.stringify(graph))throw new Error('Graph snapshot does not match the currently validated canonical model: '+name);
 const byId=new Map(baseline.artifacts.map(artifact=>[artifact.id,artifact]));
 const artifacts={};
 for(const n of graph.nodes){
  const artifact=byId.get(n.id);
  if(!artifact)throw new Error('Missing compiler artifact: '+n.id);
  const canonicalPath=path.resolve(root,n.path);
  if(!canonicalPath.startsWith(root+path.sep))throw new Error('Artifact path escapes model root: '+n.path);
  const bytes=await fs.readFile(canonicalPath);
  if(core.contentDigestBytes(bytes)!==n.digest)throw new Error('Source changed after validation: '+name+'/'+n.id);
  artifacts[n.id]={...n,frontmatter:artifact.frontmatter,body:artifact.body.trim(),raw:bytes.toString('utf8')};
 }
 models[name]={graph,artifacts,diagnostics,serializationVersion:repo.config.version};
}
const css=await fs.readFile(path.join(here,'prototype.css'),'utf8');
const js=await fs.readFile(path.join(here,'prototype.js'),'utf8');
const data=JSON.stringify(models).replaceAll('<','\\u003c');
const html=`<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Product Explorer · Semantic projection experiment</title><style>${css}</style><a class="skip" href="#content">Skip to content</a><header><strong>ProductShape</strong><span>Explorer research · disposable prototype</span><a id="baseline">Open released Explorer</a></header><main><aside><label for="model">Compiled model</label><select id="model"><option value="shop">Shop · product example</option><option value="self">ProductShape · self-model</option><option value="lifecycle">Lifecycle · conformance fixture</option></select><p id="counts"></p><label for="find">Find an artifact</label><input id="find" type="search" placeholder="Title or identifier"><nav aria-label="Artifacts" id="list"></nav></aside><article id="content" tabindex="-1"><p class="eyebrow">Task-oriented semantic projections</p><div id="heading"></div><nav class="views" aria-label="Projection"><button data-view="dossier">Understand</button><button data-view="lifecycle">Lifecycle</button><button data-view="review">Review a change</button></nav><div id="view"></div></article></main><footer>Research only. Model artifacts remain canonical. No file writes, API calls or external assets. Reachability is not semantic impact or evidence freshness.</footer><script>const MODELS=${data};${js}</script></html>`;
await fs.writeFile(path.join(here,'prototype.html'),html);
console.log(JSON.stringify({bytes:Buffer.byteLength(html),models:Object.fromEntries(Object.entries(models).map(([k,v])=>[k,{nodes:v.graph.nodes.length,edges:v.graph.edges.length}]))}));
