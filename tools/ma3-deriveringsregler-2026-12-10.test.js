'use strict';
/* Ma3c deriveringsregler, påfyllnad 2026-12-10 (agent/MA3_DERIVERINGSREGLER_2026-12-10.md):
   32 kort 2.1698–2.1729 (omgång 30). Kontrollerar metadata, nivåer, facit, flerval och varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const OMR = 'deriveringsregler';
const nya = B.filter((q) => q.tillagd === 'ma3 deriveringsregler 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };

/* Uttryck i x eller t → JS-funktion. */
const fn = (s) => Function('x', 't', 'return ' + s.replace(/\^/g, '**').replace(/(\d)([xts(])/g, '$1*$2').replace(/sqrt/g, 'Math.sqrt'));
const derivata = (f, x) => (f(x + 1e-5) - f(x - 1e-5)) / 2e-5;

test('32 kort 2.1698–2.1729 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1698 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 2, q.id); assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
    /* Derivatans värde i en punkt räknas utan räknare (räknaren ger d/dx direkt); symbolisk derivering med. */
    if (q.familj === 'Beräkna derivatans värde' && q.id !== '2.1717') assert.equal(q.miniräknare, false, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|Endast svar|abc-formeln|produktregeln|kedjeregeln/;
  for (const q of nya) {
    const synlig = q.t + q.s + q.ledtrad + (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' ');
    assert.doesNotMatch(synlig, FORBJUDET, q.id);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.equal((q.s.match(/<div/g) || []).length, (q.s.match(/<\/div>/g) || []).length, q.id + ': balanserade div');
    assert.doesNotMatch(q.s, /<p><\/p>/, q.id);
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 20, q.id);
    assert.equal(q.kgInstruktion, undefined, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
});

test('inga svar och inga frågetexter upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === OMR);
  const text = (t) => t.replace(/<[^>]+>/g, '').trim();
  for (const q of nya) {
    if (q.svarstyp !== 'alternativ') {
      const krock = omr.filter((w) => w.id !== q.id && w.svarstyp !== 'alternativ' && JSON.stringify(w.rättSvar) === JSON.stringify(q.rättSvar));
      assert.deepEqual(krock.map((w) => w.id), [], q.id);
    }
    assert.deepEqual(omr.filter((w) => w.id !== q.id && text(w.t) === text(q.t)).map((w) => w.id), [], q.id);
  }
});

test('derivatorna stämmer med en numerisk derivata', () => {
  const fall = { '2.1698': '5x^2', '2.1699': 'x^4-6x', '2.1700': '2x^3+x^2', '2.1701': '8-3x+x^2', '2.1702': 'x^5/5',
    '2.1704': '0.5x^2+4x', '2.1708': '9-4x', '2.1709': '3x^4-2', '2.1710': '4sqrt(x)', '2.1711': '3/x', '2.1712': 'x^2(x+3)',
    '2.1713': '(x-3)^2', '2.1719': 'x^3/3-x^2/2+x', '2.1720': 'x*sqrt(x)+4/sqrt(x)' };
  for (const [id, f] of Object.entries(fall)) {
    assert.equal(Q(id).svarFormat, 'uttryck', id);
    for (const x of [0.6, 1.7, 3.2]) assert.ok(Math.abs(fn(Q(id).rättSvar)(x) - derivata((v) => fn(f)(v), x)) < 1e-4, `${id} x=${x}`);
  }
  for (const t of [0.5, 2]) assert.ok(Math.abs(fn(Q('2.1703').rättSvar)(0, t) - derivata((v) => 4 * v * v + 3 * v, t)) < 1e-4);
});

test('talsvar och lösningar stämmer', () => {
  const d = (f, x) => Math.round(derivata(f, x) * 1e6) / 1e6;
  assert.equal(Q('2.1706').rättSvar, d((x) => x * x + 4 * x, 3));
  assert.equal(Q('2.1707').rättSvar, d((x) => x ** 3 + 2 * x, -2));
  assert.equal(Q('2.1714').rättSvar, d((x) => 6 * Math.sqrt(x), 9));
  assert.equal(Q('2.1715').rättSvar, d((x) => 5 / x, -1));
  assert.equal(Q('2.1716').rättSvar, d((x) => (x ** 3 + 2 * x) / x, -3));
  assert.ok(Math.abs(Q('2.1717').rättSvar - 8 * Math.PI) < 1e-9); assert.equal(Q('2.1717').tolerans, 0.06);
  for (const x of Q('2.1721').rättSvar) assert.equal(3 * x * x - 12, 0);
  assert.equal(Q('2.1722').rättSvar, d((x) => (2 * x - 1) * (x + 3), 2));
  assert.equal(12 * Q('2.1723').rättSvar - 2, 4);
  assert.equal(Q('2.1724').rättSvar, d((t) => 5 * t * t, 3));
  const [a, b] = Q('2.1725').rättSvar; assert.equal(2 * a + b, 4); assert.equal(6 * a + b, 16);
  const [px, py] = Q('2.1726').rättSvar; assert.equal(2 * px - 4, 6); assert.equal(py, px * px - 4 * px + 1);
  assert.ok(Math.abs(1 / (2 * Math.sqrt(Q('2.1727').rättSvar)) - 0.1) < 1e-12);
  const [a5, b5] = Q('2.1728').rättSvar; assert.equal(12 * a5 + 4 * b5, 0); assert.equal(3 * a5 + 2 * b5, -9);
  const k = Q('2.1729').rättSvar; assert.equal(3 * 3 + 2 * 3, 8 * 3 + k);
  const ratt = (id) => Q(id).alternativ.find((x) => x.ratt).txt;
  assert.equal(ratt('2.1705'), "\\(f'(x)=6x\\)"); assert.equal(ratt('2.1718'), "\\(f'(x)=-\\dfrac{2}{x^3}\\)");
});
