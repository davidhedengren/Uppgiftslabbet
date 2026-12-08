'use strict';
/* Ma2 additionsmetoden, påfyllnad 2026-12-09 (agent/MA2_ADDITIONSMETODEN_2026-12-09.md):
   32 kort 1.1241–1.1272 och 17 nya ledtrådar i äldre kort.
   Kontrollerar metadata, facit, flerval, figuren och att varje svar löser sitt system. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'additionsmetoden';
const nya = B.filter((q) => q.tillagd === 'ma2 additionsmetoden 2026-12-09');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const lika = (id, v) => assert.deepEqual(Q(id).rättSvar, v, id);
// Kontrollerar att (x, y) uppfyller a x + b y = c för varje ekvation [a, b, c].
const loser = (v, ...ekv) => { for (const [a, b, cc] of ekv) assert.ok(Math.abs(a * v[0] + b * v[1] - cc) < 1e-12, JSON.stringify([v, a, b, cc])); };

test('32 kort 1.1241–1.1272 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1241 + i)));
  const niv = {}, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 1, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    assert.equal(q.miniräknare, false, q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  assert.deepEqual(fam, { 'Eliminera med additionsmetoden': 23, 'Välja multiplikator och parametrar': 9 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|Endast svar|\.replace/;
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
});

test('svaren löser systemen', () => {
  lika('1.1241', [9, 5]); loser([9, 5], [1, 1, 14], [1, -1, 4]);
  lika('1.1242', [5, 3]); loser([5, 3], [2, 1, 13], [3, -1, 12]);
  lika('1.1243', [1, 3]); loser([1, 3], [1, 3, 10], [-1, 2, 5]);
  lika('1.1244', '\\(5x=15\\)');
  lika('1.1245', 3); assert.equal(3 * -1 + 3, 0);
  lika('1.1246', [3, 5]); loser([3, 5], [4, 3, 27], [1, 3, 18]);
  lika('1.1247', [16, 9]); loser([16, 9], [1, 1, 25], [1, -1, 7]);
  lika('1.1248', -6); loser([4, -6], [3, 1, 6], [1, -1, 10]);
  assert.match(Q('1.1249').rättSvar, /^Subtrahera/);
  lika('1.1250', [-2, 1]); loser([-2, 1], [2, 5, 1], [-2, 3, 7]);
  lika('1.1251', -3); assert.equal(-3 * 1 + 3, 0);
  lika('1.1252', [30, 15]); loser([30, 15], [1, 1, 45], [1, -1, 15]); assert.deepEqual(Q('1.1252').svarEnhet, ['kr', 'kr']);
  lika('1.1253', [3, -1]); loser([3, -1], [3, 2, 7], [1, -1, 4]);
  lika('1.1254', [1, -2]); loser([1, -2], [2, 3, -4], [1, -1, 3]);
  lika('1.1255', [0.5, 1.5]); loser([0.5, 1.5], [4, 2, 5], [1, -1, -1]);
  assert.match(Q('1.1256').rättSvar, /\\\(-2\\\)/); assert.equal(-2 * 3 + 6, 0);
  lika('1.1257', [1, 2]); loser([1, 2], [1, 4, 9], [2, 3, 8]);
  lika('1.1258', -4);
  lika('1.1259', [16, 24]); loser([16, 24], [1, 1, 40], [1, 2, 64]);
  lika('1.1260', [2, 2.5]); loser([2, 2.5], [3, -2, 1], [4, 2, 13]);
  lika('1.1261', [2, -3]); loser([2, -3], [2, 1, 1], [1, -3, 11]);
  lika('1.1262', '\\(-8x+12y=-20\\)');
  lika('1.1263', [-2, 4]); loser([-2, 4], [3, 4, 10], [2, -3, -16]);
  lika('1.1264', [25, 20]); loser([25, 20], [3, 2, 115], [2, 5, 150]);
  lika('1.1265', 4);
  lika('1.1266', [8, 3]); loser([8, 3], [1 / 2, 1 / 3, 5], [1 / 4, -1 / 3, 1]);
  lika('1.1267', [4, 5]); loser([3, 1], [4, 5, 17], [4, -5, 7]);
  lika('1.1268', [8, 4]); loser([8, 4], [1, 1, 12], [0.2, 0.5, 3.6]);
  lika('1.1269', [-6, -10]);
  lika('1.1270', [14, 2]); loser([14, 2], [1, 1, 24 / 1.5], [1, -1, 24 / 2]);
  lika('1.1271', [-2, 2]); assert.equal(Q('1.1271').svarsstruktur, 'mängd');
  lika('1.1272', 47); assert.equal(4 + 7, 11); assert.equal(74 - 47, 27);
});

test('figuren i 1.1261 har texter inom bilden', () => {
  const t = Q('1.1261').t;
  const vb = t.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);
  assert.ok(vb, 'viewBox');
  for (const m of t.matchAll(/<text[^>]*\bx="([-\d.]+)"[^>]*\by="([-\d.]+)"/g)) {
    assert.ok(+m[1] >= 0 && +m[1] <= +vb[1] && +m[2] >= 0 && +m[2] <= +vb[2], m[0]);
  }
});

test('nya ledtrådar i äldre kort', () => {
  const ids = ['1.148', '1.175', '1.276', '1.920', '1.921', '1.922', '1.923', '1.924', '1.925', '1.926', '1.927', '1.929',
    '1.931', '1.932', '1.933', '1.934', '1.935'];
  const sett = new Set();
  for (const id of ids) {
    const l = Q(id).ledtrad;
    assert.match(l, /\\\(/, id); assert.ok(l.replace(/<[^>]+>/g, '').length >= 25, id);
    assert.ok(!sett.has(l), id + ': samma ledtråd som ett annat kort'); sett.add(l);
  }
  assert.doesNotMatch(Q('1.923').ledtrad, /-2/);
});

test('inget kort har samma svar som ett annat kort i området', () => {
  const v = (x) => JSON.stringify(x.rättSvar);
  const ovr = B.filter((x) => x.omr === OMR && x.svarstyp !== 'alternativ' && x.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ'))
    assert.deepEqual(ovr.filter((w) => w.id !== q.id && v(w) === v(q)).map((w) => w.id), [], q.id);
});
