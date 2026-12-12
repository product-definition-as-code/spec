// Selected external interpretation, NOT canonical PDaC semantics.
export class Unsupported extends Error { constructor(reason){super(reason);this.reason=reason;} }
export function closed(value,keys){if(!value||typeof value!=='object'||Array.isArray(value))throw new Unsupported('unsupported-shape');if(Object.keys(value).some(k=>!keys.includes(k)))throw new Unsupported('unknown-semantics');}
const safePath=p=>typeof p==='string'&&p.split('.').every(s=>/^[A-Za-z][A-Za-z0-9]*$/.test(s)&&!['constructor','prototype','__proto__'].includes(s));
export function readField(input,p){return p.split('.').reduce((value,k)=>value&&typeof value==='object'&&Object.hasOwn(value,k)?value[k]:undefined,input);}
export function validateWindow(p){closed(p,['startField','endField','value','unit','calendar','inclusive','notBefore']);if(!safePath(p.startField)||!safePath(p.endField))throw new Unsupported('unsupported-field-path');if(p.unit!=='calendar-day')throw new Unsupported('unsupported-unit');if(p.calendar!=='UTC')throw new Unsupported('unsupported-calendar');if(!Number.isSafeInteger(p.value)||p.value<0)throw new Unsupported('invalid-window-value');if(typeof p.inclusive!=='boolean'||typeof p.notBefore!=='boolean')throw new Unsupported('unknown-semantics');}
export function validateOwnership(p){closed(p,['requesterField','ownerField']);if(!safePath(p.requesterField)||!safePath(p.ownerField))throw new Unsupported('unsupported-field-path');}
export function timestamp(value){
 if(value===undefined||value===null||value==='')return {verdict:'unknown',reason:'missing-timestamp'};
 if(typeof value!=='string')return {verdict:'invalid',reason:'invalid-timestamp'};
 if(!/(?:Z|[+-]\d\d:\d\d)$/i.test(value))return {verdict:'invalid',reason:'offset-required'};
 const m=/^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2}):(\d{2})(?:\.(\d+))?(Z|([+-])(\d{2}):(\d{2}))$/i.exec(value);
 if(!m)return {verdict:'invalid',reason:'invalid-timestamp'};
 const [,ys,mos,ds,hs,mis,ss,fraction='',offset,sign,oh='0',om='0']=m;const [y,mo,d,h,mi,s]=[ys,mos,ds,hs,mis,ss].map(Number);
 if(s===60)return {verdict:'unsupported',reason:'unsupported-leap-second'};
 if(mo<1||mo>12||d<1||h>23||mi>59||s>59||Number(oh)>23||Number(om)>59)return {verdict:'invalid',reason:'invalid-timestamp'};
 const local=new Date(0);local.setUTCFullYear(y,mo-1,d);local.setUTCHours(h,mi,s,0);
 if(local.getUTCFullYear()!==y||local.getUTCMonth()!==mo-1||local.getUTCDate()!==d)return {verdict:'invalid',reason:'invalid-timestamp'};
 const delta=offset.toUpperCase()==='Z'?0:(sign==='-'?-1:1)*(Number(oh)*3600+Number(om)*60);
 const second=local.getTime()/1000-delta;return {second,fraction:fraction.replace(/0+$/,''),utcDay:Math.floor(second/86400)};
}
const compare=(a,b)=>a.second!==b.second?Math.sign(a.second-b.second):a.fraction.padEnd(Math.max(a.fraction.length,b.fraction.length),'0').localeCompare(b.fraction.padEnd(Math.max(a.fraction.length,b.fraction.length),'0'));
export function ownership(p,input){const requester=readField(input,p.requesterField),owner=readField(input,p.ownerField);if(owner===undefined||owner===null||owner==='')return {verdict:'unknown',reason:'missing-owner'};if(requester===undefined||requester===null||requester==='')return {verdict:'unknown',reason:'missing-requester'};if(typeof requester!=='string'||typeof owner!=='string')return {verdict:'invalid',reason:'invalid-owner'};return requester===owner?{verdict:'eligible'}:{verdict:'ineligible',reason:'ownership'};}
export function window(p,input){const a=timestamp(readField(input,p.startField)),b=timestamp(readField(input,p.endField));if(a.verdict)return a;if(b.verdict)return b;const days=b.utcDay-a.utcDay;const facts={utcCalendarDayDifference:days};if(p.notBefore&&compare(b,a)<0)return {verdict:'ineligible',reason:'before-delivery',...facts};const within=(p.notBefore?days>=0:true)&&(p.inclusive?days<=p.value:days<p.value);return within?{verdict:'eligible',...facts}:{verdict:'ineligible',reason:'window',...facts};}
export function combine(results){const rank={invalid:0,unsupported:1,unknown:2,ineligible:3,eligible:4};const chosen=results.map((r,i)=>({r,i})).sort((a,b)=>rank[a.r.verdict]-rank[b.r.verdict]||a.i-b.i)[0]?.r||{verdict:'unsupported',reason:'empty-composition'};const time=results.find(r=>r.utcCalendarDayDifference!==undefined);return {...chosen,...(time?{utcCalendarDayDifference:time.utcCalendarDayDifference}:{})};}
export const describeOwnership=p=>`Requester ${p.requesterField} must exactly equal owner ${p.ownerField}.`;
export const describeWindow=p=>`Use ${p.calendar} Gregorian calendar-day difference from ${p.startField} to ${p.endField}, ${p.inclusive?'inclusive':'exclusive'} upper bound ${p.value} ${p.unit}; ${p.notBefore?'request instant must not precede start instant':'no separate not-before constraint'}.`;
export const queryOwnership=p=>({operator:'owns-order',fields:[p.requesterField,p.ownerField],equality:'exact-string'});
export const queryWindow=p=>({operator:'calendar-window',...p});
export function projectLifecycle(artifact,from,transition){const f=artifact.frontmatter;const t=f.transitions.find(t=>t.id===transition&&t.from.includes(from));return t?{id:artifact.id,from,transition:t.id,targetState:t.to,initiatedBy:t['initiated-by']||[],governedBy:t['governed-by']||[],realizedBy:t['realized-by']||[],runtimePermissionEstablished:false}:{verdict:'unknown',reason:'no-authored-transition',runtimePermissionEstablished:false};}
export function documentLifecycle(artifact,kindReference){return '# Authored lifecycle '+artifact.id+'\n\n'+JSON.stringify({subject:artifact.frontmatter.subject,states:artifact.frontmatter.states,transitions:artifact.frontmatter.transitions},null,2)+'\n\n# Existing core authoring reference\n\n'+kindReference+'\n';}
