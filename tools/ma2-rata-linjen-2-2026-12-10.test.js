'use strict';
/* Ma2 rata_linjens_ekvation, andra påfyllnaden 2026-12-10 (agent/MA2_RATA_LINJEN_2_2026-12-10.md):
   32 kort 1.1401–1.1432 (omgång 26). Kontrollerar metadata, nivåer, facit, flerval, figurernas texter och varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'rata_linjens_ekvation';
const nya = B.filter((q) => q.tillagd === 'ma2 räta linjen 2 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };

test('32 kort 1.1401–1.1432 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1401 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 1, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    assert.equal(q.miniräknare, q.id === '1.1432', q.id);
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

test('figurerna: texter och linjer inom bilden, texter med vit kant', () => {
  const medFigur = nya.filter((q) => /<svg/.test(q.t));
  assert.deepEqual(medFigur.map((q) => q.id), ['1.1401', '1.1411', '1.1424']);
  for (const q of medFigur) {
    const svg = q.t.match(/<svg[^>]*viewBox="0 0 ([\d.]+) ([\d.]+)"[\s\S]*?<\/svg>/);
    const [W, H] = [Number(svg[1]), Number(svg[2])];
    for (const m of svg[0].matchAll(/<text x="(-?[\d.]+)" y="(-?[\d.]+)"[^>]*text-anchor="(\w+)"([^>]*)>([^<]*)</g)) {
      const [x, y, anc, attr, s] = [Number(m[1]), Number(m[2]), m[3], m[4], m[5]];
      const w = 7 * s.length, xa = anc === 'end' ? x - w : anc === 'middle' ? x - w / 2 : x;
      assert.ok(xa >= 0 && xa + w <= W && y >= 12 && y <= H - 2, `${q.id}: ”${s}” utanför bilden`);
      assert.match(attr, /stroke="#fff"/, `${q.id}: ”${s}” saknar vit kant`);
    }
    for (const m of svg[0].matchAll(/<polyline points="([^"]+)"/g))
      for (const pt of m[1].split(' ')) {
        const [x, y] = pt.split(',').map(Number);
        assert.ok(x >= 0 && x <= W && y >= 0 && y <= H, `${q.id}: linje utanför bilden`);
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

test('varje svar stämmer', () => {
  const R = (id) => Q(id).rättSvar;
  const pa = (k, m) => (x) => k * x + m;
  const nara = (a, b) => assert.ok(Math.abs(a - b) < 1e-9, `${a} ≠ ${b}`);
  assert.equal(R('1.1401'), pa(0.5, -5)(0));
  assert.equal(5 * R('1.1404') + 2, -33);
  assert.equal(R('1.1407'), 22); nara(R('1.1408'), (2 - 5) / 5); nara(R('1.1410'), 2 / 5);
  assert.equal(pa(0.5, 7)(R('1.1411')), 0); assert.equal(R('1.1412'), 1.8 * 25 + 32);
  assert.deepEqual(R('1.1415'), [5, -2]); assert.equal(2 * 5, 10); assert.equal(-5 * -2, 10);
  assert.equal(R('1.1416'), 100 * (14 - -4) / 0.6 / 1); // 30 hundratal meter
  assert.equal(R('1.1417') * -4 - 3, 7);
  const [x, y] = R('1.1418'); assert.equal(3 * x - 1, y); assert.equal(-x + 4, y);
  assert.equal(R('1.1420'), -1.5 * (4 - -2));
  assert.equal(R('1.1421'), 200 * 8 + 300); assert.equal(200 * 2 + 300, 700); assert.equal(200 * 5 + 300, 1300);
  nara((R('1.1423') + 1) * 0.2, -1);
  assert.equal(45 * R('1.1425'), 15 * R('1.1425') + 2400);
  assert.equal((20 - 7) / (R('1.1426') - 1), 2);
  assert.equal(2 * -2 + R('1.1427'), -(-2) + 8);
  assert.deepEqual(R('1.1429'), [10, 5]); assert.equal(-2.5 * 10 + 30, 5); assert.equal(-1.5 * 10 + 20, 5);
  for (const k of R('1.1430')) assert.equal(k, k * k - 6);
  for (const k of R('1.1432')) { const m = 2 - 4 * k; nara(m * (-m / k) / 2, 18); }
  const ut = { '1.1405': 'y=3.5x', '1.1406': 'y=-6', '1.1409': 'y=-4x+5', '1.1413': 'y=0.5x+1', '1.1414': 'y=3x-2',
    '1.1422': 'y=-0.5x+2', '1.1424': 'y=x+2', '1.1428': 'y=-0.2x+6', '1.1431': 'y=-4x+8' };
  for (const [id, s] of Object.entries(ut)) { assert.equal(R(id), s, id); assert.equal(Q(id).svarFormat, 'uttryck', id); }
  assert.equal(pa(3.5, 0)(2), 7); assert.equal(pa(-4, 5)(-1), 9); assert.equal(pa(0.5, 1)(-4), -1); assert.equal(pa(3, -2)(1), 1);
  assert.equal(-1 * 3, -3); assert.equal(pa(1, 2)(2), 4); nara(pa(-0.2, 6)(5), 5); assert.equal(pa(-4, 8)(1), 4);
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('1.1402'), '\\(y=4x-1\\)'); assert.equal(ratt('1.1403'), '\\(y=-x+5\\)');
  assert.equal(ratt('1.1419'), '\\(y=-\\dfrac23x+4\\)');
});
