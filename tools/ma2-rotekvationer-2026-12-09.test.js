'use strict';
/* Ma2c rotekvationer, påfyllnad 2026-12-09 (agent/MA2_ROTEKVATIONER_2026-12-09.md):
   32 kort 2.1838–2.1869 (omgång 20). Kontrollerar metadata, nivåer, facit, flerval och att varje svar löser sin ekvation. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'rotekvationer';
const nya = B.filter((q) => q.tillagd === 'ma2 rotekvationer 2026-12-09');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const S = Math.sqrt;

test('32 kort 2.1838–2.1869 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1838 + i)));
  const niv = {}, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 2, q.id); assert.deepEqual(q.kurs, ['2c'], q.id);
    assert.equal(q.miniräknare, false, q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  assert.deepEqual(fam, { 'Isolera roten och kvadrera': 21, 'Falska rötter och kontroll': 11 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefärlig|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|Endast svar|abc-formeln/;
  for (const q of nya) {
    const alt = (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' ');
    assert.doesNotMatch(q.t + q.s + q.ledtrad + alt, FORBJUDET, q.id);
    for (const k of ['t', 's', 'ledtrad']) assert.doesNotMatch(q[k], /[\u0000-\u001f]/, q.id + ': styrtecken i ' + k);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.match(q.s, /facit-svar/, q.id);
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 20, q.id + ': för kort ledtråd');
    assert.equal(q.kgInstruktion, undefined, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
  for (const id of ['2.1860', '2.1867', '2.1869']) assert.match(Q(id).s, /pq-formeln/, id);
});

test('inga svar upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === OMR && q.svarstyp !== 'alternativ' && q.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ')) {
    const krock = omr.filter((w) => w.id !== q.id && JSON.stringify(w.rättSvar) === JSON.stringify(q.rättSvar)).map((w) => w.id);
    assert.deepEqual(krock, [], q.id);
  }
});

test('varje svar löser sin ekvation, och falska rötter är bortsorterade', () => {
  const ekv = {
    '2.1838': (x) => S(x + 2) - 6, '2.1839': (x) => S(3 * x) - 9, '2.1840': (x) => S(x - 6) - 5, '2.1841': (x) => S(x) - 1.5,
    '2.1842': (x) => S(4 * x - 3) - 9, '2.1844': (x) => S(1 - x) - 3, '2.1845': (h) => S(h / 5) - 3, '2.1847': (x) => S(2 * x - 7) - S(x + 5),
    '2.1848': (x) => 2 * S(x) - 14, '2.1850': (x) => S(4 * x + 9) - 2 - 7, '2.1851': (x) => 4 * S(x + 3) - 20,
    '2.1852': (x) => S(x * x + 7) - 4, '2.1853': (x) => 10 - S(x + 1) - 4, '2.1854': (x) => S(x / 3) - 4, '2.1855': (s) => S(150 * s) - 90,
    '2.1856': (x) => S(x + 45) - 2 * S(x), '2.1857': (x) => S(x - 3) - 0.5, '2.1858': (A) => S(2 * A) - 10,
    '2.1859': (x) => 2 * S(x + 4) - S(x + 4) - 6, '2.1860': (x) => S(4 * x + 21) - x, '2.1861': (x) => S(12 * x + 1) + 1 - x,
    '2.1862': (x) => S(x + 1) - S(x) - 1, '2.1863': (h) => 3.6 * S(h) - 2 * 3.6 * S(25), '2.1864': (x) => S(x + Q('2.1864').rättSvar) - (x - 1),
    '2.1865': (x) => S(2 * x + 3) - S(x + 1) - 1, '2.1866': (x) => Math.hypot(x - 6, 8) - 10, '2.1867': (x) => x - 5 * S(x) + 6,
    '2.1868': (x) => S(x + 13) + S(x) - 13, '2.1869': (x) => S(x + 3) + S(2 * x - 1) - S(7 * x + 2),
  };
  for (const [id, f] of Object.entries(ekv)) {
    const r = id === '2.1864' ? [6] : [].concat(Q(id).rättSvar);
    for (const v of r) assert.ok(Math.abs(f(v)) < 1e-9, id + ' ' + v);
  }
  /* Kvadreringen ger också dessa värden, men de löser inte den ursprungliga ekvationen. */
  for (const [id, x] of [['2.1860', -3], ['2.1861', 0], ['2.1864', -3]]) assert.ok(Math.abs(ekv[id](x)) > 0.5, id + ' falsk rot ' + x);
  assert.equal(Q('2.1843').rättSvar, 'Kvadrera båda leden');
  assert.equal(Q('2.1846').rättSvar, '\\(x=5\\)');
  assert.ok(Math.abs(S(2 * -1 + 6) - (-1 - 1)) > 0);
  assert.equal(Q('2.1849').rättSvar, 'Ingen lösning');
});
