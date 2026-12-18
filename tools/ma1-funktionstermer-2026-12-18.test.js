'use strict';
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const ctx={window:{}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname,'..','uppgifterma1.js'),'utf8'),ctx);
const bank=JSON.parse(JSON.stringify(ctx.window.BANKMA1));
const ord=/riktnings[\s-]*koefficient|funktions[\s-]*(värde|uttryck)/i;
const elevtext=q=>JSON.stringify([q.t,q.spelIntro,q.spelDelar,q.ledtrad,q.alternativ,q.s,
  q.svarEtiketter,q.kgInstruktion,q.metoder]);
const valda=fs.readFileSync(path.join(__dirname,'ma1-funktionstermer-2026-12-18.py'),'utf8')
  .match(/VALDA = set\("""([\s\S]*?)"""/)[1].trim().split(/\s+/);
const uppgifter=valda.map(id=>bank.find(q=>q.id===id));

test('Alla 99 valda uppgifter hör till 1b och 1c, även när ordet bara står i en ledtråd eller lösning',()=>{
  assert.equal(new Set(valda).size,99);
  for(const q of uppgifter)assert.deepEqual(q.kurs,['1b','1c'],q.id);
  const kvar=bank.filter(q=>q.kurs.includes('1a') && ord.test(elevtext(q)));
  assert.deepEqual(kvar.map(q=>q.id),[]);
});

test('De fyra läraruppgifterna förblir avstängda i spelet, de övriga ger 130 kort',()=>{
  assert.deepEqual(uppgifter.filter(q=>q.spel===false).map(q=>q.id),['2.151','2.272','2.290','2.300']);
  const kort=uppgifter.filter(q=>q.spel!==false).flatMap(q=>(q.spelDelar||[q]).filter(d=>d.spel!==false));
  assert.equal(kort.length,130);
  for(const q of [...uppgifter,...kort]){
    assert.ok(!q.geogebra||q.miniräknare,q.id);
  }
});

test('Enkla k- och m-frågor finns kvar i 1a, även de 96 nya korten',()=>{
  const enkel=bank.filter(q=>q.omr==='linjara_funktioner'&&q.kurs.includes('1a')&&q.spel!==false);
  for(const n of [474,475,476,477,478,479])assert.ok(enkel.some(q=>q.id==='2.'+n));
  const nya=enkel.filter(q=>/^2\.(82[3-9]|8[3-6]\d|87[0-8])$/.test(q.id));
  assert.equal(nya.length,56);
  assert.equal(nya.flatMap(q=>q.spelDelar||[q]).length,96);
});
