'use strict';
/* Ma2 kvadratkomplettering, påfyllnad 2026-12-09 (agent/MA2_KVADRATKOMPLETTERING_2026-12-09.md):
   32 kort 2.1582–2.1613, sju omskrivna uppgiftstexter och 18 nya ledtrådar i äldre kort.
   Kontrollerar metadata, facit, flerval, svarsformat och att varje kvadratkompletterad form är lika med uttrycket. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'kvadratkomplettering';
const nya = B.filter((q) => q.tillagd === 'ma2 kvadratkomplettering 2026-12-09');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const lika = (id, v) => assert.deepEqual(Q(id).rättSvar, v, id);
const mangd = (id, f, n) => {
  const r = Q(id).rättSvar; assert.equal(r.length, n, id);
  for (const x of r) assert.ok(Math.abs(f(x)) < 1e-9, `${id} x=${x}`);
};
/* Uttryck som "(x+2,5)^2-2,25" eller "2(x+3)^2-11" räknas om som funktioner av x. */
const fn = (s) => Function('x', 'return ' + s.replace(/,/g, '.').replace(/(\d)\(/g, '$1*(').replace(/(\d)x/g, '$1*x').replace(/\^/g, '**'));
const sammaUttryck = (id, f) => { const g = fn(Q(id).rättSvar); for (const x of [-3.7, -1, 0, 0.5, 2, 6.1]) assert.ok(Math.abs(g(x) - f(x)) < 1e-9, id); };

test('32 kort 2.1582–2.1613 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1582 + i)));
  const niv = {}, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 2, q.id); assert.deepEqual(q.kurs, ['2c'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
    assert.equal(q.miniräknare, false, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  assert.deepEqual(fam, { 'Skriva på kvadratkompletterad form': 12, 'Extrempunkt och ekvationer via kvadratkomplettering': 20 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|abc-formeln|\.replace/;
  for (const q of nya) {
    const alt = (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' ');
    assert.doesNotMatch(q.t.replace(/<svg[\s\S]*?<\/svg>/g, '') + q.s + q.ledtrad + alt, FORBJUDET, q.id);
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
});

test('svarsformat och kvadratkompletterade former', () => {
  const format = { '2.1583': 'kvadratkompletterat', '2.1584': 'kvadratkompletterat', '2.1593': 'förenklat_polynom',
    '2.1594': 'kvadratkompletterat', '2.1602': 'kvadratkompletterat', '2.1604': 'kvadratkompletterat', '2.1610': 'intervall' };
  for (const [id, f] of Object.entries(format)) assert.deepEqual([Q(id).svarstyp, Q(id).svarFormat], ['uttryck', f], id);
  sammaUttryck('2.1583', (x) => x * x + 8 * x + 20); sammaUttryck('2.1584', (x) => x * x - 2 * x + 6);
  sammaUttryck('2.1593', (x) => (x - 6) ** 2 + 2); sammaUttryck('2.1594', (x) => x * x + 5 * x + 4);
  sammaUttryck('2.1602', (x) => x * x + 18 * x + 90); sammaUttryck('2.1604', (x) => 2 * x * x + 12 * x + 7);
  lika('2.1610', 'k>9'); assert.match(Q('2.1610').kgInstruktion, /olikhet/);
});

test('svaren stämmer', () => {
  lika('2.1582', 49); lika('2.1585', 4); lika('2.1587', [-5, -3]); lika('2.1588', 12);
  mangd('2.1589', (x) => x * x - 2 * x - 24, 2); lika('2.1590', 3); lika('2.1591', 10); lika('2.1592', 64);
  mangd('2.1595', (x) => x * x + 2 * x - 8, 2); lika('2.1596', [5, 5]); assert.equal(25 - 50 + 30, 5);
  lika('2.1597', 14); mangd('2.1598', (x) => x * x - 6 * x + 4, 2);
  lika('2.1599', [48, -7]); lika('2.1600', -8); lika('2.1601', [-6, 6]);
  lika('2.1605', 21); assert.equal(-5 * 4 + 40 + 1, 21);
  lika('2.1606', 28); assert.equal(25 - 50 + 28, 3);
  lika('2.1607', 200); assert.equal(10 * (40 - 20), 200);
  mangd('2.1608', (x) => 2 * x * x - 8 * x - 10, 2);
  lika('2.1609', [3, 8]); assert.equal(-2 * 9 + 36 - 10, 8);
  lika('2.1611', 98); assert.equal(49 + 49, 98);
  lika('2.1612', 6); assert.equal(4 - 8 + 10, 6);
  lika('2.1613', 8); assert.equal((9 - 12 + 7) - (6 - 10), 8);
  /* Ingen lösning precis när k > 9 */
  for (const k of [8, 9, 10]) assert.equal(9 - k < 0, k > 9);
});

test('språkgranskning av äldre kort', () => {
  for (const id of ['2.88', '2.195', '2.585', '2.1007', '2.1230']) {
    const q = Q(id);
    for (const x of [q, ...(q.spelDelar || [])]) assert.doesNotMatch(String(x.t || '') + String(x.spelIntro || ''), /ges av/, id);
    assert.match(q.t, /Funktionen är \\\(f\(x\)=/, id);
  }
  assert.doesNotMatch(Q('2.190').t, /Endast svar/); assert.doesNotMatch(Q('2.190').t, /<p><\/p>/);
  assert.doesNotMatch(Q('2.1233').t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /markerad/);
  for (const id of ['2.19', '2.88', '2.190', '2.375', '2.376', '2.449', '2.584', '2.585', '2.1000', '2.1002', '2.1004', '2.1005',
    '2.1006', '2.1007', '2.1010', '2.1231']) assert.match(Q(id).ledtrad, /\\\(/, id);
  assert.ok(Q('2.1001').ledtrad.replace(/<[^>]+>/g, '').length >= 25);
});

test('inget kort har samma svar som ett annat kort i området', () => {
  const v = (x) => JSON.stringify(x.rättSvar);
  const ovr = B.filter((x) => x.omr === OMR && x.svarstyp !== 'alternativ' && x.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ'))
    assert.deepEqual(ovr.filter((w) => w.id !== q.id && v(w) === v(q)).map((w) => w.id), [], q.id);
});
