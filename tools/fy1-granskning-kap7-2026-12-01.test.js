// Fy1 kap 7 Värme, manuell granskning 2026-12-01 (agent/FY1_GRANSKNING_2026-11-27.md).
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('fs'),vm=require('vm');
const c={window:{}};vm.runInNewContext(fs.readFileSync('uppgifter.js','utf8'),c);require('./grundenheter.js')(c.window.BANK,'fy1');
const q=id=>c.window.BANK.find(u=>u.id===id);

test('g = 9,81 och 9,8 m/s² godtas via svarTabell',()=>{
  const fall={'7.42':[1,g=>4*4180*60/(1200*g)],'7.146':[0,g=>g*95/4180],'7.151':[0,g=>0.3*0.25*g*29/385],
    '7.162':[0,g=>0.65*g*55/130],'7.207':[0,g=>334e3/g],'7.214':[0,g=>0.55*3*g*15/334e3],'7.217':[0,g=>0.06*g*0.2/334e3]};
  for(const [id,[i,f]] of Object.entries(fall)){
    const u=q(id),facit=Array.isArray(u.rättSvar)?u.rättSvar[i]:u.rättSvar;
    assert.ok(Math.abs(f(9.82)-facit)<=1e-9*Math.abs(facit),id);
    const tab=u.svarTabell[String(i)];
    for(const g of [9.81,9.8])assert.ok(tab.some(v=>Math.abs(v-f(g))<1e-12*Math.abs(v)),id+' g='+g);
  }
});

test('Tabellvärden står bara i kgInstruktion',()=>{
  const ur={'7.8':/4180/,'7.10':/4180|1000\\ /,'7.20':/4,18/,'7.39':/4180/,'7.63':/4180/,'7.29':/334/,'7.32':/334/,
    '7.47':/4\{,\}18/,'7.50':/334/,'7.53':/2260/,'7.118':/334/,'7.194':/0,235|105 kJ|64 kJ/,'7.196':/276/,'7.206':/23 kJ/};
  for(const [id,rx] of Object.entries(ur)){
    const u=q(id);const texter=[u.t,u.spelIntro||'',...(u.spelDelar||[]).map(d=>(d.t||'')+(d.fraga||''))].join(' ');
    assert.doesNotMatch(texter,rx,id);assert.doesNotMatch(texter,/Materialdata/,id);assert.ok(u.kgInstruktion,id);
  }
  assert.match(q('7.194').spelDelar[0].kgInstruktion,/Silver/);assert.match(q('7.194').spelDelar[1].kgInstruktion,/Guld/);
  assert.match(q('7.120').t,/tabellvärdena/);
});

test('Trasiga meningar är rättade',()=>{
  assert.doesNotMatch(q('7.155').t,/massorna/);
  assert.equal((q('7.63').t.match(/2000/g)||[]).length,1);
});
