'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const src = fs.readFileSync('uppgifterai.js','utf8');
const bank = JSON.parse(src.slice(src.indexOf('['),src.lastIndexOf(']')+1));
const task = n => bank.find(t => t.id === '4.'+n);
const answer = n => task(n).rättSvar ?? task(n).alternativ.find(x => x.ratt).txt;

test('SCEN – fristående kort på nivå 1–3, ett svar och stöd för huvudräkning', () => {
  for (let n=112; n<=161; n++) {
    const t = task(n);
    assert.ok(t.spel && t.självrättning && !t.spelDelar && t.ledtrad, t.id);
    assert.ok([1,2,3].includes(t.traningsniva), t.id);
    assert.equal(t.miniräknare, false);
    assert.equal(t.geogebra, false);
    if (t.alternativ) assert.equal(t.alternativ.filter(x=>x.ratt).length,1,t.id);
    assert.ok(t.s.includes('<strong>Svar:</strong> '+String(answer(n)).replace('-','−')),t.id);
  }
});

test('SCEN – beslutsträd, datakvalitet och huspriser', () => {
  const values = start => (v,i)=>assert.equal(answer(start+i),v,task(start+i).id);
  ['Bits','Bits inte','Bits','Bits inte',2,2,2,3,4,2,'Roten',2,4,'Formen','Nej',
    13-11,1,6-1,Math.min(5,2),12-(13-3)].forEach(values(112));
  const price = (area,rooms)=>500+20*area+100*rooms;
  ['Bilder tagna på natten','Elever som cyklar','Låt nya personer med olika dialekter läsa samma text',
    'Byt etiketten till ”katt”','Den som visar reglerna',2/10*100,price(100,4),
    price(100,5)-price(100,3),2300-price(80,3),(2700-price(90,0))/100].forEach(values(152));
});

test('SCEN – strikt gräns vid 50 %, även i jämförelsen med facit', () => {
  for (let n=132;n<=139;n++) {
    const num = s => Number(s.replace(',','.'));
    const p = num(task(n).t.match(/ (?:är|sannolikheten) (\d+(?:,\d+)?)/)[1]);
    const limit = num(task(n).t.match(/högre än (\d+(?:,\d+)?)/)[1]);
    assert.equal(answer(n),Number(p>limit),task(n).id);
  }
  assert.equal(answer(140),0.8*100);
  assert.equal(answer(141),[30,50,55,70,90].filter(x=>x>50).length);
  for (let n=142;n<=149;n++) {
    const text=task(n).t;
    // Språkgranskningen 2026-12-23: en tabellrad per fall med nummer, sannolikhet (%) och verkligt svar.
    const rows=[...text.split('<tbody>')[1].matchAll(/<tr><td>\d+<\/td><td>(\d+)<\/td><td>(ja|nej)<\/td><\/tr>/g)];
    const pred=rows.map(r=>Number(r[1])>50);
    const truth=rows.map(r=>r[2]==='ja');
    assert.equal(pred.length,truth.length);
    const right=pred.filter((v,i)=>v===truth[i]).length;
    const count=(a,b)=>pred.filter((v,i)=>v===a && truth[i]===b).length;
    const expected=[right,pred.length-right,right,count(false,true),count(true,false),
      count(true,true),100*right/pred.length,100*right/pred.length];
    assert.equal(answer(n),expected[n-142],task(n).id);
  }
  assert.equal(answer(150),[45,60,70,90].filter(p=>p>50 && p<=70).length);
  assert.equal(answer(151),[40,50,80].filter(p=>p>30 && p<=50).length);
});

test('SCEN – beslutsträden är ritade, och facit hänvisar inte till numrerade frågor', () => {
  for (let n=112; n<=121; n++) {
    const t = task(n);
    assert.equal((t.t.match(/<svg/g)||[]).length, 1, t.id);
    assert.ok(!/gå till fråga|[Ff]råga \d/.test(t.t + t.s + JSON.stringify(t.alternativ||[])), t.id);
  }
  assert.match(task(112).t, /aria-label="Beslutsträd\. Är munnen öppen\?/);
  assert.match(task(118).t, /aria-label="Beslutsträd\. Är ytan under 80 m²\?/);
});
