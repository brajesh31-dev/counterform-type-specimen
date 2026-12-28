export const DEFAULT=Object.freeze({face:'interval',text:'The space between.',size:72,tracking:0,leading:115,measure:36,align:'left'});
export const FACES=Object.freeze(['interval','datum','ledger','signal']);
export const ALIGNS=Object.freeze(['left','center','right']);
export function normalize(raw={}){
  const source=raw&&typeof raw==='object'?raw:{};
  const n=(key,low,high)=>{const v=source[key];return typeof v==='number'&&Number.isFinite(v)?Math.min(high,Math.max(low,Math.round(v))):DEFAULT[key]};
  return {face:FACES.includes(source.face)?source.face:DEFAULT.face,
    text:typeof source.text==='string'?Array.from(source.text).slice(0,240).join(''):DEFAULT.text,
    size:n('size',20,120),tracking:n('tracking',-10,25),leading:n('leading',90,180),measure:n('measure',18,60),
    align:ALIGNS.includes(source.align)?source.align:DEFAULT.align};
}
export function preset(raw){const {face,size,tracking,leading,measure,align}=normalize(raw);return {face,size,tracking,leading,measure,align}}
