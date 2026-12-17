const {test} = require('node:test');
const assert = require('node:assert/strict');
const src = require('node:fs').readFileSync('uppgifterai.js','utf8');
const bank = JSON.parse(src.slice(src.indexOf('['),src.lastIndexOf(']')+1));

test('AI: varje följdfråga har nödvändiga data även när föregående del hoppas över', () => {
  for (const [id,del,krav,svar] of [
    ['1.46','b',[/A har tagits ut/,/barn lagts in/],'Noden B'],
    ['2.36','b',[/ruta Q/],6+3],
    ['2.48','b',[/ruta E2/,/Manhattanavstånd/],1+4],
    ['2.75','c',[/ruta D4/,/Manhattanavstånd/],3+3],
    ['4.40','b',[/4 soltimmar/,/9 tiotal/],9-(1.5*4+2)],
    ['4.81','b',[/3 länkar/,/gratis.*2 gånger/],3+2*2-5],
    ['4.83','b',[/smutsigt/,/nästan slut/,/någon är hemma/],4-5-2-1],
    ['4.84','b',[/Sex elever/,/3 hundralappar/],0.5*6-3+1],
    ['4.93','b',[/molnigt/,/inte regn/],1-2>=0?1:0],
  ]) {
    const q = bank.find(q=>q.id===id);
    const d = q.spelDelar.find(d=>d.etikett===del);
    for(const re of krav) assert.match(d.fraga,re,id+del);
    assert.equal(d.rättSvar,svar,id+del);
    assert.ok(q.spelIntro && d.s && d.självrättning,id+del);
  }
  for(const q of bank) for(const d of q.spelDelar || [])
    assert.doesNotMatch(d.fraga,/har den rutan\?|för samma mejl\?|i den situationen\?|först i kön då\?/i,q.id+d.etikett);
});

const kort = new Map(bank.flatMap(q=>(q.spelDelar||[]).map(d=>[q.id+d.etikett,{q,d}])));
test('Arbetstabellen finns kvar men frågan i spelet gäller bara det som rättas',()=>{
  for (const [id,re] of Object.entries({
    '1.04a':/ordning tar BFS ut noderna/, '1.05a':/ordning tar DFS ut noderna/,
    '1.13a':/BFS ut rutorna.*A1/, '1.21a':/FIFO-kön respektive stacken.*T/,
    '1.23a':/BFS ut noderna/, '1.29a':/DFS ut noderna/,
    '2.21a':/ordning.*f\(n\) för varje nod/, '2.30b':/A\* ut noderna.*M/,
    '2.32a':/g\(n\), h\(n\) och f\(n\).*P, Q och R/, '2.33a':/öppna listan.*A2/
  })){
    const {q,d}=kort.get(id);
    assert.match(q.t,/Fyll i tabellen/,id);
    assert.match(d.fraga,re,id);
    assert.match(d.fraga,/tabellen som stöd[\s\S]*<table/,id);
    assert.doesNotMatch(d.fraga,/Fyll i tabellen/i,id);
  }
});

test('Startvärden och ändringar framgår även utan föregående svar',()=>{
  for(const [id,re,svar] of [
    ['1.22b',/står A först.*från och med A/,'A, B, C, D, E, F'],
    ['1.28a',/stacken efter det sista steget/,'A, C, F'],
    ['2.32b',/P, Q och R.*högst/,'Rutan R'],
    ['3.52c',/L1 ändras från 3 till 8/,Math.max(Math.min(8,6),Math.min(5,7))],
    ['4.49b',/w = 2,5/,3.75],['4.54d',/w = 8/,7],
    ['4.71b',/8 och 9.*startcentrum.*9/,(8+9)/2],
    ['4.72d',/andra tilldelningen.*1 och 2.*C1/,(1+2)/2],
    ['4.85b',/övre figuren.*−6.*−4.*nedan/,2+3-4],
    ['4.90b',/z = 1/,1],['4.92b',/z = 5/,5],['4.95b',/h = 3/,7]
  ]){
    const {d}=kort.get(id);
    assert.match(d.fraga,re,id);
    assert.equal(d.rättSvar,svar,id);
  }
});

test('Fristående begreppsfrågor visas utan den föregående beräkningens figur',()=>{
  for(const id of ['3.70c','4.10c','4.46c','4.68c','4.80c','4.88d','4.95c']){
    const {q,d}=kort.get(id);
    assert.equal(q.spelDelar.at(-1),d,id);
    assert.equal(d.kgFristaende,true,id);
    assert.equal(d.t,d.fraga,id);
    assert.doesNotMatch(d.t,/<svg|<table|figuren|tabellen/,id);
  }
});

test('Ledtrådar fungerar utan tidigare svar',()=>{
  for(const [id,{d}] of kort)
    assert.doesNotMatch(d.ledtrad||'',/förra frågan|föregående frågorna|svaren i a\)|från [ab]\)|vägarna ovan/i,id);
  for(const id of ['2.113c','2.114c','2.115c','2.116c']){
    const {q,d}=kort.get(id);
    const [given,billigast]=q.rättSvar;
    assert.ok(d.ledtrad.includes('kostar '+given+' och den billigaste kostar '+billigast+'.'),id);
    assert.equal(d.rättSvar,given-billigast,id);
  }
});

test('Markerade alternativ motsvarar exakt de svar som eleven får rätt för',()=>{
  for(const [id,{d}] of kort){
    if(!d.alternativ?.length) continue;
    const markerade=d.alternativ.filter(x=>x.ratt).map(x=>x.txt);
    assert.deepEqual(markerade.sort(),[].concat(d.rättSvar).sort(),id);
  }
});
