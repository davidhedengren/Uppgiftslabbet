'use strict';
const{test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');const root=path.join(__dirname,'..');const files=['uppgifter.js','uppgifter2.js','uppgifterma1.js','uppgifterma2.js','uppgiftermato1.js','uppgiftermato2.js','uppgiftermatf1.js'];
function load(f){const c={window:{}};vm.runInNewContext(fs.readFileSync(path.join(root,f),'utf8'),c);return Object.values(c.window).find(Array.isArray);}
test('Samtliga sju banker uppfyller GeoGebra ⇒ miniräknare, även efter arv till delkort',()=>{let checked=0;for(const f of files){const bank=load(f);assert.ok(bank.length>0,f);for(const q of bank){checked++;if(q.geogebra===true)assert.equal(q.miniräknare,true,f+' '+q.id);q.spelDelar?.forEach((d,i)=>{if((d.geogebra??q.geogebra)===true)assert.equal(d.miniräknare??q.miniräknare,true,f+' '+q.id+' '+i);});}}assert.ok(checked>0);});
test('Sexton uttryckligen digitala undersökningar och beräkningar tillåter båda verktygen',()=>{const ids={'uppgifterma2.js':['1.342','2.757','4.287','4.292','5.181'],'uppgiftermato1.js':['3.462','3.467','3.588','3.590','3.592'],'uppgiftermato2.js':['2.573','4.623','4.624','4.626','4.629'],'uppgiftermatf1.js':['3.287']};let n=0;for(const[f,list]of Object.entries(ids)){const bank=load(f);for(const id of list){const q=bank.find(q=>q.id===id);assert.equal(q.geogebra,true,id);assert.equal(q.miniräknare,true,id);n++;}}assert.equal(n,16);});
test('Explicit metodövning utan digitalt verktyg får inte slentrianmässigt en GeoGebra-tagg',()=>{for(const[f,ids]of[['uppgifterma1.js',['3.118','3.177']],['uppgiftermato1.js',['3.586']],['uppgifterma2.js',['2.55']]]){const b=load(f);for(const id of ids)assert.notEqual(b.find(q=>q.id===id).geogebra,true,id);}});
test('Antalsuppskattningarna tillåter sannolikhetskalkylatorn som används i facit', () => {
  const bank = load('uppgifterma2.js');
  for (const [id, total] of [['4.44', 800], ['4.115', 500]]) {
    const q = bank.find(q => q.id === id);
    assert.equal(q.miniräknare, true, id);
    assert.equal(q.geogebra, true, id);
    assert.match(q.s, /sannolikhetskalkylator/i);
    assert.doesNotMatch(q.t, /utan digitalt/);
    assert.ok(Math.abs(Number(q.rättSvar) - .8186 * total) <= q.tolerans, id);
  }
});
