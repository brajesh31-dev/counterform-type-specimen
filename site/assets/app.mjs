import {DEFAULT,normalize,preset} from './model.mjs';
const $=s=>document.querySelector(s);
const menu=$('[data-menu]'),nav=$('[data-nav]');
if(menu&&nav){
 menu.hidden=false;
 menu.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')==='true';menu.setAttribute('aria-expanded',String(!open));nav.dataset.open=String(!open)});
 document.addEventListener('keydown',event=>{if(event.key==='Escape'&&nav.dataset.open==='true'){menu.setAttribute('aria-expanded','false');nav.dataset.open='false';menu.focus()}});
}
const lab=$('[data-lab]');
if(lab){
 const fields=['face','text','size','tracking','leading','measure','align'];
 const numbers=new Set(['size','tracking','leading','measure']);
 const storageKey='counterform-preset-v1';
 const plate=$('[data-preview]'),status=$('[data-status]');
 const control=key=>document.getElementById(key);
 let value=normalize({...DEFAULT,face:lab.dataset.face||DEFAULT.face,text:lab.dataset.sample||DEFAULT.text});
 function update(){
  for(const key of fields)control(key).value=String(value[key]);
  plate.textContent=value.text||' ';
  plate.dataset.face=value.face;plate.dataset.align=value.align;
  plate.style.setProperty('--specimen-size',value.size+'px');
  plate.style.setProperty('--specimen-tracking',(value.tracking/100)+'em');
  plate.style.setProperty('--specimen-leading',String(value.leading/100));
  plate.style.setProperty('--specimen-measure',value.measure+'ch');
  for(const key of numbers)document.getElementById(key+'-value').textContent=String(value[key])+' '+({size:'px',tracking:'% em',leading:'%',measure:'ch'})[key];
  $('[data-count]').textContent=Array.from(value.text).length+' / 240 characters';
 }
 for(const key of fields)control(key).addEventListener('input',()=>{value=normalize({...value,[key]:numbers.has(key)?Number(control(key).value):control(key).value});update()});
 $('[data-reset]').addEventListener('click',()=>{value={...DEFAULT};update();status.textContent='Default specimen restored.'});
 $('[data-save]').addEventListener('click',()=>{try{localStorage.setItem(storageKey,JSON.stringify(preset(value)));status.textContent='Layout preset saved on this browser. Sample text was not stored.'}catch{status.textContent='Local storage unavailable. Layout still works.'}});
 $('[data-load]').addEventListener('click',()=>{try{const raw=localStorage.getItem(storageKey);if(raw===null){status.textContent='No local layout preset saved yet.';return}const stored=JSON.parse(raw);value=normalize({...value,...preset(stored)});update();status.textContent='Layout restored. Current sample text kept.'}catch{status.textContent='Saved layout was unreadable. Current specimen kept.'}});
 $('[data-clear]').addEventListener('click',()=>{try{localStorage.removeItem(storageKey);status.textContent='Local preset cleared.'}catch{status.textContent='Local storage unavailable.'}});
 update();lab.hidden=false;
}
