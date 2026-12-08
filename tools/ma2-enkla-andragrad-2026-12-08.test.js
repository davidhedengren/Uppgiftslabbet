'use strict';
/* Ma2 enkla_andragradsekvationer, påfyllnad 2026-12-08 (agent/MA2_ENKLA_ANDRAGRAD_2026-12-08.md):
   32 kort 2.1486–2.1517, omskriven text i 2.128 och 8 ledtrådar i äldre kort.
   Kontrollerar metadata, nivåer, facit, flerval och att alla lösningar satisfierar sina ekvationer. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'enkla_andragradsekvationer';
const nya = B.filter((q) => q.tillagd === 'ma2 enkla andragrad 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const lika = (id, v) => assert.deepEqual(Q(id).rättSvar, v, id);
/* Lösningsmängd: rätt antal, och varje lösning satisfierar ekvationen f(x) = 0. */
const mangd = (id, f, n) => {
  const r = Q(id).rättSvar; assert.equal(r.length, n, id);
  for (const x of r) assert.ok(Math.abs(f(x)) < 1e-9, `${id} x=${x}`);
  assert.equal(new Set(r).size, n, id + ': olika lösningar');
};

test('32 kort 2.1486–2.1517 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1486 + i)));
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
  assert.deepEqual(fam, { 'Ekvationer av typen x² = a': 16, 'Ekvationer av typen (x + a)² = b': 16 });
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
  /* Exakta rötter: svarsinstruktionen står bara i kgInstruktion. */
  for (const id of ['2.1501', '2.1507', '2.1510']) { assert.match(Q(id).kgInstruktion, /sqrt/, id); assert.doesNotMatch(Q(id).kgInstruktion, /tecken/i, id); }
});

test('lösningarna satisfierar ekvationerna', () => {
  mangd('2.1486', (x) => x * x - 64, 2); mangd('2.1487', (x) => x * x - 25, 2); mangd('2.1488', (x) => 3 * x * x - 12, 2);
  mangd('2.1490', (x) => x * x + 7 - 43, 2); mangd('2.1491', (x) => x * x - 9, 2); mangd('2.1492', (x) => (x - 1) ** 2 - 36, 2);
  mangd('2.1493', (x) => (x + 2) ** 2 - 1, 2); lika('2.1494', 4); lika('2.1495', Math.sqrt(49));
  mangd('2.1496', (x) => x * x - 0.25, 2);
  mangd('2.1498', (x) => 2 * x * x - 242, 2); mangd('2.1499', (x) => x * x / 2 - 50, 2); mangd('2.1500', (x) => 4 * x * x - 9, 2);
  mangd('2.1501', (x) => x * x - 7, 2); mangd('2.1502', (x) => (x + 3) ** 2 - 25, 2); mangd('2.1503', (x) => 2 * (x - 1) ** 2 - 18, 2);
  mangd('2.1504', (x) => (2 * x - 1) ** 2 - 9, 2); lika('2.1505', Math.sqrt(144 * Math.PI / Math.PI)); lika('2.1506', Math.sqrt(20 / 5));
  mangd('2.1507', (x) => (x - 5) ** 2 - 2, 2);
  mangd('2.1508', (x) => 4 * (x + 5) ** 2 - 1 - 99, 2); lika('2.1509', Math.sqrt(121) - 2);
  assert.ok(Math.abs(Q('2.1510').rättSvar ** 2 + (2 * Q('2.1510').rättSvar) ** 2 - 100) < 1e-9);
  lika('2.1511', -1); assert.equal((2 - -1) ** 2, 9); assert.ok(-1 - 3 < 0);
  lika('2.1512', 20); assert.ok(Math.abs(200000 * (1 - 0.2) ** 2 - 128000) < 1e-6);
  mangd('2.1513', (x) => (x * x - 10) ** 2 - 36, 4); mangd('2.1514', (x) => (3 * x - 1) ** 2 - (x + 5) ** 2, 2);
  lika('2.1515', 3); assert.equal((3 + 3) ** 2, 4 * 3 * 3);
  lika('2.1516', [-2, 3]); for (const k of [-2, 3]) assert.equal(k * k, k + 6);
  mangd('2.1517', (x) => (x - 3) ** 2 - 25, 2);
});

test('inget kort har samma svar som ett annat kort i området (som ma2-omgang-6)', () => {
  const v = (x) => JSON.stringify(x.rättSvar);
  const ovr = B.filter((x) => x.omr === OMR && x.svarstyp !== 'alternativ' && x.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ'))
    assert.deepEqual(ovr.filter((w) => w.id !== q.id && v(w) === v(q)).map((w) => w.id), [], q.id);
});

test('flervalens rätta svar', () => {
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('2.1489'), '\\(x^2=-9\\)');
  assert.equal(ratt('2.1497'), 'Den negativa roten: \\(x-3=-4\\).');
});

test('språkgenomläsningen av äldre kort', () => {
  assert.equal(Q('2.128').t, '<p>Lös ekvationen \\(x^2=49\\).</p>');
  assert.doesNotMatch(Q('2.483').ledtrad, /Svara exakt/);
  assert.match(Q('2.1131').ledtrad, /\\\(\\pi\\\)/);
  lika('2.128', [7, -7]); lika('2.483', [-Math.sqrt(20), Math.sqrt(20)]);
});
