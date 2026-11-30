'use strict';
// Felrapporter 2026-11-30 08:10 (agent/FELRAPPORTER_2026-11-30_0810.md).
const {test}=require('node:test'),a=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const bank=f=>{const c={window:{}};vm.runInNewContext(fs.readFileSync(f,'utf8'),c);return Object.values(c.window).find(Array.isArray);};
const fy1=bank('uppgifter.js'),ma4=bank('uppgiftermato2.js'),ma2=bank('uppgifterma2.js'),ma3=bank('uppgiftermato1.js'),ma5=bank('uppgiftermatf1.js');
const q=(b,id)=>b.find(u=>u.id===id);
test('Fy1 4.760: kraftmätarna ritas som fjäderdynamometrar, inte som vikter',()=>{
 const t=q(fy1,'4.760').t;a.match(t,/aria-label="Två kraftmätare hänger/);a.match(t,/fill="#4f5966"/);a.match(t,/\? N/);a.equal(q(fy1,'4.760').rättSvar,30);
});
test('ordsvar rättas som text, inte som algebraiskt uttryck',()=>{
 for(const [b,id] of [[ma4,'4.623'],[ma4,'4.624'],[ma4,'4.626']]){const u=q(b,id);a.equal(u.rättSvar[0],'positiv');a.equal(u.svarFormat[0],null,id);}
 a.deepEqual(Array.from(q(ma3,'3.506').svarFormat),[null,null]);
 for(const id of ['3.37','3.60','3.61','3.87'])a.equal(q(ma5,id).svarFormat??null,null,id);
 a.doesNotMatch(q(ma4,'4.624').t,/decimaler/);a.match(q(ma4,'4.624').kgInstruktion,/tre decimaler/);
});
test('Ma4 6.19 utan partiell integration, Ma2 2.1098 med tydliga svarsfält',()=>{
 const u=q(ma4,'6.19');a.ok(u.t.includes('Visa att')&&u.t.includes('är en primitiv funktion')&&u.t.includes('x\\sin x'));a.equal(u.rättSvar,'pi/2');a.match(u.s,/Produktregeln/);
 const v=q(ma2,'2.1098');a.deepEqual(Array.from(v.svarEtiketter),['mindre heltal','större heltal']);a.doesNotMatch(v.t,/miniräknare/);a.deepEqual(Array.from(v.rättSvar),[3,4]);
});
