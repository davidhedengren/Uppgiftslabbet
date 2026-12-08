'use strict';
/* Ma2 jämföra exponential- och potensfunktioner, påfyllnad 2026-12-09 (agent/MA2_JAMFORA_EXP_POT_2026-12-09.md):
   32 kort 2.1614–2.1645, två omskrivna uppgiftstexter och 22 nya ledtrådar i äldre kort.
   Dessutom: kgInstruktion läggs in som HTML i Kunskapsgymmet, så "2<x<5" måste skrivas "2&lt;x&lt;5" (även 2.1546). */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'jamfora_exponential_potens';
const nya = B.filter((q) => q.tillagd === 'ma2 jamfora exp pot 2026-12-09');
const Q = (id, omr = OMR) => { const t = B.find((x) => x.id === id && x.omr === omr); assert.ok(t, id); return t; };
const lika = (id, v) => assert.deepEqual(Q(id).rättSvar, v, id);
const forsta = (f, fran) => { for (let x = fran; x < 500; x++) if (f(x)) return x; return null; };

test('32 kort 2.1614–2.1645 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1614 + i)));
  const niv = {}, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 2, q.id); assert.deepEqual(q.kurs, ['2b', '2c'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  assert.deepEqual(fam, { 'Klassificera funktionstyp': 8, 'Jämföra tillväxt och funktionsvärden': 15, 'Jämföra med grafer och tabeller': 9 });
  const mr = nya.filter((q) => q.miniräknare).map((q) => q.id);
  assert.deepEqual(mr, ['2.1618', '2.1629', '2.1632', '2.1635', '2.1636', '2.1637', '2.1639', '2.1640', '2.1641', '2.1642', '2.1644', '2.1645']);
  for (const q of nya) if (q.geogebra) assert.ok(q.miniräknare, q.id + ': GeoGebra innebär räknare');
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
  /* Figurernas kurvetiketter ligger inne i bilden (Plot.text tar datakoordinater). */
  for (const id of ['2.1630', '2.1643']) {
    for (const m of Q(id).t.matchAll(/<text x="(-?[\d.]+)" y="(-?[\d.]+)"/g)) {
      assert.ok(+m[1] >= 0 && +m[1] <= 380 && +m[2] >= 0 && +m[2] <= 320, `${id}: text utanför bilden (${m[1]}, ${m[2]})`);
    }
  }
});

test('kgInstruktion med olikheter förstörs inte när Kunskapsgymmet lägger in den som HTML', () => {
  for (const q of B) for (const x of [q, ...(q.spelDelar || [])]) {
    if (x.kgInstruktion) assert.doesNotMatch(x.kgInstruktion, /<(?!\/?(p|em|strong|br|span|sub|sup|b|i)\b)[A-Za-z]/, q.id);
  }
  assert.match(B.find((q) => q.id === '2.1546').kgInstruktion, /-2&lt;k&lt;2/);
  for (const id of ['2.1637', '2.1642']) assert.match(Q(id).kgInstruktion, /2&lt;x&lt;5/, id);
});

test('svaren stämmer', () => {
  lika('2.1617', [36, 32]); lika('2.1618', 10.24); assert.equal(2 ** 10 / 10 ** 2, 10.24);
  lika('2.1619', 'Konto A'); lika('2.1620', 'Planta A'); assert.ok(2 * 9 > 2 * 8);
  lika('2.1622', 3); assert.deepEqual([1, 2, 3, 4, 5, 6].filter((x) => x * x > 2 ** x), [3]);
  lika('2.1623', -17); lika('2.1625', 2.5); lika('2.1626', -2); lika('2.1627', 16); lika('2.1628', 27);
  lika('2.1629', 17); assert.equal(forsta((x) => 2 ** x > x ** 4, 2), 17);
  lika('2.1630', [3, 27]); lika('2.1631', '\\(y=3x^2\\)'); assert.deepEqual([1, 2, 4, 8].map((x) => 3 * x * x), [3, 12, 48, 192]);
  lika('2.1633', [2, 3]); lika('2.1635', 8); assert.equal(20 * 64, 5 * 256);
  lika('2.1636', 18); assert.equal(forsta((t) => 50 * 1.5 ** t > 200 * t * t, 1), 18);
  lika('2.1637', '1,24<x<16'); assert.deepEqual([Q('2.1637').svarstyp, Q('2.1637').svarFormat, Q('2.1637').tolerans], ['uttryck', 'intervall', 0.01]);
  assert.ok(Math.abs(2 ** 1.24 - 1.24 ** 4) < 0.02 && 2 ** 16 === 16 ** 4);
  lika('2.1638', [3, 2]); lika('2.1639', 5.0625);
  lika('2.1641', 19); assert.equal(forsta((n) => 2 ** n > 1000 * n * n, 1), 19);
  lika('2.1642', '0,36<x<9,95'); assert.equal(Q('2.1642').svarFormat, 'intervall');
  const d = (x) => 10 * x * x - 2 ** x; /* teckenbyte vid 0,36 och 9,95 */
  assert.ok(d(0.355) < 0 && d(0.365) > 0 && d(9.945) > 0 && d(9.955) < 0);
  lika('2.1643', [64, 256]);
  lika('2.1644', 59); assert.equal(forsta((x) => 2 ** x > x ** 10, 2), 59);
  lika('2.1645', 25); assert.equal(Array.from({ length: 200 }, (_, i) => i + 1).filter((n) => 2 * n ** 3 > 1.5 ** n).pop(), 25);
});

test('språkgranskning av äldre kort', () => {
  for (const id of ['2.27', '2.203']) assert.doesNotMatch(Q(id).t, /ungefär/, id);
  assert.match(Q('2.203').t, /för vilket heltal \\\(n\\\) modell B första gången är större/);
  for (const id of ['2.27', '2.68', '2.200', '2.202', '2.204', '2.456', '2.512', '2.577', '2.594', '2.757', '2.800', '2.801', '2.802',
    '2.803', '2.1183', '2.1185', '2.1186', '2.1188', '2.1189', '2.1190', '2.1192', '2.1194']) {
    assert.match(Q(id).ledtrad, /\\\(/, id);
    assert.doesNotMatch(Q(id).ledtrad, /ungefär|digitalt verktyg|sitter inte i exponenten/, id);
  }
});

test('inget kort har samma svar som ett annat kort i området', () => {
  const v = (x) => JSON.stringify(x.rättSvar);
  const ovr = B.filter((x) => x.omr === OMR && x.svarstyp !== 'alternativ' && x.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ'))
    assert.deepEqual(ovr.filter((w) => w.id !== q.id && v(w) === v(q)).map((w) => w.id), [], q.id);
});
