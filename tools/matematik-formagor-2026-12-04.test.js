// Förmågegranskning, fjärde omgången 2026-12-04: alla förmågor i varje uppgift (med andra språkgenomläsningen).
// Logg: agent/SPRAK_FORMAGOR_ANDRA_2026-12-04.md. Besluten: tools/fixtures/matematik-formagor-2026-12-04.json
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('fs'),vm=require('vm');
const FIL={ma1:['uppgifterma1.js','BANKMA1'],ma2:['uppgifterma2.js','BANKMA2'],mato1:['uppgiftermato1.js','BANKMATO1'],mato2:['uppgiftermato2.js','BANKMATO2'],matf1:['uppgiftermatf1.js','BANKMATF1']};
const AB={B:'begrepp',P:'procedur',R:'resonemang',M:'modellering',PL:'problemlösning',K:'kommunikation'};
const BESLUT=JSON.parse(fs.readFileSync('tools/fixtures/matematik-formagor-2026-12-04.json','utf8'));
const bank=b=>{const c={window:{}};vm.runInNewContext(fs.readFileSync(FIL[b][0],'utf8'),c);return c.window[FIL[b][1]]||Object.values(c.window)[0];};
for(const [b,dec] of Object.entries(BESLUT)) test(`${b}: förmågorna enligt granskningen 2026-12-04`,()=>{
  const B=new Map(bank(b).map(q=>[q.id,q]));
  for(const [id,kod] of Object.entries(dec)){
    const q=B.get(id);assert.ok(q,id);
    assert.deepEqual([...q.formaga].sort(),kod.split('/').map(x=>AB[x]).sort(),id);
  }
});
test('Exempel: resonemang bara där en motivering efterfrågas, bevis kräver också procedur (Ma2)',()=>{
  const B=new Map(bank('ma2').map(q=>[q.id,q]));
  assert.deepEqual([...B.get('1.244').formaga],['procedur']);              // bestäm k, ingen motivering
  assert.ok(B.get('1.331').formaga.includes('procedur')&&B.get('1.331').formaga.includes('resonemang'));
  assert.ok(B.get('1.1096').formaga.includes('problemlösning'));           // behölls 2026-11-24
});
