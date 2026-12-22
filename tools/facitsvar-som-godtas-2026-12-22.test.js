'use strict';
// Omgång 26: uträkningarna stämmer och facits eget svar godtas av Kunskapsgymmets rättning.
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f),'utf8'))(w);return Object.values(w).find(Array.isArray);};
const FY1=las('uppgifter.js'),FY2=las('uppgifter2.js');
const text=h=>h.replace(/<[^>]+>/g,' ').replace(/\\[(),;]|&nbsp;|[\u00a0\u2009\u202f]/g,' ').replace(/\{,\}/g,',').replace(/[−–]/g,'-').replace(/(\d) (?=\d{3}(?!\d))/g,'$1');
const rad=s=>[...String(s).matchAll(/<p class="facit-svar">([\s\S]*?)<\/p>/g)].map(m=>text(m[1])).join(' ');
const kort=function*(bank){for(const u of bank){if(u.historisk)continue;const h=(u.spelDelar||[]).length,g=(x,i)=>Array.isArray(x)?x[i]:x;
  for(const [i,d] of (h?u.spelDelar:[u]).entries())yield {id:u.id+(h?d.etikett:''),s:d.s,r:h?(d.rättSvar??g(u.rättSvar,i)):u.rättSvar,n:h?(d.svarVardesiffror??g(u.svarVardesiffror,i)):u.svarVardesiffror};}};
const siffror=x=>x.replace(/^-/,'').replace(',','').replace(/^0+/,'').length;
test('Svarsraden har högst två fler värdesiffror än rättningen räknar med',()=>{
  const fel=[];
  for(const k of kort(FY1)){
    if(!k.n||typeof k.r!=='number'||['6.308','6.704'].includes(k.id))continue;
    const m=rad(k.s).match(/^\s*Svar:?\s*(?:[Cc]irka )?(-?\d+,\d+)(?!\d| ?·)/);
    if(m&&siffror(m[1])>k.n+2)fel.push(`${k.id}: ${m[1]}`);
  }
  assert.deepEqual(fel,[]);
});
test('Svarsrad och rättSvar stämmer på de rättade korten',()=>{
  const p=id=>[...kort(FY1)].find(k=>k.id===id);
  for(const [id,v] of [['4.97a','543 N'],['5.32d','-844 N'],['5.133c','12000 N'],['5.243','377 N'],['9.525','0,97 %']])assert.ok(rad(p(id).s).includes(v),id+rad(p(id).s));
  assert.ok(Math.abs(p('9.411c').r-5.344)<.001);
  assert.match(FY2.find(u=>u.id==='4.343').s,/1,02·10¹⁶ fotoner/);
  assert.equal(las('uppgiftermato1.js').find(u=>u.id==='3.1118').svarEnhet,'liter/min');
});
test('Ett negativt tal som kvadreras står inom parentes i fysikfacit',()=>{
  for(const u of [...FY1,...FY2])assert.doesNotMatch(String(u.s),/\\sqrt\{\s*-\d+(?:\{,\}\d+)?\^2/,u.id);
});
