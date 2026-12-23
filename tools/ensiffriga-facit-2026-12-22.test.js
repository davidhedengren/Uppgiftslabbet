'use strict';
// Omgång 27: ensiffriga facit har exakt rättSvar och minst två siffror på svarsraden.
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f),'utf8'))(w);return Object.values(w).find(Array.isArray);};
const FY1=las('uppgifter.js');
const rad=s=>[...s.matchAll(/<strong>Svar:<\/strong>(.*?)<\/p>/g)].map(m=>m[1].trim());
test('De elva fysikdelarna räknas från uppgiftens data',()=>{
  const g=9.82;
  for(const [id,i,v,svar] of [['4.398',1,(130*Math.cos(Math.PI/6)-.28*(35*g+65))/35,'−0,053 m/s².'],['4.517',0,210/(43*g),'Glidfriktionstalet är 0,50.'],['4.517',1,30/43,'0,70 m/s².'],
    ['4.521',null,450/(65*g),'Vilofriktionstalet är 0,70.'],['4.569',1,(30*g-28*g)/100,'0,20 m/s².'],['4.572',2,(g-5*.375)/(4*g),'Glidfriktionstalet är 0,20.'],['4.674',null,g/50,'0,20 m.'],
    ['3.397',2,7.8-g*.845,'−0,50 m.'],['3.730',null,Math.hypot(3-Math.SQRT2*2,2-Math.SQRT2*2),'Cirka 0,85 km.'],['4.214',2,.6,'0,60 kg.']]){
    const u=FY1.find(u=>u.id===id);
    const r=i===null?u.rättSvar:u.rättSvar[i];
    assert.ok(Math.abs(r-v)<1e-9,`${id}: ${r} mot ${v}`);
    assert.equal(i===null?u.svarVardesiffror:u.svarVardesiffror[i],2,id);
    assert.equal(rad(u.s)[i??0],svar,id);
    if(i!==null)assert.equal(rad(u.spelDelar[i].s)[0],svar,id);
  }
});
test('Ma4 4.134 b: svarsraden är densamma som uträkningen',()=>{
  const u=las('uppgiftermato2.js').find(u=>u.id==='4.134');
  assert.equal(rad(u.s)[1],'\\(-3i\\).');assert.equal(rad(u.spelDelar[1].s)[0],'\\(-3i\\).');
  assert.doesNotMatch(u.s,/-7i/);
});
