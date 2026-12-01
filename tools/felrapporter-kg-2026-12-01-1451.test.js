// Felrapporter Kunskapsgymmet 2026-12-01 14:51. Logg: agent/FELRAPPORTER_2026-12-01_1451.md
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('fs'),vm=require('vm');
const bank=(f,g)=>{const c={window:{}};vm.runInNewContext(fs.readFileSync(f,'utf8'),c);return c.window[g];};
const q=(f,g,id)=>bank(f,g).find(u=>u.id===id);

test('Fy2 3.321: delkortens givna värden ger facitets svar',()=>{
  const u=q('uppgifter2.js','BANK2','3.321');const m=1.67262e-27;
  assert.match(u.spelDelar[1].fraga,/1\{,\}58\\cdot10\^6/);assert.match(u.spelDelar[1].t,/1\{,\}58\\cdot10\^6/);
  assert.ok(Math.abs(0.5*m*1.58e6**2-u.rättSvar[1])<u.tolerans[1]);
  assert.match(u.spelDelar[2].fraga,/2\{,\}09\\cdot10\^\{-15\}/);assert.ok(Math.abs(2.09e-15/1.602e-13-u.rättSvar[2])<u.tolerans[2]);
  for(const d of u.spelDelar)assert.ok(d.t.startsWith(u.spelIntro),d.etikett);
  assert.doesNotMatch(u.spelDelar[2].ledtrad,/10\^\{-13\}/);
});

test('Fy2 3.8: oavrundat svar med värdesiffror och g = 9,81',()=>{
  const u=q('uppgifter2.js','BANK2','3.8');
  assert.ok(Math.abs(u.rättSvar-0.018*9.82/0.15)<1e-12);assert.equal(u.svarVardesiffror,2);
  assert.ok(u.svarTabell['0'].some(v=>Math.abs(v-0.018*9.81/0.15)<1e-12));
});

test('Ma1 4.186 a frågar efter hypotenusan i stället för att visa den',()=>{
  const d=q('uppgifterma1.js','BANKMA1','4.186').spelDelar[0];
  assert.doesNotMatch(d.t,/Visa att/);assert.match(d.t,/kortaste kateten är 5/);assert.equal(5**2+12**2,13**2);
});

test('Ma2 4.284 och 1.1028',()=>{
  const u=q('uppgifterma2.js','BANKMA2','4.284');assert.match(u.t,/ett i taget/);assert.match(u.t,/46,79; 50 och 53,21/);
  assert.match(q('uppgifterma2.js','BANKMA2','1.1028').s,/\(a-b\)\^2=a\^2-2ab\+b\^2/);
});

test('Ma4 2.66 och 2.244: oavrundade svar, två mått i 2.244',()=>{
  assert.equal(q('uppgiftermato2.js','BANKMATO2','2.66').rättSvar,Math.SQRT2);
  const u=q('uppgiftermato2.js','BANKMATO2','2.244');
  assert.equal(u.svarstyp,'flera_delar');assert.deepEqual(Array.from(u.rättSvar),[Math.sqrt(6),2*Math.sqrt(6)]);
  assert.ok(Math.abs(u.rättSvar[0]*u.rättSvar[1]-12)<1e-9);assert.match(u.s,/K''\(x\)/);assert.doesNotMatch(u.ledtrad,/24/);
});
