// Omgång 200: storheterna har namn och enhet.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray)};
const B={ma1:las('uppgifterma1'),mato1:las('uppgiftermato1'),mato2:las('uppgiftermato2')},K=(k,id)=>B[k].find(q=>q.id===id);
test('ingen fråga handlar om "en storhet" eller "en mängd" utan namn',()=>{
  for(const k in B) for(const q of B[k]) if(!q.historisk) assert.doesNotMatch(q.t,/(^|[>.] ?)En (periodisk )?(storhet|mängd) (beskrivs|ökar|minskar|minskas|växer|är \d)|per tidsenhet\?|efter \\\(t\\\) tidsenheter/,k+q.id);
});
test('svaren stämmer med potensfunktionerna',()=>{
  const v=(id,x)=>assert.ok(Math.abs(K('ma1',id).rättSvar-x)<1e-9,id);
  v('2.362',2**2); v('2.363',2**3); v('2.364',4**.5); v('2.365',1.5**2); v('2.413',20*1.5**2); v('2.415',9*4**.5); v('2.416',30/3); v('2.412',92*.92);
  assert.deepEqual(['2.413','2.415','2.416','2.412'].map(i=>K('ma1',i).svarEnhet),['N','km','min','%']);
});
test('enheterna står också på delkorten',()=>{
  const m=K('ma1','6.64'); assert.deepEqual([...m.svarEnhet],[null,'h']); for(const d of m.spelDelar) assert.match(d.t,/mg efter \\\(t\\\) timmar/);
  const r=K('mato2','3.136'); assert.match(r.spelIntro||r.spelDelar[0].t,/liter per timme/); assert.doesNotMatch(JSON.stringify([r.t,r.s,r.spelDelar]),/enheter/);
  assert.equal(K('mato1','3.414').svarEnhet,'kr'); assert.equal(K('mato1','3.785').svarEnhet,'liter');
});
