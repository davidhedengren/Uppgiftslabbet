'use strict';
/* Ma2 samband_roter_koefficienter, påfyllnad 2026-12-08 (agent/MA2_SAMBAND_ROTTER_2026-12-08.md):
   32 kort 2.1358–2.1389, tre omskrivna uppgiftstexter och 20 ledtrådar i äldre kort.
   Kontrollerar metadata, nivåer, facit, flerval och att alla svar räknas om. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'samband_roter_koefficienter';
const nya = B.filter((q) => q.tillagd === 'ma2 samband rötter 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const rot = (p, q) => { const d = Math.sqrt(p * p / 4 - q); return [-p / 2 - d, -p / 2 + d]; };
const lika = (id, v) => assert.deepEqual(Q(id).rättSvar, v, id);

test('32 kort 2.1358–2.1389 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1358 + i)));
  const niv = {}, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 2, q.id); assert.deepEqual(q.kurs, ['2b', '2c'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
    assert.equal(q.miniräknare, false, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  assert.deepEqual(fam, { 'Rötternas summa och produkt': 15, 'Från rötter till ekvation': 12, 'Rötter och koefficienter i grafer': 5 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera/;
  for (const q of nya) {
    assert.doesNotMatch(q.t + q.s + q.ledtrad, FORBJUDET, q.id);
    for (const k of ['t', 's', 'ledtrad']) assert.doesNotMatch(q[k], /[\u0000-\u001f]/, q.id + ': styrtecken i ' + k);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.match(q.s, /facit-svar/, q.id);
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 25, q.id + ': för kort ledtråd');
    if (q.t.includes('<svg')) assert.match(q.t, /aria-label="/, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
});

test('svaren räknas om', () => {
  lika('2.1358', -(-13)); lika('2.1359', -21); lika('2.1361', [-(4 + 7), 4 * 7]);
  lika('2.1362', 'x^2+9*x+18=0'); lika('2.1363', 'x^2-25=0'); lika('2.1364', -4 * 1);
  lika('2.1365', 21 - 9); lika('2.1366', 30 / 2); lika('2.1367', [3 + 5, 3 * 5]); lika('2.1368', -(2 + 6));
  lika('2.1370', [-4.5, 2]); lika('2.1371', [-24 / -8, -(-8 + 3)]); lika('2.1372', 11 / 2); lika('2.1373', -6 / -2);
  assert.deepEqual([...Q('2.1374').rättSvar].sort((a, b) => a - b), rot(-10, 21));
  lika('2.1375', [-(1 + (-7)), 1 * -7]); lika('2.1377', [0, -5]); lika('2.1378', [4, 3]); lika('2.1379', [-9, 20]);
  { const [a, b] = rot(-9, 18); assert.equal(b, 2 * a); lika('2.1380', 18); }
  { const [a, b] = rot(3, -10); lika('2.1381', a * a * b + a * b * b); }
  for (const a of Q('2.1382').rättSvar) assert.equal(a * a / 4 - 9, 0);
  lika('2.1383', [-(-1 + 6), -1 * 6]);
  { const [a, b] = rot(6, 4); assert.ok(Math.abs((a + 1) * (b + 1) - Q('2.1384').rättSvar) < 1e-9); }
  { const [a, b] = rot(-5, 3); const [p, q] = Q('2.1385').rättSvar; assert.ok(Math.abs(-p - 2 * (a + b)) < 1e-9 && Math.abs(q - 4 * a * b) < 1e-9); }
  { const q = Q('2.1386').rättSvar, [a, b] = rot(-7, q); assert.ok(Math.abs(a * a + b * b - 29) < 1e-9); }
  for (const p of Q('2.1388').rättSvar) assert.ok(rot(p, 12).every((x) => Math.abs(x - Math.round(x)) < 1e-9), p);
  assert.equal(Q('2.1388').rättSvar.length, 6);
  { const [a, b] = rot(-3, -1); const [p, q] = Q('2.1389').rättSvar; assert.ok(Math.abs(-p - (a * a + b * b)) < 1e-9 && Math.abs(q - a * a * b * b) < 1e-9); }
});

test('inget kort har samma svar som ett annat kort i området (som ma2-omgang-6)', () => {
  const v = (x) => JSON.stringify(x.rättSvar);
  const ovr = B.filter((x) => x.omr === OMR && x.svarstyp !== 'alternativ' && x.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ'))
    assert.deepEqual(ovr.filter((w) => w.id !== q.id && v(w) === v(q)).map((w) => w.id), [], q.id);
});

test('flervalens rätta svar', () => {
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('2.1360'), '\\(x^2-6x-7=0\\)');
  assert.equal(ratt('2.1369'), '\\(x^2+7x-18=0\\)');
  assert.equal(ratt('2.1376'), '\\(p\\lt 0\\) och \\(q\\gt 0\\)');
  assert.match(ratt('2.1387'), /^Nej, produkten/);
});

test('språkgenomläsningen av äldre kort', () => {
  assert.doesNotMatch(Q('2.22').t, /Dessutom/);
  for (const id of ['2.795', '2.1035']) assert.doesNotMatch(Q(id).t, /Motivera/, id);
  for (const q of B.filter((x) => x.omr === OMR)) {
    assert.doesNotMatch(q.ledtrad || '', /^<p>(Produkten är q\.|q är produkten av nollställena\.|Roten 0 ger faktorn x\.)<\/p>$/, q.id);
    assert.doesNotMatch(q.ledtrad || '', /Rötterna a och b ger/, q.id);
  }
  assert.doesNotMatch(Q('2.1031').ledtrad, /produkten är 10/);
  lika('2.22', ['(x^2-15x+26=0)', '(x^2-10x+21=0)', '(x^2-9x+20=0)']); lika('2.1024', 'x^2-5*x+6=0');
});
