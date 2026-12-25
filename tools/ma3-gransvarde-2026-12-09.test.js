'use strict';
/* Ma3c gransvarde, påfyllnad 2026-12-09 (agent/MA3_GRANSVARDE_2026-12-09.md):
   32 kort 1.1496–1.1527. Kontrollerar metadata, nivåer, facit, flerval, unika svar i området och räknar om alla svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 gransvarde 2026-12-09');
const FLYTT_1217 = new Set(['1.483', '1.941', '1.1568', '1.1661', '1.1666', '1.1670', '1.1502', '1.1517', '3.51', '3.816', '1.1516', '1.1579', '1.1679', '1.276', '1.277', '1.1687']); // 2026-12-17: ensidiga gränsvärden flyttade till deriverbarhet (tools/mato1-gransvarde-nivaer-2026-12-17.py)
const Q = (id) => { const t = nya.find((x) => x.id === id); assert.ok(t, id); return t; };
const svar = (id) => Q(id).rättSvar;
const lim = (f, a, h = 1e-6) => (f(a - h) + f(a + h)) / 2;
const oo = (f) => f(1e7);
const nara = (a, b, e = 1e-5, m = '') => assert.ok(Math.abs(a - b) < e, `${m} ${a} ≠ ${b}`);

test('32 kort 1.1496–1.1527 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1496 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, FLYTT_1217.has(q.id) ? 'deriverbarhet' : 'gransvarde', q.id);
    assert.equal(q.kap, FLYTT_1217.has(q.id) ? 3 : 1, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    assert.equal(q.miniräknare, false, q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  // 2026-12-17: 1.1501, 1.1504, 1.1506 och 1.1507 nivå 1 → 2, 1.1515 nivå 2 → 3; 1.1502, 1.1516 och 1.1517 i deriverbarhet.
  assert.equal(Q('1.1502').traningsniva, 2); // 21 december, välj sida före insättning
  assert.deepEqual(niv, { 1: 7, 2: 14, 3: 7, 4: 4 });
  assert.deepEqual(fam, { 'Beräkna gränsvärden': 14, 'Gränsvärden när x växer obegränsat och i modeller': 10, 'Gränsvärden med parameter': 5, 'Vänster- och högergränsvärden': 3 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|abc-formeln/;
  for (const q of nya) {
    assert.doesNotMatch(q.t + q.s + q.ledtrad, FORBJUDET, q.id);
    assert.doesNotMatch(q.t + q.s, /[\t\x08\x0c]/, q.id + ': styrtecken (trasig LaTeX)');
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 25, q.id + ': för kort ledtråd');
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
});

test('mängdträning med deluppgifter: samma inledning, egna facit och nivåer', () => {
  const del = nya.filter((q) => q.spelDelning === 'deluppgifter').map((q) => q.id);
  assert.deepEqual(del, ['1.1496', '1.1499', '1.1502', '1.1510', '1.1517']);
  for (const id of del) {
    const q = Q(id);
    assert.equal(q.svarstyp, 'flera_delar', id);
    assert.equal(q.spelDelar.length, q.rättSvar.length, id);
    assert.ok(q.spelIntro && q.t.startsWith(q.spelIntro), id + ': gemensam inledning');
    for (const d of q.spelDelar) {
      assert.match(d.s, /facit-steglista/, id + d.etikett);
      assert.match(d.s, /facit-rubrik[^>]*>[^<]*\\\(/, id + d.etikett + ': rubrik med formel');
      assert.ok(d.traningsniva >= 1 && d.traningsniva <= q.traningsniva, id + d.etikett);
    }
    assert.ok(q.spelDelar.every((d, i) => i === 0 || d.traningsniva >= q.spelDelar[i - 1].traningsniva), id + ': stigande nivå');
  }
});

test('inga talsvar upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === 'gransvarde' && q.svarstyp !== 'alternativ' && q.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ')) {
    const krock = omr.filter((w) => w.id !== q.id && JSON.stringify(w.rättSvar) === JSON.stringify(q.rättSvar)).map((w) => w.id);
    assert.deepEqual(krock, [], q.id);
  }
});

test('svaren räknas om', () => {
  assert.deepEqual(svar('1.1496'), [2 * 9 - 5, -1 - 2, -4 / 2]);
  nara(oo((x) => 12 / x - 8), svar('1.1497'));
  assert.deepEqual(svar('1.1499'), [-2, -1 - 4]);
  nara(lim((x) => 3 * (x * x + x + 1), 1), svar('1.1500'));
  nara(21 + 70 * Math.exp(-0.05 * 1e4), svar('1.1501'));
  assert.deepEqual(svar('1.1502'), [3 ** 2 - 4, 3 + 1]);
  nara(oo((x) => (2 - 11 * x) / x), svar('1.1504'));
  assert.equal((9 - 1) / (-3 + 1), svar('1.1505'));
  nara(55 * (1 - Math.exp(-200)), svar('1.1506'));
  assert.equal(2 * svar('1.1507') + 3, 0);
  nara(lim((x) => (x * x + x - 12) / (x + 4), -4), svar('1.1508'));
  nara(lim((x) => (4 * x * x - 9 * x) / x, 0), svar('1.1509'));
  { const g = (x) => x * x + 2 * x - 3; assert.deepEqual(svar('1.1510'), [Math.round(lim((x) => g(x) / (x - 1), 1)), Math.round(lim((x) => g(x) / (x + 3), -3))]); }
  nara(lim((x) => (3 * x - 6) / (x * x - 4), 2), svar('1.1511'));
  nara(oo((x) => (10 * x + 1) / (4 * x - 3)), svar('1.1512'));
  nara(oo((x) => (3000 + 35 * x) / x), svar('1.1513'), 1e-3);
  nara(oo((t) => 90 * t / (t + 3)), svar('1.1514'), 1e-4);
  { const k = svar('1.1515'); assert.equal(9 + 3 * k + 6, 0); }
  assert.deepEqual(svar('1.1517'), [1 + 1, -2 * 1 + 1]);
  nara(lim((x) => (x ** 3 - x * x) / (x * x + x - 2), 1), svar('1.1518'));
  { const f = (x) => x * x - 7 * x; nara((f(2 + 1e-7) - f(2)) / 1e-7, svar('1.1519'), 1e-4); }
  nara(oo((x) => Math.sqrt(4 * x * x + 5) / (3 * x)), svar('1.1520'));
  { const a = svar('1.1521'); nara(oo((x) => (a * x * x + 1) / (4 * x * x - x)), 5); }
  nara(lim((x) => (Math.sqrt(x) - 4) / (x - 16), 16), svar('1.1522'));
  { const k = svar('1.1523'); nara(oo((x) => (k * x + 3) / (2 * x - 1)), lim((x) => (x * x + 6 * x - 7) / (x - 1), 1)); }
  { const [a, L] = svar('1.1524'); assert.equal(8 + 2 * a - 4, 0); nara(lim((x) => (x ** 3 + a * x - 4) / (x - 2), 2), L); }
  { const a = 300 * (1 + 9); nara(a / (1 + 9 * Math.exp(-0.4 * 1e3)), svar('1.1525')); }
  nara(lim((x) => ((3 + x) ** 3 - 27) / x, 0), svar('1.1526'));
  { const x = 30; nara((7 * Math.exp(x) + 4) / (2 * Math.exp(x) + Math.exp(-x)), svar('1.1527'), 1e-9); }
});

test('flervalens rätta svar', () => {
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.match(ratt('1.1498'), /\\infty\}\\d?frac\{5\}\{x\}/);
  assert.match(ratt('1.1503'), /frac00/);
  assert.match(ratt('1.1516'), /gränsvärde saknas/);
});
