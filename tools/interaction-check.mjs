// Actual application module against a deliberately minimal synthetic DOM; no browser claim.
import assert from 'node:assert/strict';
class Mock {
 constructor(){this.value='';this.textContent='';this.dataset={};this.hidden=true;this.attributes={};this.handlers={};this.style={values:{},setProperty:(k,v)=>{this.style.values[k]=v}}}
 addEventListener(k,v){this.handlers[k]=v}
 fire(k){this.handlers[k]?.({key:'Escape'})}
 setAttribute(k,v){this.attributes[k]=v}
 getAttribute(k){return this.attributes[k]??null}
 focus(){this.focused=true}
}
const ids=new Map(),nodes=new Map(),storage=new Map();
const get=(map,k)=>{if(!map.has(k))map.set(k,new Mock());return map.get(k)};
globalThis.document={querySelector:s=>get(nodes,s),getElementById:s=>get(ids,s),addEventListener(){}};
globalThis.localStorage={getItem:k=>storage.get(k)??null,setItem:(k,v)=>storage.set(k,v),removeItem:k=>storage.delete(k)};
get(nodes,'[data-lab]').dataset={face:'datum',sample:'Sample A'};
await import('../src/app.mjs');
const plate=get(nodes,'[data-preview]'),status=get(nodes,'[data-status]');
assert.equal(plate.textContent,'Sample A');assert.equal(plate.dataset.face,'datum');
function enter(k,v){const e=get(ids,k);e.value=v;e.fire('input')}
function click(k){get(nodes,k).fire('click')}
enter('size','95');enter('tracking','12');enter('leading','150');enter('measure','24');enter('face','ledger');enter('align','right');enter('text','Private sample');
assert.deepEqual(plate.style.values,{'--specimen-size':'95px','--specimen-tracking':'0.12em','--specimen-leading':'1.5','--specimen-measure':'24ch'});assert.equal(plate.textContent,'Private sample');assert.equal(plate.dataset.align,'right');
click('[data-save]');assert.equal(JSON.parse(storage.get('counterform-preset-v1')).text,undefined);
click('[data-reset]');assert.equal(plate.textContent,'The space between.');
click('[data-load]');assert.equal(plate.dataset.face,'ledger');assert.equal(plate.textContent,'The space between.');
click('[data-clear]');assert.equal(storage.size,0);click('[data-load]');assert.match(status.textContent,/No local/);
storage.set('counterform-preset-v1','invalid');click('[data-load]');assert.match(status.textContent,/unreadable/);
click('[data-menu]');assert.equal(get(nodes,'[data-nav]').dataset.open,'true');
console.log('PASS actual app module synthetic DOM: controls, preview, layout-only persistence/reset/load, invalid storage, menu click.');
