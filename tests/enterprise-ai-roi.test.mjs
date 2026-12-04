import test from 'node:test';
import assert from 'node:assert/strict';
import {calculate, defaults} from '../src/lib/enterprise-ai-roi.mjs';
const near=(a,b)=>assert.ok(Math.abs(a-b)<1e-6, `${a} != ${b}`);
test('fictional oracle and first-year reconciliation',()=>{
 const r=calculate(defaults); near(r.n,12000); near(r.netHours,4100); near(r.potential,205000000); near(r.benefit,82000000); near(r.total,98000000); near(r.roi,-16/98); near(r.paybackMonths,12*50/34); near(r.breakEven,98/205);
});
test('zero costs, zero volume, negative capacity and infeasible threshold',()=>{
 const z=calculate({...defaults,volume:0}); near(z.recurring,30000000); assert.equal(z.breakEven,null); assert.equal(z.paybackMonths,null);
 const d=calculate({...defaults,review:60,realization:0}); assert.ok(d.netHours<0); assert.equal(d.roi,null); assert.equal(d.benefit,null);
 const c=calculate({...defaults,initial:0,fixed:0,variable:0}); assert.equal(c.roi,null);
 assert.ok(calculate({...defaults,initial:1e9}).breakEven>1);
});
test('input validation',()=>{for(const x of [{success:101},{wage:NaN},{volume:-1},{review:Infinity},{volume:1e308, wage:1e308}]) assert.throws(()=>calculate({...defaults,...x}),RangeError)});

test('five-year cash flows, discounting, and negative capacity cash handling', async()=>{
 const {cashScenario}=await import('../src/lib/enterprise-ai-roi.mjs');
 const a=cashScenario(defaults,[60,60,60,60,60],0,0,0); near(a.npv,120000000); assert.deepEqual(a.flows,[34000000,34000000,34000000,34000000,34000000]);
 const b=cashScenario({...defaults,review:60},[60,60,60,60,60],0,0,2000000);near(b.flows[0],-50000000);
 assert.throws(()=>cashScenario(defaults,[60],0,0,0),RangeError);
});


test('annual volume and cost schedules and six valid fictional presets', async()=>{
 const {cashScenario,presets}=await import('../src/lib/enterprise-ai-roi.mjs');
 assert.equal(Object.keys(presets).length,6);
 for(const preset of Object.values(presets)) assert.ok(Number.isFinite(calculate(preset).total));
 const annual=Array.from({length:5},()=>({volume:10000,variable:3000,fixed:10000000}));
 const scenario=cashScenario(defaults,[60,60,60,60,60],0,0,0,annual);
 const expected=calculate({...defaults,...annual[0]}).operatingNet;
 near(scenario.flows[0],expected); near(scenario.npv,-defaults.initial+5*expected);
 assert.throws(()=>cashScenario(defaults,[60,60,60,60,60],0,0,0,[{volume:-1}]),RangeError);
});


test('IRR and discounted payback are safe for nonconventional and zero cases', async()=>{
 const {cashScenario}=await import('../src/lib/enterprise-ai-roi.mjs');
 const a=cashScenario(defaults,[60,60,60,60,60],.1,0,0);
 assert.ok(Math.abs(-50000000+a.flows.reduce((sum,flow,i)=>sum+flow/(1+a.irr)**(i+1),0))<0.001); assert.equal(a.irrStatus,'unique-conventional');
 assert.ok(a.discountedPaybackYears>a.paybackYears); assert.ok(a.discountedPaybackYears<2);
 const b=cashScenario(defaults,[0,60,0,60,0],.1,0,0);
 assert.equal(b.irr,null); assert.equal(b.irrStatus,'nonconventional-or-undefined');
 const c=cashScenario({...defaults,initial:0},[0,0,0,0,0],.1,0,0);
 assert.equal(c.paybackYears,0); assert.equal(c.discountedPaybackYears,0); assert.equal(c.irr,null);
});


test('very large finite values cannot leak Infinity into outputs',()=>{
 const x={...defaults,volume:1e308,eligible:100,adoption:100,baseline:60,review:0,fallback:0,wage:1,realization:100,initial:0,fixed:0,variable:0};
 const r=calculate(x); assert.equal(r.benefit,1e308);
 assert.throws(()=>calculate({...x,initial:1e-308}),RangeError);
});
