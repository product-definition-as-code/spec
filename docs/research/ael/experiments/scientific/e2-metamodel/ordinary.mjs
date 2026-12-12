// Strong baseline: one config and one ordinary named-function composition site.
// Validation, evaluation, queries and docs share that plan, not four copied lists.
import * as p from './primitives.mjs';
function plan(config){
 p.closed(config,['policy','window','ownership']);if(config.policy!=='refund-calendar-ownership/v1')throw new p.Unsupported('unknown-semantics');
 const checks=[
  {parameters:config.ownership,handler:{validate:p.validateOwnership,evaluate:p.ownership,query:p.queryOwnership,documentation:p.describeOwnership}},
  {parameters:config.window,handler:{validate:p.validateWindow,evaluate:p.window,query:p.queryWindow,documentation:p.describeWindow}}
 ];
 for(const c of checks)c.handler.validate(c.parameters);return checks;
}
export function evaluate(config,input){if(config===null||config===undefined)return {verdict:'unknown',reason:'missing-policy'};try{return p.combine(plan(config).map(c=>c.handler.evaluate(c.parameters,input)));}catch(e){if(e instanceof p.Unsupported)return {verdict:'unsupported',reason:e.reason};throw e;}}
export const query=config=>plan(config).map(c=>c.handler.query(c.parameters));
export const documentation=config=>plan(config).map(c=>c.handler.documentation(c.parameters)).join('\n');
export const lifecycleQuery=p.projectLifecycle;
export const lifecycleDocumentation=p.documentLifecycle;
