// A deliberately small descriptor visitor, NOT a new language/framework/metamodel contract.
import * as p from './primitives.mjs';
const registry={
 'owns-order':{validate:p.validateOwnership,evaluate:p.ownership,query:p.queryOwnership,documentation:p.describeOwnership},
 'calendar-window':{validate:p.validateWindow,evaluate:p.window,query:p.queryWindow,documentation:p.describeWindow}
};
function leaves(descriptor){if(!descriptor||typeof descriptor!=='object'||Array.isArray(descriptor))throw new p.Unsupported('unsupported-shape');if(descriptor.operator==='all'){p.closed(descriptor,['operator','operands']);if(!Array.isArray(descriptor.operands)||descriptor.operands.length===0)throw new p.Unsupported('empty-composition');return descriptor.operands.flatMap(leaves);}const handler=Object.hasOwn(registry,descriptor.operator)?registry[descriptor.operator]:undefined;if(!handler)throw new p.Unsupported('unknown-semantics');const {operator,...parameters}=descriptor;handler.validate(parameters);return [{handler,parameters}];}
export function evaluate(descriptor,input){if(descriptor===null||descriptor===undefined)return {verdict:'unknown',reason:'missing-policy'};try{return p.combine(leaves(descriptor).map(({handler,parameters})=>handler.evaluate(parameters,input)));}catch(e){if(e instanceof p.Unsupported)return {verdict:'unsupported',reason:e.reason};throw e;}}
export const query=descriptor=>leaves(descriptor).map(({handler,parameters})=>handler.query(parameters));
export const documentation=descriptor=>leaves(descriptor).map(({handler,parameters})=>handler.documentation(parameters)).join('\n');
// LC uses current parsed PDaC semantics, not an independently invented LC validator.
export function lifecycleQuery(descriptor,artifact){p.closed(descriptor,['operator','sourceId','from','transition']);if(descriptor.operator!=='pdac-lifecycle'||descriptor.sourceId!==artifact.id)throw new p.Unsupported('unknown-semantics');return p.projectLifecycle(artifact,descriptor.from,descriptor.transition);}
export function lifecycleDocumentation(model,artifact,kindReference){lifecycleQuery(model,artifact);return p.documentLifecycle(artifact,kindReference);}
