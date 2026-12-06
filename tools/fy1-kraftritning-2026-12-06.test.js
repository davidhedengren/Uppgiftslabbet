// Fy1 kapitel 4: ritkort där eleven sätter ut krafter (2026-12-06, omgång 16). Logg: agent/FY1_KRAFTRITNING_2026-12-06.md.
// Korten är bara för papper (spel false). Friläggningarna i facit kontrolleras fysikaliskt (FELMONSTER 2026-10-25):
// jämvikt ger kraftsumma och moment noll (tolerans 0,5 px² för avrundningen i data-attributen), acceleration ger moment noll kring tyngdpunkten och kraftsumma i
// accelerationens riktning, och kraft–motkraft är lika stora och motriktade.
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('fs'),vm=require('vm'),path=require('path');
const c={window:{}};vm.runInNewContext(fs.readFileSync(path.join(__dirname,'../uppgifter.js'),'utf8'),c);
const q=id=>c.window.BANK.find(x=>x.id===id);
const OMR={'4.1326':'newton2','4.1327':'newton2','4.1328':'newton2','4.1329':'newton3','4.1330':'newton3','4.1331':'newton3',
 '4.1332':'normalkraft','4.1333':'normalkraft','4.1334':'normalkraft','4.1335':'friktion','4.1336':'friktion','4.1337':'friktion',
 '4.1338':'lutande_plan','4.1339':'lutande_plan','4.1340':'lutande_plan','4.1341':'fjadrar','4.1342':'fjadrar','4.1343':'fjadrar',
 '4.1344':'moment','4.1345':'moment','4.1346':'moment'};
const JAMVIKT=['4.1329','4.1332','4.1333','4.1334','4.1335','4.1336','4.1337','4.1339','4.1340','4.1341','4.1342','4.1344','4.1345','4.1346'];
const krafter=s=>[...s.matchAll(/data-force-origin="([^"]+)" data-force-vector="([^"]+)"/g)].map(m=>({p:m[1].split(',').map(Number),v:m[2].split(',').map(Number)}));
const summa=f=>[f.reduce((s,k)=>s+k.v[0],0),f.reduce((s,k)=>s+k.v[1],0)];
const moment=(f,px,py)=>f.reduce((s,k)=>s+(k.p[0]-px)*k.v[1]-(k.p[1]-py)*k.v[0],0);
const rad=g=>g*Math.PI/180;

test('ritkorten finns i rätt område och visas bara i Uppgiftslabbet',()=>{
 for(const[id,omr]of Object.entries(OMR)){const u=q(id);assert.ok(u,id);assert.equal(u.omr,omr,id);assert.equal(u.kap,4,id);
  assert.equal(u.spel,false,id);assert.equal(u.självrättning,false,id);assert.equal(u.svarstyp,'resonemang',id);assert.equal(u.rättSvar,null,id);
  assert.doesNotMatch(u.t,/data-force-origin/,`${id}: frågan får inte visa krafterna`);}
});
test('friläggningar vid jämvikt har kraft- och momentjämvikt',()=>{
 for(const id of JAMVIKT){const f=krafter(q(id).s);assert.ok(f.length>=2,id);
  const[sx,sy]=summa(f);assert.ok(Math.abs(sx)<1e-3&&Math.abs(sy)<1e-3,`${id}: kraftsumma ${sx}, ${sy}`);
  assert.ok(Math.abs(moment(f,f[0].p[0],f[0].p[1]))<0.5,`${id}: moment ${moment(f,f[0].p[0],f[0].p[1])}`);}
});
test('vid acceleration pekar kraftsumman åt accelerationens håll och momentet kring tyngdpunkten är noll',()=>{
 for(const[id,riktning]of [['4.1326',[0,-1]],['4.1327',[-Math.cos(rad(18)),Math.sin(rad(18))]],['4.1328',[Math.cos(rad(20)),-Math.sin(rad(20))]],
  ['4.1338',[-Math.cos(rad(20)),Math.sin(rad(20))]],['4.1343',[-1,0]]]){
  const f=krafter(q(id).s),tp=f[0].p;
  assert.equal(f[0].v[0],0,`${id}: första kraften är tyngdkraften`);assert.ok(f[0].v[1]>0,id);
  assert.ok(Math.abs(moment(f,tp[0],tp[1]))<0.5,`${id}: moment kring tyngdpunkten ${moment(f,tp[0],tp[1])}`);
  const[sx,sy]=summa(f);const L=Math.hypot(sx,sy);assert.ok(L>5,`${id}: kraftsumman ska inte vara noll`);
  assert.ok(Math.abs(sx/L*riktning[1]-sy/L*riktning[0])<1e-3&&sx*riktning[0]+sy*riktning[1]>0,`${id}: kraftsummans riktning ${sx}, ${sy}`);}
});
test('kraft och motkraft är lika stora och motriktade',()=>{
 const k=krafter(q('4.1330').s);assert.deepEqual(k.map(x=>x.v),[[80,0],[-40,0],[40,0]]);
 const t=krafter(q('4.1331').s).map(x=>x.v[0]);assert.deepEqual(t,[100,-60,60,-35]);
 assert.ok(t[0]>-t[1]&&t[2]>-t[3],'traktorn och släpet accelererar framåt');
 const s=krafter(q('4.1337').s);const n2=s.filter(x=>Math.abs(x.v[1])===50&&x.v[0]===0&&x.p[0]===190&&[90,200].includes(x.p[1]));
 assert.equal(n2.length,2);assert.equal(n2[0].v[1],-n2[1].v[1]);
});
test('bilens och husvagnens normalkrafter är störst där momentet kräver det',()=>{
 const b=krafter(q('4.1334').s).filter(x=>x.v[1]<0);assert.ok(-b[1].v[1]>-b[0].v[1],'framhjulen bär mest');
 const h=krafter(q('4.1335').s).filter(x=>x.v[1]<0);assert.ok(-h[1].v[1]>-h[0].v[1],'hjulet i lä bär mest');
});
test('lutande plan, fjädrar och moment: krafterna har rätt riktning och storlek',()=>{
 const bil=krafter(q('4.1339').s),fr=bil.filter(x=>x.v[0]>0&&x.v[1]<0&&Math.abs(x.v[1]/x.v[0]-Math.tan(rad(-12)))<1e-3);
 assert.equal(fr.length,1,'en friktionskraft uppför backen');assert.deepEqual(fr[0].p,bil[2].p,'friktionen verkar vid bakhjulen');
 const g=krafter(q('4.1344').s);assert.ok(g[1].v[1]>g[0].v[1],'Bo trycker mest');
 const k=krafter(q('4.1345').s);assert.ok(-k[1].v[1]<k[0].v[1],'handens kraft är mindre än tyngdkraften');
 const sk=krafter(q('4.1346').s),N=sk[3];assert.ok(N.p[0]>225&&N.p[0]<250,`normalkraften nära främre kanten: ${N.p[0]}`);
 const t=krafter(q('4.1343').s).filter(x=>x.v[1]===0);assert.equal(t.length,2);assert.ok(t.every(x=>x.v[0]<0),'båda fjäderkrafterna åt vänster');
});
test('inga konstanter, svarsinstruktioner eller förbjudna ord i frågorna',()=>{
 for(const id of Object.keys(OMR)){const t=q(id).t.replace(/<svg[\s\S]*?<\/svg>/g,'');
  assert.doesNotMatch(t,/9,82|Svara i|värdesiffr|decimal|lodrät|vågrät|Välj ett alternativ|Bestäm/,id);}
});
