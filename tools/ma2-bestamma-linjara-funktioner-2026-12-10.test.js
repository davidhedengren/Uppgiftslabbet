'use strict';
/* Ma2 bestämma linjära funktioner, påfyllnad 2026-12-10 (agent/MA2_BESTAMMA_LINJARA_FUNKTIONER_2026-12-10.md):
   32 kort 1.1497–1.1528 (omgång 29). Kontrollerar metadata, nivåer, facit, flerval, figurer och varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'bestamma_linjara_funktioner';
const nya = B.filter((q) => q.tillagd === 'ma2 bestämma linjära funktioner 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };

/* Enkelt uttryck i x, y, a, n → JS-funktion för att jämföra en faktorisering med originalet i några punkter. */
const fn = (s) => Function('x', 'y', 'a', 'b', 'n', 'return ' + s.replace(/\^/g, '**').replace(/(\d)([xyabn(])/g, '$1*$2').replace(/([xyabn])([xyabn])/g, '$1*$2').replace(/\)\(/g, ')*(').replace(/([xyabn])\(/g, '$1*('));
const lika = (u, v) => { for (const t of [-2.3, -0.7, 0.4, 1.9, 3.1]) assert.ok(Math.abs(fn(u)(t, t + 0.3, t - 0.6, t + 1.1, t) - fn(v)(t, t + 0.3, t - 0.6, t + 1.1, t)) < 1e-9, `${u} ≠ ${v}`); };

test('32 kort 1.1497–1.1528 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1497 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 1, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    assert.equal(q.miniräknare, false, q.id);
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
  assert.deepEqual(medFigur.map((q) => q.id), ['1.1501', '1.1513', '1.1528']);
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



/* Linjens ekvation som facit: kontrollera att punkterna ligger på linjen. */
const linje = (svar) => {
  const h = svar.replace(/^[A-Za-z]\([a-z]\)=|^y=/, '').replace(/([a-z])/g, '*X').replace(/^\*X/, 'X').replace(/([+-])\*X/g, '$11*X')
    .replace(/\/(\d)\*X/, '/$1*X').replace(/\*\*X/g, '*X');
  return Function('X', 'return ' + h.replace(/^-X/, '-1*X'));
};
const ligger = (id, pkt) => { const f = linje(Q(id).rättSvar); for (const [x, y] of pkt) assert.ok(Math.abs(f(x) - y) < 1e-9, `${id}: (${x}, ${y})`); };

test('ekvationerna går genom rätt punkter', () => {
  ligger('1.1497', [[1, 1], [3, 7]]); ligger('1.1498', [[0, 6], [2, 0]]); ligger('1.1499', [[2, 1], [0, 9]]);
  ligger('1.1500', [[0, 7], [2, 13]]); ligger('1.1501', [[0, -3], [2, 1]]); ligger('1.1502', [[0, 200], [3, 320]]);
  ligger('1.1505', [[0, 0], [3, -3]]); ligger('1.1507', [[0, 5], [3, 14]]); ligger('1.1509', [[-2, 2], [4, 5]]);
  ligger('1.1510', [[2, -1], [5, -7]]); ligger('1.1511', [[-2, -1], [2, 5]]); ligger('1.1512', [[3, 2], [0, 3]]);
  ligger('1.1513', [[0, 120], [8, 0]]); ligger('1.1516', [[6, 0], [0, -3]]); ligger('1.1519', [[5, 10], [1, -2]]);
  ligger('1.1522', [[4, 1], [0, 3]]); ligger('1.1527', [[1, 1], [2, 7]]); ligger('1.1528', [[2, 5], [0, 4]]);
  assert.equal(linje(Q('1.1519').rättSvar)(1) + linje(Q('1.1519').rättSvar)(3), 2);
  const f = linje(Q('1.1527').rättSvar); for (const x of [-1, 0.5, 3]) assert.ok(Math.abs(f(2 * x) - (2 * f(x) + 5)) < 1e-9);
});

test('talsvar stämmer', () => {
  const v = (id) => Q(id).rättSvar;
  assert.equal(v('1.1503'), (64 - 28) / (5 - 2)); assert.equal(v('1.1504'), (-3 - 9) / (2 + 2)); assert.equal(v('1.1508'), 250 + 100);
  assert.equal(v('1.1514'), 25 - 3 * (33 - 25) / 4); assert.equal(v('1.1515'), 1500 - 2 * (3900 - 1500) / 4);
  assert.equal(v('1.1517'), (-3 - 5) / 4); assert.ok(Math.abs(v('1.1520') - 46 / 0.08) < 1e-9);
  assert.equal(v('1.1521'), 2 * 5 + 4); assert.equal(15 * v('1.1523') + 50, 12 * v('1.1523') + 95);
  const k = v('1.1524'); assert.equal(0.5 * (-6 / k) * 6, 12);
  assert.equal(26 - 2 * v('1.1525'), 30 - 3 * v('1.1525'));
  const a = v('1.1526'); assert.equal((8 - a) / (a - 2), 3);
  const ratt = (id) => Q(id).alternativ.find((x) => x.ratt).txt;
  assert.equal(ratt('1.1506'), '\\(y=-2x+4\\)'); assert.equal(ratt('1.1518'), '\\(K(x)=0{,}5x+99\\)');
});
