'use strict';
/* Ma2 potensregler, påfyllnad 2026-12-09 (agent/MA2_POTENSREGLER_2026-12-09.md):
   32 kort 2.1774–2.1805 (omgång 16). Kontrollerar metadata, nivåer, facit, flerval och att varje svar stämmer. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'potensregler';
const nya = B.filter((q) => q.tillagd === 'ma2 potensregler 2026-12-09');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const lika = (id, v) => assert.deepEqual(Q(id).rättSvar, v, id);
const nara = (a, b, m) => assert.ok(Math.abs(a - b) < 1e-9 * Math.max(1, Math.abs(b)), `${m}: ${a} ≠ ${b}`);
/* Uttryckssvaren jämförs numeriskt med det ursprungliga uttrycket i några punkter. */
const ut = (s) => Function('x', 'y', 'a', 'b', 'return ' + s.replace(/\^/g, '**'));
const sammaUttryck = (id, orig) => {
  const f = ut(Q(id).rättSvar), g = ut(orig);
  for (const [x, y, a, b] of [[1.3, 0.7, 2.1, 1.6], [2.4, 1.9, 0.8, 3.2]]) nara(f(x, y, a, b), g(x, y, a, b), id);
};

test('32 kort 2.1774–2.1805 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1774 + i)));
  const niv = {}, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 2, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  assert.deepEqual(fam, { 'Förenkla med potensregler': 10, 'Negativa och rationella exponenter': 10, 'Bestämma exponenter och tillämpningar': 12 });
  assert.deepEqual(nya.filter((q) => q.miniräknare).map((q) => q.id), ['2.1792', '2.1803']);
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|Endast svar/;
  const GENERISK = /facit-rubrik">(Steg \d+|Lös|Förenkla|Beräkna|Svar|Kontroll|Addera)<\/p>/;
  for (const q of nya) {
    const alt = (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' ');
    assert.doesNotMatch(q.t + q.s + q.ledtrad + alt, FORBJUDET, q.id);
    for (const k of ['t', 's', 'ledtrad']) assert.doesNotMatch(q[k], /[\u0000-\u001f]/, q.id + ': styrtecken i ' + k);
    assert.doesNotMatch(q.s, / och Potenslagen/, q.id + ': stor bokstav mitt i rubriken');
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
});

test('inga svar upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === OMR && q.svarstyp !== 'alternativ' && q.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ')) {
    const krock = omr.filter((w) => w.id !== q.id && JSON.stringify(w.rättSvar) === JSON.stringify(q.rättSvar)).map((w) => w.id);
    assert.deepEqual(krock, [], q.id);
  }
});

test('uttryckssvaren är lika med uppgiftens uttryck', () => {
  sammaUttryck('2.1774', 'x^4*x^6'); sammaUttryck('2.1775', 'y^12/y^3'); sammaUttryck('2.1776', '(b^4)^3');
  sammaUttryck('2.1779', '3*x^2*4*x^5'); sammaUttryck('2.1780', '(2*y)^3'); sammaUttryck('2.1785', '15*a^6/(5*a^2)');
  sammaUttryck('2.1786', '(x^2*y^3)^4'); sammaUttryck('2.1787', 'x^3*x^7/(x^2)^3'); sammaUttryck('2.1788', '6*x^-2/(2*x^3)');
  sammaUttryck('2.1793', '(2*a^3/b)^2'); sammaUttryck('2.1796', '(2*x^-1*y^2)^3/(4*x^-5*y)');
  sammaUttryck('2.1798', '(125*a^9)^(1/3)'); sammaUttryck('2.1802', 'Math.cbrt(x^2)*Math.sqrt(x^3)/x^(1/6)');
  nara(ut(Q('2.1805').rättSvar)(), (2 ** 50 + 2 ** 48) / (2 ** 48 - 2 ** 46), '2.1805');
  assert.doesNotMatch(Q('2.1788').rättSvar, /\^-/, '2.1788 utan negativ exponent');
});

test('talsvaren stämmer', () => {
  lika('2.1778', Math.sqrt(36)); lika('2.1781', Math.log2(1024)); lika('2.1782', 2 ** 15 / 2 ** 10); nara(Q('2.1784').rättSvar, 10 ** -2, '2.1784');
  lika('2.1789', Math.round(Math.cbrt(27) ** 2)); lika('2.1790', 16 ** -0.5); lika('2.1791', Math.log(9 ** 4) / Math.log(3) | 0);
  lika('2.1792', 2 ** 40 / 2 ** 25); lika('2.1794', 1.5e11 / 3e8);
  assert.equal(2 ** 7 * 4 ** 3 / 8, 2 ** 10); lika('2.1797', 7);
  nara(Q('2.1799').rättSvar, (8 / 27) ** (-2 / 3), '2.1799');
  assert.equal(25 ** 3, 125 ** 2); lika('2.1801', 3);
  assert.ok(0.1 * 2 ** 20 > 100000 && 0.1 * 2 ** 19 < 100000); lika('2.1803', 20);
  { const x = Math.log2(5); nara(4 ** x + 2 ** (x + 3), 65, '2.1804'); } lika('2.1804', 65);
});

test('flervalens rätta svar', () => {
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('2.1777'), '\\(\\dfrac18\\)'); assert.equal(ratt('2.1783'), '\\(x^7\\)');
  assert.equal(ratt('2.1795'), '\\(x^{1/3}\\)'); assert.equal(ratt('2.1800'), '\\(3^{20}\\)');
  assert.ok(3 ** 20 > 2 ** 30 && 2 ** 30 > 5 ** 10);
});
