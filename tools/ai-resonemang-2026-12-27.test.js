'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const {execFileSync}=require('node:child_process');
const path=require('node:path');
const src=fs.readFileSync(path.join(__dirname,'..','uppgifterai.js'),'utf8');
const bank=JSON.parse(src.slice(src.indexOf('['),src.lastIndexOf(']')+1));
const cases=Array.from({length:6},(_,i)=>bank.find(t=>t.id==='0.'+(116+i)));

test('AI och data – en situation, tre öppna frågor och specifikt bedömningsstöd',()=>{
  for(const t of cases){
    assert.equal(t.kap,1);assert.equal(t.omr,'ai_data');
    assert.equal(t.t.split(t.spelIntro).length,2,t.id);
    assert.ok(t.t.startsWith(t.spelIntro));
    assert.deepEqual([...t.t.matchAll(/<p>([abc])\)/g)].map(m=>m[1]),['a','b','c']);
    assert.deepEqual([...t.s.matchAll(/Bedömningsstöd för ([ECA])/g)].map(m=>m[1]),['E','C','A']);
    assert.equal((t.s.match(/<strong>Svar:<\/strong>/g)||[]).length,3);
    assert.doesNotMatch(t.t+t.s,/ul-alt|Välj ett alternativ|<ul>/);
    assert.equal(t.poang,'1/1/1');
    assert.deepEqual(t.spelDelar.map(d=>d.traningsniva),[2,3,4]);
  }
});

test('Spelkort – separata följdfrågor, entydig rättning och förklaringar',()=>{
  const keys=[
    [/^62 %/,/detaljer som bara/,/samma nya skyltar/],
    [/Vilka låtar som spelades/,/när hon sov/,/färre exempel/],
    [/snabbt svar/,/dagens beslut/,/motstridiga/],
    [/föräldraledigheten/,/vanligare i den ena/,/med och utan avdrag/],
    [/^10 meningar$/, /hälften/, /samma nya barnröster/],
    [/Kortare väntetid/,/mer sällan/,/persons räkning/]
  ];
  cases.forEach((t,i)=>t.spelDelar.forEach((d,j)=>{
    assert.ok(!d.fraga.includes(t.spelIntro)&&d.fraga.endsWith('?</p>'));
    assert.equal(d.alternativ.length,3);
    assert.equal(new Set(d.alternativ.map(a=>a.txt)).size,3);
    const correct=d.alternativ.filter(a=>a.ratt);
    assert.equal(correct.length,1);
    assert.match(correct[0].txt,keys[i][j],t.id+d.etikett);
    assert.equal(d.rättSvar,correct[0].txt);
    assert.ok(d.alternativ.every(a=>a.kommentar.length>15));
    assert.ok(d.s.includes(d.rättSvar)&&d.ledtrad);
  }));
});

test('Progression – elevkort räknas en gång även med familjer',()=>{
  const rows=execFileSync(process.execPath,[path.join(__dirname,'ai-progression.cjs'),'--familjer'],{encoding:'utf8'}).trim().split('\n');
  const cards=bank.flatMap(t=>t.spelDelar??[t]);
  const counts=[bank.length,cards.length,...[1,2,3,4,5].map(i=>cards.filter(c=>c.traningsniva===i).length)];
  assert.equal(rows.at(-1),'| Totalt | '+counts.join(' | ')+' |');
  assert.equal(rows.filter(r=>r.startsWith('| ↳')).length,new Set(bank.map(t=>t.omr+'|'+t.familj)).size);
});
