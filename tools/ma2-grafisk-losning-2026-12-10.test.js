'use strict';
/* Ma2 grafisk lösning av ekvationssystem, påfyllnad 2026-12-10 (agent/MA2_GRAFISK_LOSNING_2026-12-10.md):
   32 kort 1.1625–1.1656 (omgång 35). Kontrollerar metadata, nivåer, facit, flerval, figurer och varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'grafisk_losning_ekvationssystem';
const nya = B.filter((q) => q.tillagd === 'ma2 grafisk lösning 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };

test('32 kort 1.1625–1.1656 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1625 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 1, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    assert.equal(typeof q.miniräknare, 'boolean', q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|Endast svar|abc-formeln/;
  for (const q of nya) {
    const synlig = q.t.replace(/<svg[\s\S]*?<\/svg>/g, '') + q.s + q.ledtrad + (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' ');
    assert.doesNotMatch(synlig, FORBJUDET, q.id);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.equal((q.s.match(/<div/g) || []).length, (q.s.match(/<\/div>/g) || []).length, q.id + ': balanserade div');
    assert.doesNotMatch(q.s, /<p><\/p>/, q.id);
    assert.match(q.s, /facit-svar/, q.id);
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 20, q.id);
    assert.equal(q.kgInstruktion, undefined, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id);
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
});

test('figurerna: texter inom bilden', () => {
  const medFigur = nya.filter((q) => /<svg/.test(q.t));
  assert.deepEqual(medFigur.map((q) => q.id), ['1.1625', '1.1626', '1.1627', '1.1628', '1.1629', '1.1631', '1.1632', '1.1633', '1.1634', '1.1635', '1.1637', '1.1638', '1.1640', '1.1643', '1.1644', '1.1646', '1.1647', '1.1650', '1.1651', '1.1653']);
  for (const q of medFigur) {
    const svg = q.t.match(/<svg[^>]*viewBox="0 0 ([\d.]+) ([\d.]+)"[\s\S]*?<\/svg>/);
    const [W, H] = [Number(svg[1]), Number(svg[2])];
    for (const m of svg[0].matchAll(/<text x="(-?[\d.]+)" y="(-?[\d.]+)"[^>]*text-anchor="(\w+)"[^>]*>([^<]*)</g)) {
      const [x, y, anc, s] = [Number(m[1]), Number(m[2]), m[3], m[4]];
      const w = 7.5 * s.length, xa = anc === 'end' ? x - w : anc === 'middle' ? x - w / 2 : x;
      assert.ok(xa >= 0 && xa + w <= W && y >= 12 && y <= H - 2, `${q.id}: ”${s}” utanför bilden`);
    }
  }
});

test('inga svar och inga frågetexter upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === OMR);
  const text = (t) => t.replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, '').trim();
  for (const q of nya) {
    if (q.svarstyp !== 'alternativ') {
      const krock = omr.filter((w) => w.id !== q.id && w.svarstyp !== 'alternativ' && JSON.stringify(w.rättSvar) === JSON.stringify(q.rättSvar));
      assert.deepEqual(krock.map((w) => w.id), [], q.id);
    }
    assert.deepEqual(omr.filter((w) => w.id !== q.id && text(w.t) === text(q.t)).map((w) => w.id), [], q.id);
  }
});

/* Varje talpar ska ligga på båda kurvorna (skrivna som funktioner som ska bli 0). */
test('talparen är skärningspunkter', () => {
  const sys = {
    '1.1625': [(x, y) => y - x - 2, (x, y) => y + 2 * x - 8], '1.1626': [(x, y) => y - x + 2, (x, y) => y + 2 * x - 7],
    '1.1627': [(x, y) => y - x - 4, (x, y) => y + x], '1.1628': [(x, y) => y + 3, (x, y) => y - 2 * x - 1],
    '1.1630': [(x, y) => y - 3 * x + 2, (x, y) => y - x - 4], '1.1632': [(x, y) => y - x - 1, (x, y) => y + x - 7],
    '1.1634': [(x, y) => x + y - 5, (x, y) => x - y - 1], '1.1636': [(x, y) => y - 1.2 * x - 0.4, (x, y) => y + 0.8 * x - 5.4],
    '1.1637': [(x, y) => y - x - 0.5, (x, y) => y + x - 3.5], '1.1638': [(t, s) => s - 4 * t, (t, s) => s - 12 + 2 * t],
    '1.1640': [(x, y) => y + 2 * x + 5, (x, y) => y - x - 1], '1.1643': [(x, y) => x + 2 * y - 2, (x, y) => 3 * x - y - 13],
    '1.1646': [(x) => x + 1, (x, y) => y - 2 * x - 5], '1.1647': [(x, y) => y - 1.5 * x - 1, (x, y) => y + x - 5],
    '1.1649': [(t, n) => n - 12400 - 150 * t, (t, n) => n - 15100 + 120 * t],
  };
  for (const [id, ekv] of Object.entries(sys)) {
    const q = Q(id);
    assert.equal(q.svarsstruktur, 'ordnad', id); assert.equal(q.svarEtiketter.length, 2, id);
    const [x, y] = q.rättSvar;
    for (const f of ekv) assert.ok(Math.abs(f(x, y)) < 1e-9, id);
  }
  /* 1.1645: avrundad lösning inom toleransen från den exakta 31/11, 39/22. */
  const [x45, y45] = Q('1.1645').rättSvar;
  assert.ok(Math.abs(x45 - 31 / 11) < 0.01 && Math.abs(y45 - 39 / 22) < 0.01);
  assert.equal(3 * 31 / 11 + 2 * 39 / 22, 12); assert.ok(Math.abs(5 * 31 / 11 - 4 * 39 / 22 - 7) < 1e-12);
});

