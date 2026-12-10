'use strict';
/* Ma2 linjära representationer, påfyllnad 2026-12-10 (agent/MA2_LINJARA_REPRESENTATIONER_2026-12-10.md):
   32 kort 1.1529–1.1560 (omgång 32). Kontrollerar metadata, nivåer, facit, flerval, figurer och varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'linjara_representationer';
const nya = B.filter((q) => q.tillagd === 'ma2 linjära representationer 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };

test('32 kort 1.1529–1.1560 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1529 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 1, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    assert.equal(q.miniräknare, q.id === '1.1556', q.id);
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
  assert.deepEqual(medFigur.map((q) => q.id), ['1.1535', '1.1536', '1.1537', '1.1540', '1.1545', '1.1546', '1.1550', '1.1552', '1.1555', '1.1557', '1.1558', '1.1560']);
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

/* Uttryck i x och t → JS-funktion. */
const f1 = (s) => Function('x', 't', 'return ' + s.replace(/^[A-Za-z]+=/, '').replace(/\^/g, '**').replace(/(\d)([xt(])/g, '$1*$2'));

test('formelsvaren stämmer med tabellerna, texterna och graferna', () => {
  const fall = {
    '1.1529': [[0, 2], [1, 6], [3, 14]], '1.1530': [[0, 10], [2, 9], [6, 7]], '1.1531': [[0, 30], [1, 45], [3, 75]],
    '1.1536': [[0, -2], [2, 4]], '1.1539': [[0, 450], [2, 1210]], '1.1541': [[2, 1], [4, 6], [6, 11], [10, 21]],
    '1.1542': [[-2, 7], [1, -2], [4, -11], [7, -20]], '1.1545': [[0, 1], [3, 3], [6, 5]], '1.1546': [[0, 10], [6, 40]],
  };
  for (const [id, pts] of Object.entries(fall)) {
    assert.equal(Q(id).svarFormat, 'uttryck', id);
    for (const [x, y] of pts) assert.ok(Math.abs(f1(Q(id).rättSvar)(x, 0) - y) < 1e-9, `${id} (${x}, ${y})`);
  }
  assert.equal(Q('1.1532').rättSvar, 'L=25-1.5t');
  for (const [t, L] of [[0, 25], [2, 22]]) assert.equal(f1(Q('1.1532').rättSvar)(0, t), L);
});

test('talsvar och lösningar stämmer', () => {
  assert.equal(Q('1.1534').rättSvar, 20 - 3 * 2);
  assert.equal(Q('1.1535').rättSvar, -2 * -2 + 6);
  assert.equal(Q('1.1538').rättSvar, -3 + 6);
  assert.equal(Q('1.1540').rättSvar, 60 / 4);
  assert.equal(9600 - 400 * Q('1.1543').rättSvar, 2000);
  assert.equal(42 - 1.5 * Q('1.1544').rättSvar, 0);
  assert.equal(Q('1.1547').rättSvar, 0.4 * 50 + 3);
  assert.equal(48 - 0.6 * Q('1.1549').rättSvar, 0);
  const x51 = Q('1.1551').rättSvar; assert.equal(0.8 * x51 + 120, 1.5 * x51 + 50);
  const x52 = Q('1.1552').rättSvar; assert.equal(30 - 2 * x52, 3 + x52);
  const [a, b] = Q('1.1553').rättSvar; assert.equal(3 * a + 2, 20); assert.equal(b, 3 * 10 + 2);
  assert.equal(2 * 600 + 2.5 * Q('1.1554').rättSvar, 1525);
  assert.equal(0.5 * Q('1.1555').rättSvar + 2, 0);
  const [m, pris] = Q('1.1556').rättSvar;
  for (const [n, y] of [[10, 1150], [25, 2125], [40, 3100]]) assert.equal(65 * n + m, y);
  assert.equal(pris, 65 * 100 + m);
  const x57 = Q('1.1557').rättSvar; assert.equal(150 * x57 + 400, 850 + 75 * x57);
  const [sx, sy] = Q('1.1558').rättSvar; assert.ok(Math.abs(sx - 5 / 3) < 1e-6 && Math.abs(sy - 8 / 3) < 1e-6);
  assert.deepEqual(Q('1.1558').tolerans, [0.01, 0.01]);
  const a59 = Q('1.1559').rättSvar; assert.equal((11 - a59) / 2, (2 * a59 + 1 - 11) / 4);
  const [t, s] = Q('1.1560').rättSvar; assert.ok(Math.abs(60 * t - (120 - 40 * t)) < 1e-9); assert.ok(Math.abs(s - 60 * t) < 1e-9);
  const ratt = (id) => Q(id).alternativ.find((x) => x.ratt).txt;
  assert.equal(ratt('1.1533'), 'Bilen gör av med 0,6 liter bensin per mil.');
  assert.equal(ratt('1.1537'), String.raw`\(y=-x+3\)`);
  assert.match(ratt('1.1548'), /3, 1, −1$/);
  assert.match(ratt('1.1550'), /x\\lt 4/);
});
