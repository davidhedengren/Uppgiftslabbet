// Fy1 v-t-diagram och Newtons första lag, omgång 15 (2026-12-06). Logg: agent/FY1_VT_NEWTON1_2026-12-06.md.
// Ritkorten (friläggningar och v-t-diagram att rita) är bara för papper: spel false, ingen självrättning.
// Friläggningarna i facit ska ha både kraft- och momentjämvikt (FELMONSTER 2026-10-25).
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('fs'),vm=require('vm'),path=require('path');
const c={window:{}};vm.runInNewContext(fs.readFileSync(path.join(__dirname,'../uppgifter.js'),'utf8'),c);
const q=id=>c.window.BANK.find(x=>x.id===id);
const RIT=['3.877','3.878','4.1320','4.1321','4.1322','4.1323','4.1324','4.1325'];
const SPEL=['3.860','3.861','3.862','3.863','3.864','3.865','3.867','3.868','3.869','3.870','3.871','3.872','3.873','3.874','3.875',
 '4.1300','4.1301','4.1302','4.1303','4.1304','4.1305','4.1306','4.1307','4.1308','4.1309','4.1310','4.1311','4.1312'];
const krafter=s=>[...s.matchAll(/data-force-origin="([^"]+)" data-force-vector="([^"]+)"/g)].map(m=>({p:m[1].split(',').map(Number),v:m[2].split(',').map(Number)}));

test('alla kort finns i rätt område',()=>{
 for(const id of [...RIT,...SPEL]){const u=q(id);assert.ok(u,id);assert.equal(u.omr,id.startsWith('3.')?'vt_diagram':'newton1',id);assert.equal(u.kap,id.startsWith('3.')?3:4,id);}
});
test('ritkorten visas bara i Uppgiftslabbet',()=>{
 for(const id of RIT){const u=q(id);assert.equal(u.spel,false,id);assert.equal(u.självrättning,false,id);assert.equal(u.svarstyp,'resonemang',id);assert.equal(u.rättSvar,null,id);}
 for(const id of SPEL)assert.equal(q(id).spel,true,id);
});
test('friläggningarna i facit har kraft- och momentjämvikt',()=>{
 for(const id of RIT.filter(i=>i.startsWith('4.'))){
  const f=krafter(q(id).s);assert.ok(f.length>=2,id);
  const sx=f.reduce((s,k)=>s+k.v[0],0),sy=f.reduce((s,k)=>s+k.v[1],0);
  const m=f.reduce((s,k)=>s+k.p[0]*k.v[1]-k.p[1]*k.v[0],0);
  assert.ok(Math.abs(sx)<1e-3&&Math.abs(sy)<1e-3,`${id}: kraftsumma ${sx}, ${sy}`);
  assert.ok(Math.abs(m)<0.05,`${id}: moment ${m}`);
  assert.doesNotMatch(q(id).t,/data-force-origin/,`${id}: frågan får inte visa krafterna`);
 }
});
test('magneten bärs av friktionen och normalkraften är förskjuten så att momentet stämmer',()=>{
 const f=krafter(q('4.1321').s);assert.equal(f.length,4);
 const up=f.filter(k=>k.v[1]<0);assert.equal(up.length,1);assert.equal(up[0].p[0],176);
});
test('inga konstanter eller svarsinstruktioner i frågorna',()=>{
 for(const id of [...RIT,...SPEL]){const t=q(id).t.replace(/<svg[\s\S]*?<\/svg>/g,'');
  assert.doesNotMatch(t,/9,82|Svara i|värdesiffr|decimal|lodrät|vågrät|Välj ett alternativ/,id);}
});
