'use strict';
// Ma1 representationer, 2026-12-15: ”Rita grafen” från en given värdetabell (2.797–2.804).
// Skript: tools/ma1-rita-graf-fran-tabell-2026-12-15.py, logg: agent/MA1_RITA_GRAF_FRAN_TABELL_2026-12-15.md
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const context = {window:{}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname,'../uppgifterma1.js'),'utf8'),context);
const bank = JSON.parse(JSON.stringify(context.window.BANKMA1));
const byId = new Map(bank.map(t=>[t.id,t]));
const ids = Array.from({length:8},(_,i)=>'2.'+(797+i));
const tabell = h => {
  const rader=[...h.matchAll(/<tr>([\s\S]*?)<\/tr>/g)].map(m=>[...m[1].matchAll(/<td>([^<]*)<\/td>/g)].map(x=>+x[1].replace('−','-').replace(',','.')));
  return rader.slice(0,2);
};
// [lutning, m] för linjen y = kx + m
const LINJE = {'2.797':[1,1],'2.798':[1,-1],'2.799':[-2,8],'2.800':[2,4],'2.801':[2,-3],'2.802':[0,3],'2.803':[-10,100],'2.804':[0.3,0]};
const SVAR = {'2.799':'3 liter','2.800':'Efter 2,5 dagar','2.801':'\\(y=0\\)','2.803':'Efter 3 timmar är 70 %','2.804':'7,5 km'};

test('åtta ritkort på nivå 1–2 i representationer, för papper', () => {
  for (const id of ids) {
    const t = byId.get(id);
    assert.ok(t, id);
    assert.equal(t.omr, 'representationer');
    assert.equal(t.svarstyp, 'figur');
    assert.equal(t.självrättning, false);
    assert.equal(t.spel, false);
    assert.ok([1,2].includes(t.traningsniva), id);
    assert.match(t.t, /Rita (grafen|linjen)/);
    assert.match(t.ledtrad, /<p>.{20,}<\/p>/);
  }
});

test('frågan har värdetabell och tomt rutnät, facit har punkterna och linjen', () => {
  for (const id of ids) {
    const t = byId.get(id), [k, m] = LINJE[id];
    const [xs, ys] = tabell(t.t);
    assert.ok(xs.length >= 4, id);
    xs.forEach((x,i)=>assert.ok(Math.abs(k*x+m-ys[i])<1e-9, id+' punkt '+x));
    assert.match(t.t, /<svg/);
    assert.doesNotMatch(t.t, /#b2371a|<circle/, id+': rutnätet i frågan ska vara tomt');
    assert.match(t.s, /#b2371a/);
    assert.ok((t.s.match(/<circle/g)||[]).length >= xs.length, id);
    assert.match(t.s, /facit-steglista/);
    assert.doesNotMatch(t.t+t.s, /<p><\/p>|stroke-dasharray|axeln-axeln/);
  }
});

test('avläsningarna stämmer med linjen och svarsenheterna med delarna', () => {
  for (const [id, svar] of Object.entries(SVAR)) assert.ok(byId.get(id).s.includes('<strong>Svar:</strong> '+svar), id);
  assert.deepEqual(byId.get('2.799').svarEnhet, ['', 'liter']);
  assert.deepEqual(byId.get('2.803').svarEnhet, ['', '%', 'h']);
  assert.equal(8-2*2.5, 3); assert.equal((9-4)/2, 2.5); assert.equal(2*1.5-3, 0);
  assert.equal(100-10*3, 70); assert.equal(100/10, 10); assert.equal(0.3*25, 7.5);
});
