'use strict';
/* Varje svarsrad i Fy1-facit ska visa det beräknade värdet, rätt avrundat och i rätt enhet (tools/svarstal.js). */
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const {svarsrader,avvikelse,faktor}=require('./svarstal.js');
const c={window:{}};vm.runInNewContext(fs.readFileSync(path.join(__dirname,'..','uppgifter.js'),'utf8'),c);
test('Kontrollen förstår prefix, tiopotenser och avrundning',()=>{
 assert.equal(avvikelse('26,6 kN.',26631.4,'N'),null);
 assert.equal(avvikelse('2 MPa.',2000000,'Pa'),null);
 assert.equal(avvikelse('6,90 · 10e3 Pa.',6896.87,'Pa'),null);
 assert.equal(avvikelse('3 700 N.',3694.6,'N'),null);
 assert.ok(avvikelse('0,236 mm.',0.23549966,'mm'));
 assert.ok(avvikelse('26,6 N.',26631.4,'N'));
 assert.ok(avvikelse('7877 N.',7879.75,'N'));
 assert.equal(faktor('cm³','m³'),1e-2**3);
});
// Svar i ord eller med en beteckning före talet kontrolleras inte här.
const ORD=new Set(['2.11','2.228','2.229','2.247','3.19','4.730','6.490','6.786','7.228','8.4','8.52','8.154','8.256','8.738','8.878']);
// 5.16 b svarar med tiopotens medan svarsfältet har potensen i etiketten.
ORD.add('5.16');
for(const id of ['9.225','9.231','9.329','9.340','9.410','9.771','9.822','9.836'])ORD.add(id);
test('Fy1: svarsraderna visar det beräknade värdet, rätt avrundat',()=>{
 let n=0;const fel=[];
 for(const t of c.window.BANK){if(ORD.has(t.id))continue;const r=[].concat(t.rättSvar);if(r.some(x=>typeof x!=='number'))continue;
  const rader=svarsrader(t.s);if(rader.length!==r.length)continue;
  r.forEach((x,i)=>{n++;const a=avvikelse(rader[i],x,[].concat(t.svarEnhet)[i]);if(a)fel.push(`${t.id} del ${i+1}: ${a}`);});}
 assert.deepEqual(fel,[]);assert.ok(n>6100,`kontrollerade svar: ${n}`);
});
test('Fy1: figurtexter har nedsänkta index, inte synliga understreck',()=>{
 const fel=[];for(const t of c.window.BANK)for(const m of (t.t+t.s+(t.spelDelar||[]).map(d=>d.t+d.s).join('')).matchAll(/<text[^>]*>([^<]*_[^<]*)</g))fel.push(t.id+': '+m[1]);
 assert.deepEqual(fel,[]);
});
