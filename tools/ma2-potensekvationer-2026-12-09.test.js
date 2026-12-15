'use strict';
/* Ma2 potensekvationer, påfyllnad 2026-12-09 (agent/MA2_POTENSEKVATIONER_2026-12-09.md):
   32 kort 2.1806–2.1837 (omgång 18). Kontrollerar metadata, nivåer, facit, flerval och att varje svar löser sin ekvation. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'potensekvationer';
const nya = B.filter((q) => q.tillagd === 'ma2 potensekvationer 2026-12-09');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const nara = (a, b) => Math.abs(a - b) < 1e-9 * Math.max(1, Math.abs(b));

test('32 kort 2.1806–2.1837 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1806 + i)));
  const niv = {}, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 2, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  assert.deepEqual(fam, { 'Isolera potensen och ta roten': 23, 'Skiftade potensekvationer och två rötter': 9 });
  /* Räknare bara där roten inte går jämnt upp. */
  const mr = nya.filter((q) => q.miniräknare).map((q) => q.id);
  assert.deepEqual(mr, ['2.1819', '2.1820', '2.1823', '2.1827', '2.1830', '2.1831', '2.1833', '2.1835']);
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|Endast svar|abc-formeln/;
  for (const q of nya) {
    const alt = (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' ');
    assert.doesNotMatch(q.t + q.s + q.ledtrad + alt, FORBJUDET, q.id);
    for (const k of ['t', 's', 'ledtrad']) assert.doesNotMatch(q[k], /[\u0000-\u001f]/, q.id + ': styrtecken i ' + k);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.match(q.s, /facit-svar/, q.id);
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 25, q.id + ': för kort ledtråd');
    assert.equal(q.kgInstruktion, undefined, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
  assert.match(Q('2.1836').s, /pq-formeln/);
  assert.match(Q('2.1837').s, /pq-formeln/);
});

test('inga svar upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === OMR && q.svarstyp !== 'alternativ' && q.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ')) {
    const krock = omr.filter((w) => w.id !== q.id && JSON.stringify(w.rättSvar) === JSON.stringify(q.rättSvar)).map((w) => w.id);
    assert.deepEqual(krock, [], q.id);
  }
});

test('varje svar löser sin ekvation', () => {
  const ekv = {
    '2.1806': (x) => x ** 2 - 121, '2.1807': (x) => x ** 3 - 1000, '2.1808': (x) => x ** 3 - 0.001, '2.1809': (x) => 2 * x ** 3 + 128,
    '2.1810': (x) => x ** 4 - 625, '2.1811': (x) => (x - 5) ** 3 - 27, '2.1812': (s) => s ** 2 - 2.25, '2.1814': (x) => Math.sqrt(x) - 11,
    '2.1815': (s) => s ** 3 - 27, '2.1816': (x) => (x + 1) ** 2 - 36, '2.1817': (x) => x ** 2 - 0.49, '2.1818': (x) => 5 * x ** 2 - 180,
    '2.1819': (x) => 2 * x ** 3 - 90, '2.1820': (x) => 2 * x ** 5 - 400, '2.1821': (x) => 2 * (x - 3) ** 2 - 50,
    '2.1822': (x) => Math.cbrt(x) ** 2 - 25, '2.1823': (a) => 10000 * a ** 4 - 14641, '2.1824': (r) => 4 * Math.PI * r ** 3 / 3 - 288 * Math.PI,
    '2.1825': (x) => (2 * x - 1) ** 2 - 81, '2.1826': (x) => x ** 3 + 10 + 115, '2.1827': (s) => s ** 3 - 3000,
    '2.1828': (x) => (x ** 2 - 13) ** 2 - 144, '2.1829': (x) => x ** 5 - 9 * x ** 3, '2.1830': (r) => 4 * Math.PI * r ** 3 / 3 - 500,
    '2.1831': (p) => 200000 * (1 - p / 100) ** 5 - 120000, '2.1833': (p) => (1 + p / 100) ** 3 - 1.5,
    '2.1834': (x) => 2 * (x - 1) ** 4 - 30 - 132, '2.1835': (r) => 4 * Math.PI * r ** 3 / 3 - 8000,
    '2.1836': (x) => x ** 6 - 9 * x ** 3 + 8, '2.1837': (x) => (x ** 2 - 2 * x) ** 2 - 9,
  };
  for (const [id, f] of Object.entries(ekv)) {
    const r = [].concat(Q(id).rättSvar);
    for (const v of r) assert.ok(Math.abs(f(v)) < 1e-6, id + ' ' + v);
  }
  /* Alla reella lösningar finns med: antal enligt resonemanget i facit. */
  const antal = { '2.1806': 2, '2.1810': 2, '2.1816': 2, '2.1817': 2, '2.1818': 2, '2.1821': 2, '2.1825': 2, '2.1828': 4, '2.1829': 3,
    '2.1834': 2, '2.1836': 2, '2.1837': 2 };
  for (const [id, n] of Object.entries(antal)) assert.equal(Q(id).rättSvar.length, n, id);
  /* 2.1837: andra fallet x² − 2x + 3 = 0 har negativ diskriminant. */
  assert.ok(1 - 3 < 0);
  const [a, k] = Q('2.1832').rättSvar;
  for (const x of [-2, 12]) assert.equal((x - a) ** 2, k);
  assert.ok(nara(Q('2.1823').rättSvar, 1.1));
  assert.equal(Q('2.1813').rättSvar, '1');
});
