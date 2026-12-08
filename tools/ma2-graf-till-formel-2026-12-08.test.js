'use strict';
/* Ma2 fran_graf_till_formel, påfyllnad 2026-12-08 (agent/MA2_GRAF_TILL_FORMEL_2026-12-08.md):
   32 kort 2.1422–2.1453, omskrivna texter i 2.23, 2.259, 2.330 och 2.333 och 17 ledtrådar i äldre kort.
   Kontrollerar metadata, nivåer, facit, flerval och att alla svar (även formler) räknas om. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'fran_graf_till_formel';
const nya = B.filter((q) => q.tillagd === 'ma2 graf till formel 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const lika = (id, v) => assert.deepEqual(Q(id).rättSvar, v, id);
/* Formelsvar: högerledet tolkas som JS och jämförs med den förväntade funktionen i flera punkter. */
const js = (s) => Function('x', 'return ' + String(s).replace(/^\s*(f\(x\)|y)\s*=/, '').replace(/(\d)([x(])/g, '$1*$2')
  .replace(/-\(/g, '-1*(').replace(/\)\(/g, ')*(').replace(/\)x/g, ')*x').replace(/\^/g, '**'));
const formel = (id, f, fmt) => {
  const q = Q(id); assert.equal(q.svarstyp, 'uttryck', id); assert.equal(q.svarFormat, fmt || 'uttryck', id);
  const g = js(q.rättSvar);
  for (const x of [-3.3, -1.1, 0, 0.7, 2.4, 5.2]) assert.ok(Math.abs(g(x) - f(x)) < 1e-9, `${id} x=${x}`);
};

test('32 kort 2.1422–2.1453 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1422 + i)));
  const niv = {}, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 2, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
    assert.equal(q.miniräknare, false, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  assert.deepEqual(fam, { 'Avläsa koefficienter ur grafen': 15, 'Andragradsfunktion från graf och punkter': 17 });
  assert.ok(nya.filter((q) => q.t.includes('<svg') || q.t.includes('<table')).length >= 24, 'de flesta kort har graf eller tabell');
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|abc-formeln/;
  for (const q of nya) {
    assert.doesNotMatch(q.t.replace(/<svg[\s\S]*?<\/svg>/g, '') + q.s + q.ledtrad, FORBJUDET, q.id);
    for (const k of ['t', 's', 'ledtrad']) assert.doesNotMatch(q[k], /[\u0000-\u001f]/, q.id + ': styrtecken i ' + k);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.match(q.s, /facit-svar/, q.id);
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 25, q.id + ': för kort ledtråd');
    if (q.t.includes('<svg')) assert.match(q.t, /aria-label="/, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
  assert.match(Q('2.1452').s, /pq-formeln/);
});

test('talsvar och ordnade svar räknas om', () => {
  lika('2.1422', 5); lika('2.1425', -3); lika('2.1426', 7); lika('2.1429', 2 / 4); lika('2.1433', -4);
  lika('2.1436', [-4, 3]); lika('2.1438', [-2, -3]); lika('2.1443', -(1 + 4));
  lika('2.1446', [-0.5, 1.5, 2]); lika('2.1448', -0.5 * (-1 + 4) * (-1 - 2));
  lika('2.1449', 5 - 0.2 * 1.5 * 1.5); assert.equal(Q('2.1449').svarEnhet, 'm');
  lika('2.1450', [-5, 6]); assert.equal(1 - 5 + 6, 2); assert.equal(9 - 15 + 6, 0);
  lika('2.1453', [-2, 4]);
  for (const b of [-2, 4]) { const x = -b / 2; assert.equal(x * x + b * x + 2, x); }
});

test('formelsvar räknas om', () => {
  formel('2.1424', (x) => -((x - 2) ** 2) + 3, 'kvadratkompletterat');
  formel('2.1427', (x) => -(x + 1) * (x - 3), 'faktoriserat');
  formel('2.1430', (x) => (x + 4) * (x - 1), 'faktoriserat');
  formel('2.1432', (x) => x * x + 2);
  formel('2.1434', (x) => 2 * (x + 3) * (x - 1), 'faktoriserat');
  formel('2.1435', (x) => -((x + 1) ** 2) + 4);
  formel('2.1437', (x) => -2 * x * x + 6);
  formel('2.1439', (x) => 0.5 * (x + 2) ** 2);
  formel('2.1441', (x) => x * x - 4 * x + 5);
  formel('2.1442', (x) => -0.25 * (x + 4) * (x - 4));
  formel('2.1444', (x) => 2 * (x + 2) ** 2 - 3);
  formel('2.1445', (x) => -2 * (x - 1) * (x - 5));
  formel('2.1447', (x) => -0.25 * (x - 4) ** 2 + 6);
  formel('2.1451', (x) => x * x - 4 * x + 1);
  formel('2.1452', (x) => 0.5 * (x - 2) * (x - 6));
  /* villkoren i uppgifterna */
  const f = js(Q('2.1452').rättSvar); assert.equal(f(0), 6); assert.equal(f(4), -2);
  const g = js(Q('2.1451').rättSvar); assert.equal(g(0), 1); assert.equal(g(1), -2); assert.equal(g(4), g(0));
  const h = js(Q('2.1445').rättSvar); assert.equal(h(3), 8);
});

test('inget kort har samma svar som ett annat kort i området (som ma2-omgang-6)', () => {
  const v = (x) => JSON.stringify(x.rättSvar);
  const ovr = B.filter((x) => x.omr === OMR && x.svarstyp !== 'alternativ' && x.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ'))
    assert.deepEqual(ovr.filter((w) => w.id !== q.id && v(w) === v(q)).map((w) => w.id), [], q.id);
});

test('flervalens rätta svar', () => {
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('2.1423'), '\\(y=-x^2+4\\)');
  assert.equal(ratt('2.1428'), '\\(y=(x-1)(x-4)\\)');
  assert.equal(ratt('2.1431'), '\\(a\\gt1\\)');
  assert.equal(ratt('2.1440'), '\\(y=-(x-1)^2+3\\)');
});

test('språkgenomläsningen av äldre kort', () => {
  for (const id of ['2.23', '2.330']) assert.doesNotMatch(JSON.stringify(Q(id)), /Dessutom/, id);
  for (const id of ['2.259', '2.330', '2.333']) {
    assert.doesNotMatch(JSON.stringify(Q(id).spelDelar), /ges av/, id);
    assert.match(JSON.stringify(Q(id).spelDelar), /Funktionen är/, id);
  }
  assert.match(Q('2.330').spelIntro, /nollställena 1 och 7, och \\\(f\(3\)=-16\\\)/);
  for (const q of B.filter((x) => x.omr === OMR)) assert.doesNotMatch(q.ledtrad || '', /alltså|lodrät|markera/, q.id);
  lika('2.23', Q('2.23').rättSvar); lika('2.330', ['2*(x-1)*(x-7)', -18]);
});
