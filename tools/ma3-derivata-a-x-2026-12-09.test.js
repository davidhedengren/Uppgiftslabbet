'use strict';
/* Ma3 derivata_a_x, påfyllnad 2026-12-09 (agent/MA3_DERIVATA_A_X_2026-12-09.md):
   32 kort 2.1666–2.1697. Kontrollerar metadata, nivåer, facit, deluppgifter, flerval, unika svar i området och räknar om
   alla svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 derivata_a_x 2026-12-09');
const Q = (id) => { const t = nya.find((x) => x.id === id); assert.ok(t, id); return t; };
const svar = (id) => Q(id).rättSvar;
const nara = (a, b, e = 1e-3, m = '') => assert.ok(Math.abs(a - b) < e, `${m} ${a} ≠ ${b}`);
const D = (f, a, h = 1e-6) => (f(a + h) - f(a - h)) / (2 * h);
const ln = Math.log;
/* Uttryckssvar jämförs numeriskt i några x-värden. */
const varde = (s, x) => Function('x', 'e', 'ln', 'return ' + s.replace(/\^/g, '**').replace(/(\d)\(/g, '$1*(').replace(/(\d)x/g, '$1*x'))(x, Math.E, ln);
const lika = (s, f, m) => { for (const x of [-1.3, 0, 0.7, 2.1]) nara(varde(s, x), f(x), 1e-6, m); };

test('32 kort 2.1666–2.1697 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1666 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 };
  for (const q of nya) {
    assert.equal(q.omr, 'derivata_a_x', q.id);
    assert.equal(q.kap, 2, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    niv[q.traningsniva]++;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
    if (q.svarstyp === 'uttryck') assert.equal(q.miniräknare, false, q.id + ': exakta svar utan räknare');
  }
  assert.deepEqual(niv, { 1: 8, 2: 10, 3: 9, 4: 5 });
});

test('facit, ledtrådar, stil och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|abc-formeln/;
  const GENERISK = /facit-rubrik">(Steg \d+|Lös ekvationen|Lös|Förenkla|Beräkna|Svar|Sätt in|Kontrollera|Kontroll|Derivera|Logaritmera)<\/p>/;
  for (const q of nya) {
    const allt = q.t + q.s + q.ledtrad + (q.spelDelar || []).map((d) => d.s + d.ledtrad + (d.fraga || '')).join('')
      + (q.alternativ || []).map((a) => a.txt + (a.kommentar || '')).join('');
    assert.doesNotMatch(allt, FORBJUDET, q.id);
    assert.doesNotMatch(allt, /[\t\x08\x0c]/, q.id + ': styrtecken (trasig LaTeX)');
    assert.ok(!allt.includes("\\'"), q.id + ': accent i stället för prim');
    assert.doesNotMatch(allt, GENERISK, q.id + ': allmän rubrik');
    assert.doesNotMatch(q.t, /<p>(Grafen visar|Tabellen visar)/, q.id + ': stilguiden');
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 15, q.id + ': för kort ledtråd');
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
  assert.match(Q('2.1678').t, /<svg/, '2.1678: figur');
});

test('mängdträning med deluppgifter: samma inledning, egna facit och stigande nivå', () => {
  const del = nya.filter((q) => q.spelDelning === 'deluppgifter').map((q) => q.id);
  assert.deepEqual(del, ['2.1684']);
  const q = Q('2.1684');
  assert.ok(q.spelIntro && q.t.startsWith(q.spelIntro));
  assert.deepEqual(q.spelDelar.map((d) => d.traningsniva), [1, 2, 3]);
  for (const d of q.spelDelar) assert.match(d.s, /facit-rubrik[^>]*>[^<]*\\\(/, d.etikett);
});

test('inga svar upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === 'derivata_a_x' && q.svarstyp !== 'alternativ' && q.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ')) {
    const krock = omr.filter((w) => w.id !== q.id && JSON.stringify(w.rättSvar) === JSON.stringify(q.rättSvar)).map((w) => w.id);
    assert.deepEqual(krock, [], q.id);
  }
});

test('svaren räknas om', () => {
  lika(svar('2.1666'), (x) => D((t) => 9 ** t, x), '2.1666');
  lika(svar('2.1667'), (x) => D((t) => -2 * 3 ** t, x), '2.1667');
  lika(svar('2.1669'), (x) => 3 ** x, '2.1669');
  nara(Math.exp(ln(svar('2.1670'))), Math.exp(ln(5)));
  nara(varde(svar('2.1671'), 0), D((t) => 4 * 2 ** t, 0), 1e-6);
  nara(svar('2.1672'), D((t) => 300 * 1.5 ** t, 0), 0.01);
  lika(svar('2.1674'), (x) => D((t) => 5 * 2 ** t - 3 * t, x), '2.1674');
  lika(svar('2.1675').replace('(3x)', '(3*x)'), (x) => D((t) => 2 ** (3 * t), x), '2.1675');
  nara(svar('2.1676'), (Math.exp(0.2) - 1) * 100, 0.01);
  nara(varde(svar('2.1677'), 0), D((t) => 10 ** t, 2), 1e-4);
  nara(svar('2.1678'), D((t) => 0.5 ** t, -1));
  lika(svar('2.1679'), (x) => D((t) => Math.exp(t * ln(3)), x), '2.1679');
  nara(svar('2.1680'), D((t) => 20000 * 1.03 ** t, 10), 0.01);
  nara(svar('2.1681'), D((t) => 60 * 0.75 ** t, 2));
  nara(svar('2.1682'), Math.exp(0.5));
  nara(svar('2.1683'), D((t) => 2.5 ** t, 1));
  { const f = (t) => 2 * 6 ** t, [a, b, x] = svar('2.1684'); nara(a, D(f, 0)); nara(b, D(f, 1)); nara(D(f, x), 100, 0.01); }
  nara(D((t) => 100 * 3 ** t, svar('2.1685')), 500, 0.1);
  { const m = svar('2.1686'), k = D((t) => 4 ** t, 0.5); nara(2 - k * 0.5, m); }
  { const [k, T] = svar('2.1687'); nara(Math.exp(k), 0.88, 1e-4); nara(Math.exp(ln(0.88) * T), 0.5, 1e-4); }
  nara(D((t) => 5 ** t, svar('2.1688')), 2, 1e-4);
  nara(D((t) => 250000 * 0.85 ** t, svar('2.1689')), -20000, 5);
  nara(varde(svar('2.1691'), 0), 1 / Math.E, 1e-9);
  nara(varde(svar('2.1692'), 0), D((t) => 3 * 2 ** t + 2 * 3 ** t, 0), 1e-6);
  { const t = svar('2.1693'); nara(D((s) => 250 * 1.2 ** s, t), D((s) => 800 * 1.1 ** s, t), 0.01); }
  { const a = svar('2.1694'), k = D((t) => 3 ** t, a); nara(3 ** a + k * (1 - a), 0, 1e-3); }
  { const [C, a] = svar('2.1695'); nara(C * a ** 0, 2); nara(D((t) => C * a ** t, 2), 18 * ln(3)); }
  { const a = svar('2.1696'); nara(1 + -4 * ln(a), 0, 1e-3); }
  nara(D((t) => svar('2.1697') * 1.05 ** t, 10), 1500, 0.01);
});

test('flervalens rätta svar', () => {
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('2.1668'), '\\(2^x\\)');
  assert.equal(ratt('2.1673'), '\\(a=0{,}5\\)');
  assert.match(ratt('2.1690'), /Modell \\\(A\\\)/);
  assert.ok(Math.exp(0.3) > 1.3);
});
