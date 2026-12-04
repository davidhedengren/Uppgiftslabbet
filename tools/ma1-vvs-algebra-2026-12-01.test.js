// Lärarens repetitionsblad i algebra för Ma1a (VVS & ventilation), 2026-12-01. Logg: agent/MA1_VVS_ALGEBRA_2026-12-01.md
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('fs'),vm=require('vm');
const c={window:{}};vm.runInNewContext(fs.readFileSync('uppgifterma1.js','utf8'),c);
const B=c.window.BANKMA1;
const ny=B.filter(q=>q.kallaBlad&&q.kallaBlad.prov.startsWith('Repetition algebra VVS'));
const hitta=(slut,blad,nr)=>ny.find(q=>q.kallaBlad.prov.endsWith(slut)&&q.kallaBlad.blad===blad&&q.kallaBlad.uppgift===nr);

test('189 uppgifter i Ma1a kapitel 1 med sammanhängande ID:n',()=>{
  assert.equal(ny.length,189);
  ny.forEach((q,i)=>{assert.equal(q.id,`1.${1705+i}`);assert.deepEqual(Array.from(q.kurs),['1a']);assert.equal(q.kap,1);});
  assert.equal(ny.filter(q=>q.kallaBlad.prov.endsWith('grund')).length,134);
  // Blad 4 uppgift 3 i C–A-bladen är samma som grund ”Lösa problem med ekvationer” 12 och ingår inte.
  assert.equal(hitta('C–A','Blad 4 – Mönster, formler och problemlösning',3),undefined);
});

test('Nivå, träningsnivå, facit och ledtråd finns för uppgifter och delkort',()=>{
  const tn={E:[1,2],C:[3,3],A:[4,5]};
  for(const q of ny){
    assert.match(q.s,/facit-rubrik/,q.id);assert.match(q.s,/facit-svar/,q.id);assert.ok(q.ledtrad.length>20,q.id);
    if(!q.spelDelar){const [lo,hi]=tn[q.niva];assert.ok(q.traningsniva>=lo&&q.traningsniva<=hi,q.id);continue;}
    for(const d of q.spelDelar){
      const [lo,hi]=tn[d.niva];assert.ok(d.traningsniva>=lo&&d.traningsniva<=hi,q.id+d.etikett);
      assert.match(d.s,/facit-rubrik/,q.id+d.etikett);assert.ok(d.ledtrad.length>10,q.id+d.etikett);
      assert.ok(d.t.length>q.t.indexOf('<div class="deluppgifter"')*0.5,q.id+d.etikett);
    }
  }
});

test('Rubrikerna är skrivna för uppgiften, inte allmänna mallfraser',()=>{
  for(const q of ny) for(const s of [q.s,...(q.spelDelar||[]).map(d=>d.s)])
    for(const r of s.match(/<p class="facit-rubrik">[^<]*/g)) assert.doesNotMatch(r,/>(Steg \d|Förenkla|Lös ekvationen|Svar|Kontroll|Kontrollera|Multiplicera först)$/,q.id);
});

test('Lärarfacitens skrivfel finns inte kvar',()=>{
  for(const q of ny) for(const x of [q.t,q.s,...(q.spelDelar||[]).map(d=>d.s)]) assert.doesNotMatch(x,/x\^\{[23]y/,q.id);
  assert.equal(hitta('grund','Uttryck med parenteser',4).rättSvar[3],'7-3x^3y^2+6xy^3');
  assert.equal(hitta('grund','Multiplikation av flera parenteser',9).rättSvar,'9x^2-3xy-3x^2y+xy^2');
  assert.equal(hitta('C–A','Blad 2 – Parenteser och faktorisering',9).rättSvar,'3x^2-3xy-x^2y+xy^2');
  assert.match(hitta('C–A','Blad 2 – Parenteser och faktorisering',10).t,/6x\^2y-9xy/);
});

test('Plåtdetaljen (grund, lösa problem 4) går ihop geometriskt',()=>{
  const q=hitta('grund','Lösa problem med ekvationer',4);
  // överkant 4, sned sida 10, lodrät sida x, underkant 2x; omkrets 32 ger x = 6
  const x=6;assert.equal(4+10+x+2*x,32);assert.equal(Math.hypot(2*x-4,x),10);
  assert.equal(q.rättSvar[0],'3x+14');assert.equal(q.rättSvar[1],12);
});

test('Miniräknare enligt lärarens märkning och decemberbeslutet om produkter och flerstegsberäkningar',()=>{
  const med=Array.from(ny.filter(q=>q.miniräknare)).map(q=>q.kallaBlad.blad+' '+q.kallaBlad.uppgift).sort();
  assert.deepEqual(med,['Blad 4 – Mönster, formler och problemlösning 1','Blad 4 – Mönster, formler och problemlösning 7','Blad 4 – Mönster, formler och problemlösning 8',
    'Formler 11','Formler 12','Formler 13','Formler 14','Formler 15','Formler 17','Formler 9',
    'Förenkla och tolka uttryck 15','Lösa ekvationer 14','Lösa ekvationer 18','Lösa ekvationer 5','Lösa ekvationer 7',
    'Lösa problem med ekvationer 3','Lösa problem med ekvationer 5','Mönster och talföljder 2','Uppgifter på C–A-nivå 14']);
  assert.ok(ny.every(q=>q.geogebra===false));
});
