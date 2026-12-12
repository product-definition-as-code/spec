// Post-registration reviewer probes. Run only against recorded implementation hashes.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {fileURLToPath,pathToFileURL} from 'node:url';
const here=path.dirname(fileURLToPath(import.meta.url)),impl=path.join(here,'../e2-metamodel');
const descriptor=await import(pathToFileURL(path.join(impl,'descriptor.mjs')));
const ordinary=await import(pathToFileURL(path.join(impl,'ordinary.mjs')));
const config=JSON.parse(fs.readFileSync(path.join(impl,'ordinary-config.json'))),model=JSON.parse(fs.readFileSync(path.join(impl,'descriptor.json')));
const cases=JSON.parse(fs.readFileSync(path.join(here,'adversarial-cases.json'))).E2;
const output=process.argv[2];if(!output)throw Error('Usage: node adversarial-e2.mjs OUTPUT_JSON');
const rows=[];
for(const c of cases.filter(c=>c.event)){
 const a=ordinary.evaluate(config,c.event),b=descriptor.evaluate(model,c.event),same=JSON.stringify(a)===JSON.stringify(b);
 const statusPass=c.expected.status?a.verdict===c.expected.status:!c.expected.mustNotReturnEligible||a.verdict!=='eligible';
 const daysPass=c.expected.utcCalendarDayDifference===undefined||a.utcCalendarDayDifference===c.expected.utcCalendarDayDifference;
 rows.push({id:c.id,input:c.event,expected:c.expected,ordinary:a,descriptor:b,parity:same,expectationMatched:same&&statusPass&&daysPass});
}
const event={deliveredAt:'2026-03-01T10:00:00Z',requestedAt:'2026-03-15T10:00:00Z',requesterId:'customer-1',order:{ownerId:'customer-1'}};
for(const startField of ['__proto__.deliveredAt','notPresent.deliveredAt']){
 const cfg=structuredClone(config),desc=structuredClone(model);cfg.window.startField=startField;
 const alter=n=>{if(n.operator==='calendar-window')n.startField=startField;else n.operands?.forEach(alter);};alter(desc);
 const a=ordinary.evaluate(cfg,event),b=descriptor.evaluate(desc,event);rows.push({id:'R-E2-field-path-'+startField,ordinary:a,descriptor:b,parity:JSON.stringify(a)===JSON.stringify(b),expectationMatched:a.verdict!=='eligible'&&b.verdict!=='eligible'});
}
const inherited=Object.create({deliveredAt:event.deliveredAt});Object.assign(inherited,{requestedAt:event.requestedAt,requesterId:event.requesterId,order:event.order});
const a=ordinary.evaluate(config,inherited),b=descriptor.evaluate(model,inherited);rows.push({id:'R-E2-inherited-delivery',ordinary:a,descriptor:b,parity:JSON.stringify(a)===JSON.stringify(b),expectationMatched:a.verdict!=='eligible'&&b.verdict!=='eligible'});
const hashes=Object.fromEntries(['descriptor.mjs','ordinary.mjs','primitives.mjs','descriptor.json','ordinary-config.json'].map(p=>[p,crypto.createHash('sha256').update(fs.readFileSync(path.join(impl,p))).digest('hex')]));
fs.writeFileSync(output,JSON.stringify({postRegistration:true,registrationCommit:'6bed36ebfadfe8e2f7a9d2b4ad992a12cf294758',hashes,rows},null,2)+'\n');
console.log(JSON.stringify({cases:rows.length,matches:rows.filter(r=>r.expectationMatched).length,disagreements:rows.filter(r=>!r.expectationMatched).map(r=>r.id)}));
