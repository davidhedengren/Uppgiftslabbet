'use strict';
/* Ma2 andragradsekvationer – tillämpningar, påfyllnad 2026-12-09 (agent/MA2_ANDRAGRADSEKVATIONER_TILLAMPNINGAR_2026-12-09.md):
   32 kort 2.1742–2.1773 (omgång 15). Kontrollerar metadata, nivåer, facit, flerval, figurerna och att varje svar stämmer. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'andragradsekvationer_tillampningar';
const nya = B.filter((q) => q.tillagd === 'ma2 andragradsekvationer tillampningar 2026-12-09');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const lika = (id, v) => assert.deepEqual(Q(id).rättSvar, v, id);
const nara = (id, v, tol = 1e-9) => assert.ok(Math.abs(Q(id).rättSvar - v) < tol, id + ' ' + Q(id).rättSvar);
const pq = (p, q) => { const d = Math.sqrt((p / 2) ** 2 - q); return [-p / 2 - d, -p / 2 + d]; };

test('32 kort 2.1742–2.1773 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1742 + i)));
  const niv = {}, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 2, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  assert.deepEqual(fam, { 'Andragradsekvationer i geometri': 17, 'Talproblem och villkor': 15 });
  assert.deepEqual(nya.filter((q) => q.miniräknare).map((q) => q.id), ['2.1748', '2.1759', '2.1763', '2.1773']);
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|abc-formeln|Endast svar/;
  const GENERISK = /facit-rubrik">(Steg \d+|Lös|Lös ekvationen|Förenkla|Beräkna|Svar|Kontroll|Lösningarna|Längden|Basen)<\/p>/;
  for (const q of nya) {
    const alt = (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' ');
    assert.doesNotMatch(q.t + q.s + q.ledtrad + alt, FORBJUDET, q.id);
    for (const k of ['t', 's', 'ledtrad']) assert.doesNotMatch(q[k], /[\u0000-\u001f]/, q.id + ': styrtecken i ' + k);
    assert.doesNotMatch(q.s, GENERISK, q.id + ': allmän rubrik');
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.match(q.s, /facit-svar/, q.id);
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 25, q.id + ': för kort ledtråd');
    assert.equal(q.kgInstruktion, undefined, q.id);
    if (/pq-formeln/.test(q.s)) assert.match(q.s, /x\^2|n\^2|v\^2/, q.id + ': normalform före pq-formeln');
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
});

test('inga svar upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === OMR && q.svarstyp !== 'alternativ' && q.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ')) {
    const krock = omr.filter((w) => w.id !== q.id && JSON.stringify(w.rättSvar) === JSON.stringify(q.rättSvar)).map((w) => w.id);
    assert.deepEqual(krock, [], q.id);
  }
});

test('svaren stämmer', () => {
  lika('2.1742', 25); lika('2.1744', 11); lika('2.1745', [0, 5]); lika('2.1746', 18); lika('2.1747', [-5, 5]);
  nara('2.1748', Math.sqrt(50)); lika('2.1750', 22); lika('2.1751', [3, -7]); lika('2.1752', 3.5); lika('2.1753', 13);
  assert.equal(25 ** 2, 625); assert.equal(3 * 6 * 6, 108); assert.equal(3.5 ** 2, 12.25); assert.equal((13 - 1) ** 2, 144);
  lika('2.1754', [3, -4]); assert.deepEqual(pq(1, -12), [-4, 3]);
  lika('2.1755', [8, 13]); assert.equal(8 * 13, 104);
  lika('2.1756', [11, 13]); assert.equal(11 * 13, 143);
  lika('2.1757', [10, 24]); assert.equal(10 ** 2 + 24 ** 2, 26 ** 2);
  lika('2.1758', 15); assert.equal((15 * 12) / 2, 90);
  nara('2.1759', 2.5); assert.equal(30 * 2.5 + 20 * 2.5 - 2.5 ** 2, 118.75);
  lika('2.1760', 14); assert.equal((14 * 15) / 2, 105);
  lika('2.1761', [24, 14]); assert.equal(24 * 14, 336); assert.equal(30 - 24, 20 - 14);
  nara('2.1763', -1 + Math.sqrt(31)); { const x = Q('2.1763').rättSvar; assert.ok(Math.abs(((2 * x + 4) * x) / 2 - 30) < 1e-9); }
  lika('2.1764', 60); assert.equal(240 / 60 - 240 / 80, 1);
  lika('2.1765', [7, 24]); assert.equal(7 + 24 + 25, 56);
  lika('2.1766', [50, 70]); for (const x of [50, 70]) assert.equal(x * (1200 - 10 * x), 35000);
  lika('2.1767', [13, 8]); assert.equal(13 * 8, 104); assert.equal(13 - 3, 8 + 2);
  lika('2.1768', [5, 9]); assert.equal(25 + 81, 106);
  lika('2.1769', [10, 40]); assert.equal(10 * 40, 400); assert.equal(2 * 10 + 40, 60);
  lika('2.1770', [10, 15]); assert.ok(Math.abs(1 / 10 + 1 / 15 - 1 / 6) < 1e-12);
  lika('2.1771', 3); assert.equal(3 ** 2 + 4 ** 2, 25); assert.equal(4 ** 2 + 3 ** 2, 25);
  lika('2.1772', [-8, 8]); for (const p of [-8, 8]) { const [a, b] = pq(p, 12).sort((u, v) => Math.abs(u) - Math.abs(v)); assert.ok(Math.abs(b - 3 * a) < 1e-9); }
  nara('2.1773', (1 + Math.sqrt(5)) / 2); { const x = Q('2.1773').rättSvar; assert.ok(Math.abs(x - 1 / (x - 1)) < 1e-9); }
});

test('flerval och ordnade svar', () => {
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('2.1743'), '\\(x(x+4)=45\\)'); assert.equal(ratt('2.1749'), 'Lösningen \\(x=-6\\).');
  assert.equal(ratt('2.1762'), 'Bredden är 8 cm.');
  for (const id of ['2.1755', '2.1756', '2.1757', '2.1761', '2.1765', '2.1767', '2.1768', '2.1769', '2.1770']) {
    assert.equal(Q(id).svarsstruktur, 'ordnad', id);
    assert.equal(Q(id).svarEtiketter.length, 2, id);
  }
});

test('figurerna har texter inom bilden', () => {
  for (const id of ['2.1759', '2.1769', '2.1773']) {
    const t = Q(id).t, vb = t.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);
    assert.ok(vb, id + ' viewBox');
    for (const m of t.matchAll(/<text[^>]*\bx="([-\d.]+)"[^>]*\by="([-\d.]+)"/g))
      assert.ok(+m[1] >= 0 && +m[1] <= +vb[1] && +m[2] >= 0 && +m[2] <= +vb[2], id + ' ' + m[0]);
  }
});
