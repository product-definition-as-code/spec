import {chromium} from '/tmp/ael-explorer-tools/node_modules/playwright/index.mjs';
import {readFile,writeFile} from 'node:fs/promises';
import assert from 'node:assert/strict';
import {dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
const root=dirname(fileURLToPath(import.meta.url));
const browser=await chromium.launch({executablePath:'/home/juan/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome',args:['--no-sandbox']});
const receipt={reviewer:'coordinator; did not author visual CSS',date:new Date().toISOString(),checks:[],errors:[],limits:['Chromium only; no human preference, full accessibility or screen reader qualification']};
for(const candidate of ['baseline','variant']) for(const width of [390,820,900,901,1024,1180,1440]) {
 const page=await browser.newPage({viewport:{width,height:1000},reducedMotion:'reduce'});
 page.on('pageerror',e=>receipt.errors.push(String(e)));
 await page.goto('file://'+root+'/'+candidate+'.html#/artifacts/UC-CHECKOUT?a=light');
 const d=await page.evaluate(()=>({documentWidth:document.documentElement.scrollWidth,header:[...document.querySelectorAll('header.site h1, header.site nav a, header.site .findbtn, header.site .lensbtn, header.site .seg button')].map(e=>{const r=e.getBoundingClientRect();return{text:e.textContent.trim(),left:r.left,right:r.right,width:r.width,height:r.height,display:getComputedStyle(e).display}}).filter(e=>e.width>0&&e.height>0)}));
 assert.equal(d.documentWidth,width,candidate+' document at '+width);
 for(const c of d.header)assert.ok(c.left>=0&&c.right<=width+0.1,candidate+' header '+c.text+' at '+width);
 receipt.checks.push({candidate,width,...d});
 await page.close();
}
const original=await readFile(root+'/baseline.html','utf8');const variant=await readFile(root+'/variant.html','utf8');const css=await readFile(root+'/visual.css','utf8');
assert.equal(variant.replace('<style id="experimental-visual-cleanup">\n'+css+'</style>\n',''),original);
receipt.onlyAppendedCssIndependentlyConfirmed=true;assert.deepEqual(receipt.errors,[]);
await writeFile(root+'/independent-review-receipt.json',JSON.stringify(receipt,null,2)+'\n');
await browser.close();console.log(JSON.stringify({checks:receipt.checks.length,onlyAppendedCss:true,errors:receipt.errors}));
