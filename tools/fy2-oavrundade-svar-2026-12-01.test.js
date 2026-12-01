// Fy2: oavrundade rättSvar (agent/FY2_OAVRUNDADE_SVAR_2026-12-01.md). Avrundade svar med två värdesiffror och smal
// tolerans underkände korrekt avrundade svar med en siffra till (felrapport Fy2 3.8).
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('fs'),vm=require('vm');
const c={window:{}};vm.runInNewContext(fs.readFileSync('uppgifter2.js','utf8'),c);
const q=id=>c.window.BANK2.find(u=>u.id===id);
const g=9.82,e=1.602e-19,mp=1.6726e-27,me=9.109e-31,c0=2.998e8,mu0=4*Math.PI*1e-7;
test('Stickprov: rättSvar är oavrundat och stämmer med egen beräkning',()=>{
  const fall=[['1.9',null,1450*(g-24**2/85)/1000],['1.16',1,4.2*Math.sqrt(3.2/g)],['3.10',null,e*2e6*0.35],
    ['3.29',null,2*Math.PI*0.05*17e-6*Math.tan(Math.PI/6)/mu0],['4.39',0,Math.sqrt(2*e*1800/mp)],
    ['4.44',null,e*16e-6*9e-4/(2*me)/1000],['6.4',null,Math.sqrt(0.96)],['6.40',null,63e12*3600/0.3/c0**2],
    ['1.34',2,Math.atan(1.8/6.4)*180/Math.PI],['1.22',0,22*Math.cos(Math.PI/5)*1.4]];
  for(const [id,i,v] of fall){const r=i===null?q(id).rättSvar:q(id).rättSvar[i];assert.ok(Math.abs(r-v)<1e-9*Math.abs(v),`${id} ${r} ${v}`);}
});
test('Inga avrundade tvåsiffriga svar kvar bland de omräknade',()=>{
  const sig=x=>('%'+x).length&&String(Math.abs(x)).replace(/e.*$/,'').replace('.','').replace(/^0+/,'').replace(/0+$/,'').length;
  for(const id of ['1.9','1.10','1.13','2.4','2.13','2.20','3.1','3.23','3.31','3.55','4.14','4.57','5.5','6.10','6.27','6.45'])
    for(const r of [].concat(q(id).rättSvar)) if(typeof r==='number') assert.ok(sig(r)>3,`${id} ${r}`);
});
