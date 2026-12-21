'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs'), path = require('node:path'), vm = require('node:vm');
const ctx = {window: {}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), ctx);
const bank = JSON.parse(JSON.stringify(ctx.window.BANKMATO1)).filter(t => t.omr === 'deriverbarhet');
const q = id => {const t = bank.find(t => t.id === id); assert.ok(t, id); return t;};
const flerval = '3.816,3.1158,3.1160,3.1161,3.1164,3.1209,3.1211,3.1212,3.1214,3.1384,3.1385,3.1388,3.1390,3.1393,3.1395,3.1398,3.1400,3.1404,1.1442,3.1536,3.1537,3.1539,3.1543,3.1547,3.1550,3.1553,3.1555,1.1516,1.1666'.split(',');
const berörda = flerval.concat('1.483,1.1502,1.1670,3.1383,3.1386,3.1532,3.1533,3.1534,3.1538,3.1286'.split(','));
const nivå2 = '1.483 1.1502 1.1670 3.1383 3.1532 3.1533 3.1534 3.1538 3.1539'.split(' ');

test('39 frågor i rätt spår, med fråga även efter formeln och med befintliga hjälpmedel', () => {
  assert.equal(new Set(berörda).size, 39);
  for (const id of berörda) {
    const t = q(id);
    assert.ok(t.spel && t.självrättning, id);
    assert.deepEqual(t.kurs, ['3.1160','3.1211','3.1214'].includes(id) ? ['1c'] : ['1b','1c'], id);
    assert.match(t.t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /Bestäm|\?/, id);
    assert.equal(t.miniräknare, ['3.1209','3.1211','3.1212','3.1214'].includes(id), id);
    assert.equal(t.geogebra, false, id);
    assert.doesNotMatch(t.t + t.s, /<p>\s*<\/p>/, id);
    assert.match(t.s, /facit-svar/, id);
  }
  assert.match(q('3.816').t, /Bestäm .*\\lim_\{x\\to1\}/);
  for (const id of ['3.1384','3.1388','3.1404','1.1442','3.1550']) assert.equal(q(id).visaAlternativ, true, id);
});

test('Val av uttryck före beräkning på nivå 2, även i båda delarna av 1.1502', () => {
  for (const id of nivå2) {
    const t = q(id);
    assert.deepEqual([t.traningsniva,t.arbetsinsats,t.niva], [2,2,'E'], id);
    assert.match(t.t, /\\begin\{cases\}.*&amp;.*\\\\.*&amp;.*\\end\{cases\}/, id);
  }
  const par = q('1.1502');
  assert.deepEqual(par.rättSvar, [3**2-4,3+1]);
  assert.equal(par.spelDelar.length, 2);
  par.spelDelar.forEach((d,i) => {
    assert.equal(d.traningsniva, 2);
    assert.ok(par.t.startsWith(par.spelIntro) && par.t.includes(d.fraga) && par.s.includes(d.s));
    assert.ok(d.fraga.includes(i ? 'höger' : 'vänster'));
    assert.equal(d.miniräknare ?? par.miniräknare, false);
    assert.equal(d.geogebra ?? par.geogebra, false);
  });
  assert.equal(q('1.483').rättSvar, 2*2+1);
  assert.equal(q('1.1670').rättSvar, (-3)**3+1);
  assert.equal(q('3.1383').rättSvar, 2);
  assert.equal(q('3.1532').rättSvar, 3);
  assert.deepEqual(q('3.1533').rättSvar, [-6,4]);
  assert.equal(q('3.1534').rättSvar, 1**2+1-1);
  assert.equal(q('3.1538').rättSvar, 3);
});

test('Rätt och fel alternativ har egna förklaringar i Deriverbarhet', () => {
  for (const t of bank.filter(t => t.alternativ?.length)) {
    for (const a of t.alternativ) assert.ok(a.kommentar?.trim(), t.id + ' ' + a.txt);
  }
  for (const id of flerval) {
    const t = q(id), a = t.alternativ;
    assert.equal(a.length, 4, id);
    assert.equal(a.filter(v => v.ratt).length, 1, id);
    const rätt = a.find(v => v.ratt);
    if (t.rättSvar != null) assert.equal(rätt.txt, t.rättSvar, id);
    assert.equal(new Set(a.map(v => v.kommentar)).size, 4, id);
    for (const v of a) assert.doesNotMatch(v.kommentar, /du har|du tror|^Rätt[.!]|se facit/i, id);
  }
});

test('Tabeller läses med ett uttalat antagande och med radpar på smal skärm', () => {
  for (const [id, vänster, höger] of [['3.1286',4,4],['3.1386',6,6],['3.1536',1,3]]) {
    const t = q(id);
    assert.match(t.t, /mönstret fortsätter/);
    const tal = [...t.t.matchAll(/<td>([^<]+)<\/td><td>([^<]+)<\/td>/g)]
      .map(m => m.slice(1).map(s => Number(s.replace('−','-').replace(',','.'))));
    assert.equal(tal.length, id === '3.1386' ? 4 : 6);
    for (const [h,k] of tal) assert.ok(Math.abs(k-h-(h<0 ? vänster : höger)) < 1e-8, id);
    if (vänster === höger) assert.equal(t.rättSvar, vänster);
    else assert.match(t.rättSvar, /olika värden/);
  }
});

test('Tågets fart är kontinuerlig medan rutschkanans lutning ändras tvärt', () => {
  const tåg = q('3.1553'), bana = q('3.1398');
  assert.equal(0.5*20**2, 20*20-200);
  assert.equal(0.5*20**2/20, 10);
  assert.match(tåg.alternativ.find(a => a.txt.includes('10 m/s')).kommentar, /medelfarten/);
  assert.match(tåg.rättSvar, /20 m\/s vid övergången/);
  assert.doesNotMatch(tåg.s, /utan något ryck|både strax före/);
  assert.equal(3-0.5*4, 0.25*(4-6)**2);
  assert.notEqual(-0.5, 0.5*(4-6));
  assert.match(bana.rättSvar, /en knyck/);
});
