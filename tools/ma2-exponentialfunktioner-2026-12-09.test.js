'use strict';
/* Ma2 exponentialfunktioner, påfyllnad 2026-12-09 (agent/MA2_EXPONENTIALFUNKTIONER_2026-12-09.md):
   32 kort 2.1550–2.1581, tre omskrivna uppgiftstexter och 17 nya ledtrådar i äldre kort.
   Kontrollerar metadata, räknarflaggor, facit, flerval, formelsvar och att svaren stämmer med modellerna. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'exponentialfunktioner';
const nya = B.filter((q) => q.tillagd === 'ma2 exponentialfunktioner 2026-12-09');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const lika = (id, v) => assert.deepEqual(Q(id).rättSvar, v, id);
const mangd = (id, f, n) => {
  const r = Q(id).rättSvar; assert.equal(r.length, n, id);
  for (const x of r) assert.ok(Math.abs(f(x)) < 1e-9, `${id} x=${x}`);
  assert.equal(new Set(r).size, n, id + ': olika lösningar');
};


test('32 kort 2.1550–2.1581 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1550 + i)));
  const niv = {}, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 2, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  assert.deepEqual(fam, { 'Förändringsfaktor och procent': 11, 'Bestämma exponentialmodell': 9,
    'Beräkna och tolka exponentialfunktioner': 12 });
  /* Räknare där potenser med decimaler eller rötter behövs, annars inte. */
  const mr = nya.filter((q) => q.miniräknare).map((q) => q.id);
  assert.deepEqual(mr, ['2.1562', '2.1570', '2.1573', '2.1574', '2.1575', '2.1576', '2.1577', '2.1578', '2.1579']);
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|logaritm|\blg\b|\bln\b/;
  for (const q of nya) {
    assert.doesNotMatch(q.t.replace(/<svg[\s\S]*?<\/svg>/g, '') + q.s + q.ledtrad, FORBJUDET, q.id);
    for (const k of ['t', 's', 'ledtrad']) assert.doesNotMatch(q[k], /[\u0000-\u001f]/, q.id + ': styrtecken i ' + k);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.match(q.s, /facit-svar/, q.id);
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 25, q.id + ': för kort ledtråd');
    if (q.kgInstruktion) assert.doesNotMatch(q.kgInstruktion, /tecken/i, q.id);
    if (q.t.includes('<svg')) assert.match(q.t, /aria-label="/, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
  for (const [id, v] of [['2.1557', '400*1,05^t'], ['2.1563', 'f(x)=8*1,25^x'], ['2.1567', '2000*0,9^t']])
    assert.deepEqual([Q(id).svarstyp, Q(id).svarFormat, Q(id).rättSvar], ['uttryck', 'uttryck', v], id);
});

test('svaren stämmer med modellerna', () => {
  const nara = (id, v, tol = 1e-6) => assert.ok(Math.abs(Q(id).rättSvar - v) < tol, id);
  lika('2.1550', 1.12); lika('2.1551', 0.7); lika('2.1553', 7); lika('2.1554', 3 * 2 ** 4); nara('2.1555', 1500 * 0.8 ** 2);
  lika('2.1556', 48 / 64); lika('2.1559', 5 / 4); lika('2.1560', 230 / 200); lika('2.1561', 50 * 2 ** 3);
  nara('2.1562', 12000 * 1.025 ** 6); nara('2.1564', (1.1 ** 2 - 1) * 100); nara('2.1566', 400 * 0.5 ** 4);
  nara('2.1568', 240000 * (1 - 0.85)); nara('2.1569', Math.sqrt(45 / 20)); nara('2.1570', 45000 * 1.02 ** 10);
  nara('2.1571', 360 / 0.8);
  lika('2.1572', [8, 1.5]); assert.equal(8 * 1.5, 12); assert.equal(8 * 1.5 ** 3, 27);
  nara('2.1573', (1.3 ** (1 / 12) - 1) * 100);
  const forsta = (f) => { let n = 0; while (!f(n)) n++; return n; };
  lika('2.1574', forsta((n) => 10000 * 1.05 ** n >= 16000));
  nara('2.1575', 60 * 0.5 ** (20 / 8));
  lika('2.1576', forsta((n) => 8500 * 1.05 ** n > 10000 * 1.03 ** n));
  nara('2.1577', (2 ** (1 / 5) - 1) * 100); nara('2.1578', 1250 * Math.cbrt(2160 / 1250));
  nara('2.1579', (1.05 ** 3 * 0.88 - 1) * 100);
  lika('2.1580', [18, 1.5]); assert.equal(18 + 27, 45); assert.equal(27 + 40.5, 67.5);
  let m = 0; for (let d = 0; d < 3; d++) m = m * 0.8 + 100; lika('2.1581', m);
});

test('språkgranskning av äldre kort', () => {
  assert.match(Q('2.539').t, /Funktionen är \\\(f\(x\)=7/); assert.match(Q('2.556').t, /Funktionen är \\\(f\(x\)=4/);
  assert.match(Q('2.618').t, /Det gäller också att/); assert.doesNotMatch(Q('2.618').t, /Dessutom/);
  assert.doesNotMatch(Q('2.108').ledtrad, /Förändringsfaktorn/);
  for (const id of ['2.108', '2.458', '2.461', '2.549', '2.555', '2.556', '2.557', '2.599', '2.1112', '2.1113', '2.1114', '2.1115'])
    assert.match(Q(id).ledtrad, /\\\(/, id);
});

test('inget kort har samma svar som ett annat kort i området', () => {
  const v = (x) => JSON.stringify(x.rättSvar);
  const ovr = B.filter((x) => x.omr === OMR && x.svarstyp !== 'alternativ' && x.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ'))
    assert.deepEqual(ovr.filter((w) => w.id !== q.id && v(w) === v(q)).map((w) => w.id), [], q.id);
});
