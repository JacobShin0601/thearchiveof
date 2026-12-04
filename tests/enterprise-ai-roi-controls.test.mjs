import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
import ts from 'typescript';
import * as model from '../src/lib/enterprise-ai-roi.mjs';

function harness() {
  class Input {
    constructor(name,value,type='number') {this.name=name;this.value=String(value);this.type=type;this.dataset=type==='range'?{slider:name}:{};this.validity={valid:true};}
  }
  const fields = new Map(Object.entries(model.defaults).map(([key,value])=>[key,new Input(key,value)]));
  for(let i=1;i<=5;i++) for(const [prefix,value] of [['year',60],['volume',20000],['variable',1500],['fixed',30000000]]) fields.set(prefix+i,new Input(prefix+i,value));
  for(const [key,value] of [['discount',10],['other',0],['labor',0]]) fields.set(key,new Input(key,value));
  const sliders=new Map(['eligible','adoption','success','realization'].map(key=>[key,new Input(key,fields.get(key).value,'range')]));
  const handlers={}; const selectHandlers={};
  const select={value:'document',addEventListener:(name,fn)=>{selectHandlers[name]=fn;}};
  const form={
    checkValidity:()=>true,
    addEventListener:(name,fn)=>{handlers[name]=fn;},
    querySelectorAll:(selector)=>selector.includes('type="range"')?[...sliders.values()]:[...fields.values()],
    querySelector:(selector)=>{if(selector==='[data-preset]')return select;const match=selector.match(/name="([^"]+)"/);return match?fields.get(match[1])??null:null;},
  };
  const outputMap=new Map();
  const output=(key)=>{if(!outputMap.has(key))outputMap.set(key,[{textContent:''},...(key==='roi'?[{textContent:''}]:[])]);return outputMap.get(key);};
  const status={textContent:''};
  class Element { constructor(){this.children=[];this.style={};this.textContent='';this.className='';} append(...items){this.children.push(...items);} replaceChildren(...items){this.children=[...items];} setAttribute(){} }
  const bridge=new Element();
  const root={
    dataset:{language:'ko'},
    querySelector:(selector)=>selector==='[data-roi-form]'?form:selector==='[data-status]'?status:selector==='[data-viz="bridge"]'?bridge:null,
    querySelectorAll:(selector)=>{if(selector==='[data-output]')return [...outputMap.values()].flat();if(selector==='[data-viz]')return [];const match=selector.match(/data-output="([^"]+)"/);return match?output(match[1]):[];},
  };
  const document={querySelectorAll:()=>[root],createElement:()=>new Element()};
  const source=readFileSync('src/components/interactive/EnterpriseAiRoiLab.astro','utf8');
  const script=source.match(/<script>([\s\S]*?)<\/script>/)?.[1];
  assert.ok(script,'component script exists');
  const compiled=ts.transpileModule(script,{compilerOptions:{module:ts.ModuleKind.CommonJS,target:ts.ScriptTarget.ES2022}}).outputText;
  vm.runInNewContext(compiled,{document,HTMLInputElement:Input,require:()=>model,exports:{},setTimeout:fn=>fn()});
  return {fields,sliders,handlers,select,selectHandlers,output,bridge};
}

test('sliders and numeric fields stay synchronized and update both ROI readouts',()=>{
  const h=harness();
  const adoption=h.sliders.get('adoption'); adoption.value='25'; h.handlers.input({target:adoption});
  assert.equal(h.fields.get('adoption').value,'25');
  const expected=model.calculate({...model.defaults,adoption:25});
  const formatted=new Intl.NumberFormat('ko-KR',{maximumFractionDigits:2}).format(expected.roi*100)+'%';
  assert.equal(h.output('roi')[0].textContent,formatted);
  assert.equal(h.output('roi')[1].textContent,formatted);
  const realization=h.fields.get('realization'); realization.value='33.3'; h.handlers.input({target:realization});
  assert.equal(h.sliders.get('realization').value,'33.3');
  assert.equal(h.fields.get('realization').value,'33.3');
});

test('preset selection synchronizes sliders and annual assumptions',()=>{
  const h=harness();h.select.value='customer';h.selectHandlers.change();
  for(const key of ['eligible','adoption','success','realization'])
    assert.equal(Number(h.sliders.get(key).value),model.presets.customer[key]);
  assert.equal(Number(h.fields.get('volume').value),model.presets.customer.volume);
  assert.equal(Number(h.fields.get('volume1').value),model.presets.customer.volume);
  assert.equal(Number(h.fields.get('year5').value),model.presets.customer.adoption);
});

test('value bridge updates when realization changes',()=>{
  const h=harness();
  const amount=i=>h.bridge.children[i].children[0].children[1].textContent;
  const money=n=>new Intl.NumberFormat('ko-KR',{style:'currency',currency:'KRW',maximumFractionDigits:0}).format(n);
  assert.deepEqual([0,1,2,3].map(amount),[205000000,82000000,-98000000,-16000000].map(money));
  assert.match(h.bridge.children[3].className,/is-total/);
  const realization=h.sliders.get('realization');realization.value='50';h.handlers.input({target:realization});
  assert.equal(amount(1),money(102500000));
  assert.equal(amount(3),money(4500000));
});
