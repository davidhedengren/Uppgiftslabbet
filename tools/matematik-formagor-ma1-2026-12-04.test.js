// Förmågegranskning, Ma1 2026-12-04: resonemang och övriga förmågor i Ma1.
// Logg: agent/MATEMATIK_FORMAGOR_2026-12-04.md. Besluten: tools/fixtures/matematik-formagor-ma1-2026-12-04.json
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('fs'),vm=require('vm');
const AB={B:'begrepp',P:'procedur',R:'resonemang',M:'modellering',PL:'problemlösning',K:'kommunikation'};
const BESLUT=JSON.parse(fs.readFileSync('tools/fixtures/matematik-formagor-ma1-2026-12-04.json','utf8'));
const c={window:{}};vm.runInNewContext(fs.readFileSync('uppgifterma1.js','utf8'),c);
const B=new Map(c.window.BANKMA1.map(q=>[q.id,q]));

test('ma1: förmågorna enligt granskningen 2026-12-04',()=>{
  assert.ok(Object.keys(BESLUT.ma1).length>=490);
  for(const [id,kod] of Object.entries(BESLUT.ma1)){
    const q=B.get(id);assert.ok(q,id);
    assert.deepEqual([...q.formaga].sort(),kod.split('/').map(x=>AB[x]).sort(),id);
  }
});

test('Exempel: resonemang kräver en motivering, en bedömning eller en granskning',()=>{
  const har=(id,f)=>B.get(id).formaga.includes(f);
  assert.ok(!har('0.673','resonemang'));   // prefix som lästs fel: hur många gånger för stor
  assert.ok(!har('5.496','resonemang'));   // vilket r-värde är starkast: begrepp
  assert.ok(!har('1.985','resonemang') && har('1.985','problemlösning'));   // textproblem på C-nivå
  assert.ok(har('0.62','resonemang'));     // Hugo räknar fel: vilket är felet
  assert.ok(har('1.245','resonemang'));    // bedöm svar och motivering
  assert.ok(har('5.82','resonemang'));     // varför slutsatsen om fartkamerorna är osäker
  assert.ok(har('1.1838','resonemang'));   // c) Motivera ditt svar
  assert.ok(har('1.466','resonemang'));    // beslut från 2026-12-02 står kvar
});

test('Ma1 har inga taggar utanför de sex förmågorna',()=>{
  for(const q of B.values()){
    assert.ok(Array.isArray(q.formaga) && q.formaga.length, q.id);
    for(const f of q.formaga) assert.ok(Object.values(AB).includes(f), q.id+' '+f);
  }
});
