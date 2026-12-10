'use strict';
/* Ma3c deriveringsregler, andra påfyllnaden 2026-12-10 (agent/MA3_DERIVERINGSREGLER_2_2026-12-10.md):
   32 kort 2.1730–2.1761 (omgång 31). Kontrollerar metadata, nivåer, facit, flerval och varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const OMR = 'deriveringsregler';
const nya = B.filter((q) => q.tillagd === 'ma3 deriveringsregler 2 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };

/* Uttryck i x eller t → JS-funktion. */
const fn = (s) => Function('x', 't', 'return ' + s.replace(/\^/g, '**').replace(/(\d)([xts(])/g, '$1*$2').replace(/sqrt/g, 'Math.sqrt'));
const derivata = (f, x) => (f(x + 1e-5) - f(x - 1e-5)) / 2e-5;

test('32 kort 2.1730–2.1761 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1730 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 2, q.id); assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
    /* Derivatans värde i en punkt räknas utan räknare (räknaren ger d/dx direkt); symbolisk derivering med. */
    if (q.familj === 'Beräkna derivatans värde' && q.id !== '2.1749') assert.equal(q.miniräknare, false, q.id);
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
  const fall = { '2.1730': '7x^3', '2.1731': 'x^2-9x+4', '2.1732': '4x^5-x^3', '2.1733': '6x^2-5', '2.1734': 'x^3/6',
    '2.1736': '1-x^4', '2.1741': '2x+x^2+x^3', '2.1742': 'sqrt(x)+x', '2.1743': '2/x^2', '2.1744': 'x*(4-x)',
    '2.1745': '(x+4)*(x-1)', '2.1746': '(6x^3+x^2)/x', '2.1752': '(x^2+1)^2' };
  for (const [id, f] of Object.entries(fall)) {
    assert.equal(Q(id).svarFormat, 'uttryck', id);
    for (const x of [0.6, 1.7, 3.2]) assert.ok(Math.abs(fn(Q(id).rättSvar)(x) - derivata((v) => fn(f)(v), x)) < 1e-4, `${id} x=${x}`);
  }
  for (const t of [0.5, 2]) assert.ok(Math.abs(fn(Q('2.1735').rättSvar)(0, t) - derivata((v) => 20 * v - 5 * v * v, t)) < 1e-4);
});

test('talsvar och lösningar stämmer', () => {
  const d = (f, x) => Math.round(derivata(f, x) * 1e6) / 1e6;
  assert.equal(Q('2.1737').rättSvar, d((x) => x * x + x, 7));
  assert.equal(Q('2.1738').rättSvar, d((x) => 2 * x ** 4, -1));
  assert.equal(Q('2.1740').rättSvar, d((x) => 4 * x * x, -3));
  assert.equal(Q('2.1747').rättSvar, d((x) => 10 * Math.sqrt(x), 4));
  assert.equal(Q('2.1748').rättSvar, d((x) => 1 / (x * x), 0.5));
  assert.equal(Q('2.1749').rättSvar, d((x) => 0.02 * x * x + 3 * x + 400, 350));
  assert.equal(Q('2.1751').rättSvar, d((t) => 2 * t ** 3, 2));
  for (const x of Q('2.1753').rättSvar) assert.equal(2 * x, x * x);
  for (const x of Q('2.1754').rättSvar) assert.equal(3 * x * x - 12 * x, -9);
  assert.equal(Q('2.1755').rättSvar / (2 * Math.sqrt(4)), 5);
  assert.equal(Q('2.1756').rättSvar, 'y=x-2');
  const [a, b] = Q('2.1757').rättSvar; assert.equal(3 + 2 * a + b, 0); assert.equal(3 - 2 * a + b, 8);
  for (const x of Q('2.1758').rättSvar) assert.equal(3 * x * x, 27);
  assert.equal(Q('2.1759').rättSvar, 6 * 2 ** 5);
  /* Tangenten y = kx + m med k = 2a, m = -a² ska gå genom (1, -3). */
  for (const k of Q('2.1760').rättSvar) { const a2 = k / 2; assert.equal(k * 1 - a2 * a2, -3); }
  const f = fn(Q('2.1761').rättSvar);
  assert.equal(f(0), 3); assert.ok(Math.abs(derivata(f, 0) + 4) < 1e-6); assert.ok(Math.abs(derivata(f, 2)) < 1e-6);
  const ratt = (id) => Q(id).alternativ.find((x) => x.ratt).txt;
  assert.equal(ratt('2.1739'), String.raw`\(f(x)=x^2+5\)`); assert.equal(ratt('2.1750'), String.raw`\(f'(x)=\dfrac{3}{\sqrt x}\)`);
});
