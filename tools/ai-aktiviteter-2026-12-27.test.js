'use strict';
const test=require('node:test'), assert=require('node:assert/strict');
const fs=require('node:fs'),vm=require('node:vm');
const context={window:{}};
for(const file of ['strukturai.js','uppgifterai.js'])
  vm.runInNewContext(fs.readFileSync(file,'utf8'),context);
const {BANKAI:bank,OMRAI:areas}=context.window;
const tasks=new Map(bank.map(t=>[t.id,t]));
const check=(prefix,start,expected)=>expected.forEach((value,i)=>{
  const id=prefix+'.'+(start+i), t=tasks.get(id);
  assert.ok(t && areas[t.kap][t.omr],id);
  assert.ok(t.spel && t.självrättning && !t.spelDelar && t.ledtrad,id);
  assert.ok(t.miniräknare===false && t.geogebra===false && [1,2,3].includes(t.traningsniva),id);
  assert.equal(t.rättSvar??t.alternativ.find(a=>a.ratt).txt,value,id);
  for(const a of t.alternativ||[])assert.equal(t.s.split(a.kommentar).length,2,id);
});

test('Tidslinjen, AI och data samt jämförelser i Bias-labbet',()=>{
  assert.equal(tasks.size,bank.length);
  check(0,68,['Vem som är människa','AI tog form som forskningsfält','Ett expertsystem',
    'Att skilja två klasser åt','En period med minskat stöd för AI','Schack',
    'Tolka ledtrådar och svara','Klassificera bilder','Turing föreslår sitt test',
    'Watson vinner Jeopardy','AlphaGo besegrar Lee Sedol','ChatGPT lanseras',
    2012-2011,2016-1997,'AlexNet och Watson','När du pausar låten','Ungefär vilken väg mobilen tog',
    'Filmen spelades till slutet','Ordet hund eller katt','Nya mejl med känt facit',
    'morgon',100*5/(4+5+1),'Lägg till fotbollsartiklar','Modellen kan missgynna kvinnor',
    'Bara kön','Kön påverkade svaret i detta fall','Gruppen med fler uppehåll kan missgynnas',
    8*10,60-40,'Grupp 2']);
  check(0,113,[2,10-7]);
});

test('Grafer och träd – läs kantlistan ur de ritade figurerna',()=>{
  check(0,98,[6,7,4,2,8,2+4+3,6+4+2-(2+1+3),6,'Nod A',2,'Nod C',3,3,4,3-1+2]);
  check(0,115,[3]);
  const edges=['AB BC CD DE EF FA','AB BC CD DE EF FA BE','AB BC CD DE EF FA BG CG EG FG',
    'AB BC CD DE EF FA AG DG','AB3 BC2 CD6 DE1 EF4 FA8','AB2 BC4 CD3 DE5 EF2 FA3',
    'AB6 BC4 CD2 DE3 EF1 FA2','AB BC CD DE EF FA AG BG','AB AC BD BE','AB AC BD BE CF CG',
    'AB AC CF CG','AB AC BD BE CG','AB AC BD CF CG','AB AC BD BE CF CG','AB AC BD BE CF','AB AC BE CF'];
  edges.forEach((e,i)=>{
    const {t,id}=tasks.get('0.'+(i===15?115:98+i));
    const nodes=new Map([...t.matchAll(/<circle cx="(\d+)" cy="(\d+)"[^>]*\/><text [^>]+>([A-G])<\/text>/g)].map(([,x,y,n])=>[[x,y].join(),n]));
    const lines=[...t.matchAll(/<line x1="(\d+)" y1="(\d+)" x2="(\d+)" y2="(\d+)"[^>]*\/>(?:<rect [^>]+\/><text [^>]+>(\d+)<\/text>)?/g)];
    assert.equal(lines.map(([,a,b,c,d,w])=>nodes.get([a,b].join())+nodes.get([c,d].join())+(w||'')).join(' '),e,id);
  });
});

test('Modellval, grannar, regression, k-means, NIM och Q-learning',()=>{
  check(4,162,['Klassificering','Regression','Klustring','Blå',2,30+10*3,2,90-3*5,
    92-85,60-(25+5*8),3,9,(2+4+9)/3,3,1,'Förstärkningsinlärning',4-1,5-3,'Höger']);
});