test('talsvar, mängder och flerval', () => {
  assert.equal(Q('1.1631').rättSvar, 15); assert.equal(100 + 8 * 15, 40 + 12 * 15);
  assert.equal(0.5 * Q('1.1633').rättSvar + 1, 4);
  const x35 = Q('1.1635').rättSvar; assert.equal(2 * x35 - 5, -x35 + 10);
  const x41 = Q('1.1641').rättSvar; assert.ok(Math.abs(15 + 3.2 * x41 - 3.8 * x41) < 1e-9);
  assert.equal(Q('1.1642').rättSvar, 'y=3x'); assert.equal(Q('1.1642').svarFormat, 'uttryck'); assert.equal(4 * 2 - 2, 3 * 2);
  for (const x of Q('1.1644').rättSvar) assert.equal(x * x, x + 2);
  for (const x of Q('1.1651').rättSvar) assert.equal(x * x - 3, 2 * x + 5);
  for (const id of ['1.1644', '1.1651', '1.1656']) assert.equal(Q(id).svarsstruktur, 'mängd', id);
  assert.equal(Q('1.1648').rättSvar, -2); assert.equal(-4 / 2, -2);
  /* 1.1650: triangel (0,1), (2,3), (0,5). */
  assert.equal(Q('1.1650').rättSvar, Math.abs(0 * (3 - 5) + 2 * (5 - 1) + 0 * (1 - 3)) / 2);
  /* 1.1652: hörnen (2,4), (−6,−4), (3,6; 0,8) med skolinjeformeln. */
  const P = [[2, 4], [-6, -4], [3.6, 0.8]];
  const A52 = Math.abs(P[0][0] * (P[1][1] - P[2][1]) + P[1][0] * (P[2][1] - P[0][1]) + P[2][0] * (P[0][1] - P[1][1])) / 2;
  assert.ok(Math.abs(Q('1.1652').rättSvar - A52) < 1e-9);
  /* 1.1653: minsta heltal där C är billigast. */
  const billigastC = (x) => 650 < 400 + 20 * x && 650 < 150 + 45 * x;
  assert.equal(Q('1.1653').rättSvar, [...Array(30).keys()].find(billigastC));
  assert.equal(Q('1.1654').rättSvar, -1); assert.equal((2 / 2) ** 2 + Q('1.1654').rättSvar, 0);
  const [k, x55, y55] = Q('1.1655').rättSvar; assert.equal((k / 2) ** 2 - 4, 0); assert.equal(y55, k * x55); assert.equal(y55, x55 * x55 + 4);
  for (const a of Q('1.1656').rättSvar) assert.equal(6 * Math.abs(6 / (a + 1)) / 2, 9);
  const ratt = (id) => Q(id).alternativ.find((v) => v.ratt).txt;
  assert.equal(ratt('1.1629'), String.raw`\((1,\ 3)\)`);
  assert.match(ratt('1.1639'), /x\\\)-koordinat/);
});

test('GeoGebra-korten har miniräknare, övriga inte', () => {
  for (const q of nya) assert.equal(q.miniräknare, q.geogebra, q.id);
  assert.deepEqual(nya.filter((q) => q.geogebra).map((q) => q.id), ['1.1636', '1.1641', '1.1645', '1.1649', '1.1652']);
});
