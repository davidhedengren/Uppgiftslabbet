// Förmågegranskning, tredje omgången 2026-12-02: modellering och problemlösning på E-nivå.
// Logg: agent/MATEMATIK_FORMAGOR_2026-12-02.md. Besluten: tools/fixtures/matematik-formagor-2026-12-02.json
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('fs'),vm=require('vm');
const FIL={ma1:['uppgifterma1.js','BANKMA1'],ma2:['uppgifterma2.js','BANKMA2'],mato1:['uppgiftermato1.js','BANKMATO1'],mato2:['uppgiftermato2.js','BANKMATO2'],matf1:['uppgiftermatf1.js','BANKMATF1']};
const AB={B:'begrepp',P:'procedur',R:'resonemang',M:'modellering',PL:'problemlösning',K:'kommunikation'};
const BESLUT=JSON.parse(fs.readFileSync('tools/fixtures/matematik-formagor-2026-12-02.json','utf8'));
// Fjärde omgången (2026-12-04) bedömer alla förmågor igen; uppgifter som den har beslutat om kontrolleras där i stället.
const SENARE=(()=>{try{return JSON.parse(fs.readFileSync('tools/fixtures/matematik-formagor-2026-12-04.json','utf8'));}catch(_){return {};}})();
// 2026-12-17: kort som skrevs om helt i dubblettpassen 2026-12-16/17 (ny fråga, samma id). Förmågorna gäller den nya texten.
const OMSKRIVNA={mato1:{'3.1055':'P/R','3.971':'B/P','3.1016':'M/R','3.1048':'M/PL','3.1080':'M/R','3.1091':'P','3.912':'P'}};
const SENARE_MA1=JSON.parse(fs.readFileSync('tools/fixtures/matematik-formagor-ma1-2026-12-04.json','utf8'));
const bank=b=>{const c={window:{}};vm.runInNewContext(fs.readFileSync(FIL[b][0],'utf8'),c);return c.window[FIL[b][1]]||Object.values(c.window)[0];};
for(const [b,dec] of Object.entries(BESLUT)) test(`${b}: förmågorna enligt granskningen 2026-12-02`,()=>{
  const B=new Map(bank(b).map(q=>[q.id,q]));
  for(let [id,kod] of Object.entries(dec)){
    if(SENARE[b]&&id in SENARE[b]) continue;
    const q=B.get(id);assert.ok(q,id);
    if(OMSKRIVNA[b]?.[id]) kod=OMSKRIVNA[b][id];
    // Ma1-granskningen 2026-12-04 (matematik-formagor-ma1-2026-12-04.json) får bara lägga till taggar, t.ex.
    // resonemang på 7.164 (”Härled villkoret”). Kontrollera att beslutet från 12-02 finns kvar.
    if(SENARE_MA1[b]?.[id]){ for(const x of kod.split('/')) assert.ok(q.formaga.includes(AB[x]),id); continue; }
    assert.deepEqual([...q.formaga].sort(),kod.split('/').map(x=>AB[x]).sort(),id);
  }
});
test('Exempel: receptomräkning och given modell är procedur, formulerad modell är modellering (Ma1)',()=>{
  const B=new Map(bank('ma1').map(q=>[q.id,q]));
  assert.deepEqual([...B.get('0.824').formaga],['procedur']);          // förhållande i recept
  assert.deepEqual([...B.get('3.245').formaga],['procedur']);          // rak amortering
  assert.ok(B.get('2.135').formaga.includes('modellering'));      // linjär modell ur två mätvärden
  assert.ok(B.get('6.27').formaga.includes('modellering'));       // modellens giltighet
  assert.ok(B.get('1.1193').formaga.includes('problemlösning'));  // behölls 2026-11-24
});
