'use strict';
/* Ma2 rata_linjens_ekvation, påfyllnad 2026-12-10 (agent/MA2_RATA_LINJEN_2026-12-10.md):
   32 kort 1.1369–1.1400 (omgång 25). Kontrollerar metadata, nivåer, facit, flerval, figurernas texter och varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'rata_linjens_ekvation';
const nya = B.filter((q) => q.tillagd === 'ma2 räta linjen 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };

test('32 kort 1.1369–1.1400 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1369 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 1, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    assert.equal(q.miniräknare, q.id === '1.1397', q.id);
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
  assert.equal(medFigur.length, 7);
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
  assert.equal(R('1.1369'), (0 - 6) / (2 - 0));
  assert.equal(R('1.1372'), 4 * 4 - 7); assert.equal(R('1.1375'), 5 + 2 * 1); assert.equal(R('1.1377'), 6);
  assert.deepEqual(R('1.1378'), [-1, 2]); assert.equal(-1 + 3, -2 * -1);
  assert.equal(R('1.1380'), 5 / 2);
  assert.equal(R('1.1381'), 2 / 3);
  assert.equal(R('1.1384'), 420 - 10 * (660 - 420) / 10);
  assert.deepEqual(R('1.1386'), [2, 5]); assert.equal(pa(4, -3)(2), pa(-2, 9)(2));
  assert.equal(R('1.1387'), -3 * -2 + 4); assert.equal(R('1.1388'), 24 / 3);
  assert.equal(R('1.1389'), 16 + 4 * 3);
  assert.equal(pa(R('1.1391'), 4)(-8), 0);
  assert.equal(3 * R('1.1392') - 1, R('1.1392') + 21);
  assert.equal(((R('1.1393') - 2) / (5 - 1)) * 2, -1);
  const k = (600 - 840) / 3, m = 840 - 2 * k; assert.equal(R('1.1394'), -m / k);
  assert.equal(R('1.1396'), (7 - -2) * 6 / 2);
  assert.equal(0.5 * R('1.1397') + 99, 1.25 * R('1.1397'));
  const [x, y] = R('1.1398'); assert.equal(y, 2 * x); assert.equal(y, -0.5 * x + 2.5);
  for (const a of R('1.1399')) { const xs = (5 + a) / 3; assert.ok(Math.abs(a * xs + 1 - (-xs + 5)) < 1e-12); }
  const ut = { '1.1370': 'y=2x+7', '1.1371': 'y=300x+250', '1.1379': 'y=-3x+4', '1.1382': 'y=-2x+2', '1.1383': 'y=2.5x+3',
    '1.1385': 'y=-0.5x+6', '1.1395': 'y=0.5x+4', '1.1400': 'y=-1.5x+6' };
  for (const [id, s] of Object.entries(ut)) { assert.equal(R(id), s, id); assert.equal(Q(id).svarFormat, 'uttryck', id); }
  // Kontroll av uttryckssvaren med givna punkter
  assert.equal(pa(-2, 2)(-1), 4); assert.equal(pa(-2, 2)(3), -4); assert.equal(pa(2.5, 3)(6), 18); assert.equal(pa(-0.5, 6)(2), 5);
  assert.equal(pa(0.5, 4)(-4), 2); assert.equal(pa(0.5, 4)(2), 5); assert.equal(pa(-1.5, 6)(2), 3); assert.equal(6 * 4 / 2, 12);
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('1.1373'), '\\(y=-0{,}5x+3\\)'); assert.equal(ratt('1.1374'), '\\(y=3x\\)');
  assert.equal(ratt('1.1376'), 'Ljuset blir 2 cm kortare varje timme.'); assert.equal(ratt('1.1390'), 'Linjerna är vinkelräta.');
});
