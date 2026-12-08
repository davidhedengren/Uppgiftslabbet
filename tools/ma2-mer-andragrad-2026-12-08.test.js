'use strict';
/* Ma2 mer_om_andragradsekvationer, påfyllnad 2026-12-08 (agent/MA2_MER_ANDRAGRAD_2026-12-08.md):
   32 kort 2.1518–2.1549 och 13 nya ledtrådar i äldre kort.
   Kontrollerar metadata, nivåer, facit, flerval, olikhetssvar och att alla lösningar satisfierar sina ekvationer. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'mer_om_andragradsekvationer';
const nya = B.filter((q) => q.tillagd === 'ma2 mer andragrad 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const lika = (id, v) => assert.deepEqual(Q(id).rättSvar, v, id);
const mangd = (id, f, n) => {
  const r = Q(id).rättSvar; assert.equal(r.length, n, id);
  for (const x of r) assert.ok(Math.abs(f(x)) < 1e-9, `${id} x=${x}`);
  assert.equal(new Set(r).size, n, id + ': olika lösningar');
};

test('32 kort 2.1518–2.1549 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1518 + i)));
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
  assert.deepEqual(fam, { 'Parametrar och villkor på rötterna': 10, 'Sammansatta andragradsekvationer': 9,
    'Antal lösningar och tillämpningar med grafer': 13 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|abc-formeln|2a\)/;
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
  /* Figurer utan skala avslöjar inte svaret (fontänen och parabeln med avståndet 6). */
  for (const id of ['2.1535', '2.1549']) assert.doesNotMatch(Q(id).t, /font-size="13" text-anchor="end"/, id);
});

test('olikhetssvar har formatet intervall', () => {
  for (const [id, v] of [['2.1540', 'k<4'], ['2.1546', '-6<k<6']]) {
    const q = Q(id);
    assert.deepEqual([q.svarstyp, q.svarFormat, q.rättSvar], ['uttryck', 'intervall', v], id);
    assert.match(q.kgInstruktion, /olikhet/, id);
  }
  /* k<4 ger två lösningar, k = 4 en, k > 4 ingen */
  for (const k of [3, 4, 5]) assert.equal(4 - k > 0, k < 4);
  for (const k of [-7, -6, 0, 6, 7]) assert.equal((k / 2) ** 2 - 9 < 0, k > -6 && k < 6);
});

test('lösningarna satisfierar ekvationerna', () => {
  mangd('2.1519', (x) => x * x - 2 * x - 3, 2); lika('2.1520', 4); lika('2.1521', -2); assert.equal(9 + 3 * -2 - 3, 0);
  lika('2.1522', 6); assert.equal(4 - 10 + 6, 0);
  mangd('2.1523', (x) => x ** 4 - 16, 2); mangd('2.1524', (x) => (x * x - 1) * (x + 5), 3); mangd('2.1525', (x) => x * x - x - 12, 2);
  mangd('2.1527', (x) => x * x * (x + 7), 2); mangd('2.1529', (x) => x * x + 2 * x - 3 - 5, 2);
  lika('2.1530', 36); mangd('2.1531', (x) => x - 4 - 12 / x, 2); mangd('2.1532', (x) => x ** 4 - 10 * x * x + 9, 4);
  mangd('2.1533', (x) => (2 * x - 1) ** 2 - 4 * (2 * x - 1) - 5, 2);
  lika('2.1534', [5, 8]); assert.equal(5 * 8, 40); assert.equal(2 * (5 + 8), 26);
  lika('2.1535', [2, 6]); for (const x of [2, 6]) assert.equal(-0.25 * x * x + 2 * x + 1, 4);
  lika('2.1536', 8); assert.equal(4 - 16 + 12, 0);
  mangd('2.1537', (x) => x * x - x - 6, 2); mangd('2.1538', (x) => x ** 3 - 4 * x * x - 5 * x, 3);
  lika('2.1539', 7); assert.equal(49 - 70 + 21, 0);
  lika('2.1541', [-1, 4]); for (const k of [-1, 4]) assert.equal(k * k - (3 * k + 4), 0);
  mangd('2.1542', (x) => x - 5 * Math.sqrt(x) + 6, 2); lika('2.1543', -1); assert.equal(1 + -1, 0);
  lika('2.1544', [5, 10]); for (const x of [5, 10]) assert.equal(x * (30 - 2 * x), 100);
  mangd('2.1545', (x) => (x * x - 2 * x) ** 2 - 11 * (x * x - 2 * x) + 24, 4);
  lika('2.1547', [-8, 8]); for (const k of [-8, 8]) assert.equal((k / 2) ** 2 - 16, 0);
  lika('2.1548', 18); assert.deepEqual([3, 6].map((x) => x * x - 9 * x + 18), [0, 0]);
  lika('2.1549', 12); assert.deepEqual([-1, 5].map((x) => x * x - 4 * x + 7), [12, 12]);
});

test('nya ledtrådar i äldre kort', () => {
  assert.doesNotMatch(Q('2.787').ledtrad, /vågrät/);
  for (const id of ['2.30', '2.451', '2.487', '2.785', '2.787', '2.788', '2.789', '2.791', '6.14', '2.1036', '2.1040', '2.1044', '2.1048'])
    assert.match(Q(id).ledtrad, /\\\(/, id);
});

test('inget kort har samma svar som ett annat kort i området', () => {
  const v = (x) => JSON.stringify(x.rättSvar);
  const ovr = B.filter((x) => x.omr === OMR && x.svarstyp !== 'alternativ' && x.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ'))
    assert.deepEqual(ovr.filter((w) => w.id !== q.id && v(w) === v(q)).map((w) => w.id), [], q.id);
});
