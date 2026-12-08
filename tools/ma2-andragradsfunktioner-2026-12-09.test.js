'use strict';
/* Ma2 andragradsfunktioner, påfyllnad 2026-12-09 (agent/MA2_ANDRAGRADSFUNKTIONER_2026-12-09.md):
   32 kort 2.1646–2.1677, nio omskrivna uppgiftstexter och 19 nya ledtrådar i äldre kort.
   Kontrollerar metadata, facit, flerval, svarsformat och att varje svar stämmer med funktionen. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'andragradsfunktioner';
const nya = B.filter((q) => q.tillagd === 'ma2 andragradsfunktioner 2026-12-09');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const lika = (id, v) => assert.deepEqual(Q(id).rättSvar, v, id);
const mangd = (id, f, n) => {
  const r = Q(id).rättSvar; assert.equal(r.length, n, id);
  for (const x of r) assert.ok(Math.abs(f(x)) < 1e-9, `${id} x=${x}`);
};
const fn = (s) => Function('x', 'return ' + s.replace(/,/g, '.').replace(/(\d)x/g, '$1*x').replace(/\^/g, '**'));
const sammaUttryck = (id, f) => { const g = fn(Q(id).rättSvar); for (const x of [-3.7, -1, 0, 0.5, 2, 6.1]) assert.ok(Math.abs(g(x) - f(x)) < 1e-9, id); };

test('32 kort 2.1646–2.1677 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1646 + i)));
  const niv = {}, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 2, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  assert.deepEqual(fam, { 'Egenskaper och funktionsvärden': 14, 'Bestämma andragradsfunktion från nollställen': 8,
    'Parameterfamiljer av andragradsfunktioner': 10 });
  assert.deepEqual(nya.filter((q) => q.miniräknare).map((q) => q.id), ['2.1674']);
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
    assert.doesNotMatch(q.s, /abc|\\frac\{-b\\pm/, q.id + ': pq-formeln, aldrig abc');
    if (q.kgInstruktion) {
      assert.doesNotMatch(q.kgInstruktion, /tecken/i, q.id);
      assert.doesNotMatch(q.kgInstruktion, /<(?!\/?(p|em|strong|br|span|sub|sup|b|i)\b)[A-Za-z]/, q.id + ': < före bokstav förstörs som HTML');
    }
    if (q.t.includes('<svg')) assert.match(q.t, /aria-label="/, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
  /* Figurerna där siffrorna skulle avslöja svaret har axlar utan siffror. */
  for (const id of ['2.1663', '2.1669']) assert.doesNotMatch(Q(id).t.replace(/aria-label="[^"]*"/, ''), />\s*-?\d+\s*</, id);
});

test('svarsformat', () => {
  for (const [id, svar] of [['2.1661', '-2x^2+2x+12'], ['2.1672', 'x^2-2x-15']])
    assert.deepEqual([Q(id).svarstyp, Q(id).svarFormat, Q(id).rättSvar], ['uttryck', 'förenklat_polynom', svar], id);
  sammaUttryck('2.1661', (x) => -2 * (x + 2) * (x - 3)); sammaUttryck('2.1672', (x) => (x + 3) * (x - 5));
  assert.deepEqual([Q('2.1670').svarFormat, Q('2.1670').rättSvar], ['intervall', 'c>16']);
  assert.match(Q('2.1670').kgInstruktion, /olikhet/);
  for (const id of ['2.1647', '2.1658', '2.1668']) assert.equal(Q(id).svarsstruktur, 'ordnad', id);
  for (const id of ['2.1646', '2.1652', '2.1660', '2.1669', '2.1673']) assert.equal(Q(id).svarsstruktur, 'mängd', id);
});

test('svaren stämmer', () => {
  mangd('2.1646', (x) => x * x + 2 * x - 8, 2); lika('2.1647', [2, 5]); assert.equal(-4 + 8 + 1, 5);
  lika('2.1649', 19); assert.equal(2 * 4 + 10 + 1, 19); lika('2.1650', -12); lika('2.1651', 2);
  mangd('2.1652', (x) => 3 * (x + 4) * (x - 1.5), 2); lika('2.1654', -5); lika('2.1656', -10); assert.equal(16 - 10, 6);
  lika('2.1658', [5, -4]); assert.equal(25 - 50 + 21, -4); lika('2.1659', 16); assert.equal(-4 + 8 + 12, 16);
  mangd('2.1660', (x) => x * x + 3 * x - 4 - 14, 2); lika('2.1662', -32); lika('2.1663', -1);
  lika('2.1664', 8); assert.equal(4 - 12 + 8, 0); lika('2.1665', -4); assert.equal(-4 * 4 + 3, -13); lika('2.1667', -8);
  lika('2.1668', [-2, -24]); assert.equal(-2 * 2 * -2, 8);
  mangd('2.1669', (x) => x * x - 2 * x - 3 - (x + 1), 2); lika('2.1671', 21.5); assert.equal(-5 * 4 + 40 + 1.5, 21.5);
  mangd('2.1673', (k) => (k / 2) ** 2 - (k + 3), 2); lika('2.1674', 4.375); assert.equal(-5 * (5 - 40) / 40, 4.375);
  lika('2.1675', -2); assert.equal(9 - (7 + 2), 0); lika('2.1676', -9); lika('2.1677', 5); assert.equal(2 * Math.sqrt(4 + 5), 6);
});

test('språkgranskning av äldre kort', () => {
  for (const id of ['2.40', '2.48', '2.74', '2.137', '2.297', '2.564', '2.567', '2.629', '2.631']) {
    const q = Q(id);
    for (const x of [q, ...(q.spelDelar || [])]) assert.doesNotMatch(String(x.t || '') + String(x.spelIntro || ''), /ges av|[Dd]essutom/, id);
  }
  for (const id of ['2.48', '2.245', '2.295', '2.296', '2.297', '2.299', '2.301', '2.302', '2.564', '2.567', '2.723', '2.724', '2.1161',
    '2.1162', '2.1164', '2.1166', '2.1169', '2.1170']) {
    assert.match(Q(id).ledtrad, /\\\(/, id); assert.ok(Q(id).ledtrad.replace(/<[^>]+>/g, '').length >= 25, id);
  }
  assert.doesNotMatch(Q('2.1169').ledtrad, /x=3/);
  assert.match(Q('2.137').spelDelar[1].ledtrad, /\\\(x\\\)/);
});

test('inget kort har samma svar som ett annat kort i området', () => {
  const v = (x) => JSON.stringify(x.rättSvar);
  const ovr = B.filter((x) => x.omr === OMR && x.svarstyp !== 'alternativ' && x.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ'))
    assert.deepEqual(ovr.filter((w) => w.id !== q.id && v(w) === v(q)).map((w) => w.id), [], q.id);
});
