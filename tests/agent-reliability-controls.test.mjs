import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
import ts from 'typescript';
import * as model from '../src/lib/agent-reliability.mjs';

function harness(){
  const elements = new Map();
  function input(value){return {value:String(value),handlers:{},addEventListener(name,fn){this.handlers[name]=fn}};}
  for(const [name,value] of [['p',95],['p-number',95],['n',20],['n-number',20]]) elements.set(`[data-${name}]`,input(value));
  for(const name of ['all','failure','expected'])elements.set(`[data-${name}]`,{textContent:''});
  for(const name of ['curve','dot'])elements.set(`[data-${name}]`,{attrs:{},setAttribute(key,value){this.attrs[key]=value}});
  const root={querySelector(selector){assert.ok(elements.has(selector),selector);return elements.get(selector)}};
  const source=readFileSync('src/components/AgentReliabilitySimulator.astro','utf8');
  const script=source.match(/<script>([\s\S]*?)<\/script>/)?.[1];assert.ok(script);
  const compiled=ts.transpileModule(script,{compilerOptions:{module:ts.ModuleKind.CommonJS,target:ts.ScriptTarget.ES2022}}).outputText;
  vm.runInNewContext(compiled,{document:{querySelectorAll:()=>[root]},require:()=>model,exports:{}});
  return {el:name=>elements.get(`[data-${name}]`)};
}

test('sliders and direct inputs synchronize results and selected plot point',()=>{
  const h=harness();assert.equal(h.el('all').textContent,'35.85%');assert.equal(h.el('dot').attrs.cx,'120');
  h.el('p').value='90';h.el('p').handlers.input();assert.equal(h.el('p-number').value,'90');assert.equal(h.el('all').textContent,'12.16%');
  h.el('n-number').value='10';h.el('n-number').handlers.input();assert.equal(h.el('n').value,'10');assert.equal(h.el('all').textContent,'34.87%');assert.equal(h.el('dot').attrs.cx,'60');
  h.el('p-number').value='110';h.el('p-number').handlers.input();h.el('p-number').handlers.change();assert.equal(h.el('p-number').value,'100');assert.equal(h.el('all').textContent,'100.00%');
});
