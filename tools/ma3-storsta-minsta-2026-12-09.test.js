'use strict';
/* Ma3c storsta_minsta, påfyllnad 2026-12-09 (agent/MA3_STORSTA_MINSTA_2026-12-09.md):
   32 kort 3.1561–3.1592. Kontrollerar metadata, nivåer, facit, deluppgifter, flerval, unika svar i området och räknar om
   alla svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 storsta_minsta 2026-12-09');
const Q = (id) => { const t = nya.find((x) => x.id === id); assert.ok(t, id); return t; };
const svar = (id) => Q(id).rättSvar;
// största och minsta värde av f på [a, b], numeriskt med fin indelning
const extrem = (f, a, b, n = 200000) => {
  let mx = -Infinity, mn = Infinity;
  for (let i = 0; i <= n; i++) { const y = f(a + ((b - a) * i) / n); mx = Math.max(mx, y); mn = Math.min(mn, y); }
  return [mx, mn];
};
const nara = (a, b, e = 1e-6, m = '') => assert.ok(Math.abs(a - b) < e, `${m} ${a} ≠ ${b}`);

test('32 kort 3.1561–3.1592 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '3.' + (1561 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'storsta_minsta', q.id);
    assert.equal(q.kap, 3, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 10, 2: 9, 3: 8, 4: 5 });
  assert.deepEqual(fam, { 'Största och minsta värde på ett intervall': 21, 'Extremvärden och värdemängd': 11 });
  const mr = ['3.1583', '3.1586', '3.1592'];
  for (const q of nya) assert.equal(q.miniräknare, mr.includes(q.id), q.id);
});

test('facit, ledtrådar, stil och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|abc-formeln/;
  const GENERISK = /facit-rubrik">(Steg \d+|Lös ekvationen|Lös|Förenkla|Beräkna|Svar|Sätt in|Kontrollera|Kontroll|Lös med pq-formeln|Derivera)<\/p>/;
  for (const q of nya) {
    const allt = q.t + q.s + q.ledtrad + (q.spelDelar || []).map((d) => d.s + d.ledtrad + (d.fraga || '')).join('')
      + (q.alternativ || []).map((a) => a.txt + (a.kommentar || '')).join('');
    assert.doesNotMatch(allt, FORBJUDET, q.id);
    assert.doesNotMatch(allt, /[\t\x08\x0c]/, q.id + ': styrtecken (trasig LaTeX)');
    assert.ok(!allt.includes("\\'"), q.id + ': accent i stället för prim');
    assert.doesNotMatch(allt, GENERISK, q.id + ': allmän rubrik');
    assert.doesNotMatch(q.t, /<p>(Grafen visar|Tabellen visar|Teckentabellen gäller)/, q.id + ': stilguiden');
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 25, q.id + ': för kort ledtråd');
    assert.doesNotMatch(q.t, /decimal/, q.id + ': svarsinstruktion i uppgiftstexten');
    assert.doesNotMatch(q.t, /abc-formeln/, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
  assert.equal(Q('3.1583').kgInstruktion, 'Svara med två decimaler.');
});

test('mängdträning med deluppgifter: samma inledning, egna facit och stigande nivå', () => {
  const del = nya.filter((q) => q.spelDelning === 'deluppgifter').map((q) => q.id);
  assert.deepEqual(del, ['3.1561', '3.1571']);
  for (const id of del) {
    const q = Q(id);
    assert.equal(q.svarstyp, 'flera_delar', id);
    assert.equal(q.spelDelar.length, q.rättSvar.length, id);
    assert.ok(q.spelIntro && q.t.startsWith(q.spelIntro), id + ': gemensam inledning');
    for (const d of q.spelDelar) {
      assert.match(d.s, /facit-steglista/, id + d.etikett);
      assert.match(d.s, /facit-rubrik[^>]*>[^<]*\\\(/, id + d.etikett + ': rubrik med formel');
      assert.doesNotMatch(d.ledtrad + (d.fraga || ''), /som i [a-d]\)|från [a-d]\)/, id + d.etikett + ': hänvisar till annan del');
    }
    assert.ok(q.spelDelar.every((d, i) => i === 0 || d.traningsniva >= q.spelDelar[i - 1].traningsniva), id + ': stigande nivå');
  }
});

test('inga talsvar upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === 'storsta_minsta' && q.svarstyp !== 'alternativ' && q.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ')) {
    const krock = omr.filter((w) => w.id !== q.id && JSON.stringify(w.rättSvar) === JSON.stringify(q.rättSvar)).map((w) => w.id);
    assert.deepEqual(krock, [], q.id);
  }
});

test('svaren räknas om', () => {
  const { exp, log } = Math;
  assert.deepEqual(svar('3.1561'), [extrem((x) => x ** 3 + 2 * x, 0, 2)[0], extrem((x) => 5 - x ** 3, -1, 2)[1], extrem((x) => x * x + 4 * x, 0, 3)[0]].map(Math.round));
  assert.deepEqual(svar('3.1562'), extrem((x) => x * x - 2 * x - 1, -1, 4).map((v) => Math.round(v)));
  assert.equal(svar('3.1565'), '\\(-3\\le y\\le6\\)');
  { const N = (t) => t ** 3 - 6 * t * t + 9 * t + 3; assert.deepEqual(svar('3.1566'), extrem(N, 0, 4).map((v) => Math.round(v))); }
  { const [, mn] = extrem((x) => -((x - 1) ** 2) + 4, -2, 3); nara(mn, -5); assert.equal(svar('3.1568'), -2); }
  assert.deepEqual(svar('3.1571'), [extrem((x) => x ** 3 - 12 * x, -3, 0)[0], extrem((x) => x ** 3 - 12 * x, 0, 3)[1], extrem((x) => x ** 3 - 12 * x, -1, 5)[0]].map(Math.round));
  nara(extrem((x) => x * x + 6 * x + 20, -20, 20)[1], svar('3.1572'), 1e-6);
  nara(extrem((x) => 12 - x * x, -1, 4)[1], svar('3.1573'));
  nara(extrem((t) => t * t - 8 * t + 6, 0, 6)[1], svar('3.1574'));
  { const [mx, mn] = extrem((x) => 2 * x ** 3 - 3 * x * x - 12 * x, -2, 3); assert.deepEqual(svar('3.1575'), [Math.round(mx), Math.round(mn)]); }
  { const [mx, mn] = extrem((x) => x ** 3 - 3 * x + 1, -2, 2); assert.deepEqual(svar('3.1576'), [Math.round(mn), Math.round(mx)]); }
  nara(extrem((t) => 0.4 * (12 * t - t * t), 0, 12)[0], svar('3.1577'));
  { const [mx] = extrem((x) => x ** 3 - 3 * x * x, 1, 4); assert.equal(svar('3.1578'), `\\(${mx}\\)`); }
  { const [mx, mn] = extrem((x) => x ** 4 - 4 * x ** 3, -1, 4); assert.deepEqual(svar('3.1580'), [Math.round(mx), Math.round(mn)]); }
  assert.equal(svar('3.1581'), 14 / 2);
  nara(extrem((x) => 24 * x - 2 * x ** 3, 0, Math.sqrt(12))[0], svar('3.1582'));
  { const [mx, mn] = extrem((x) => exp(x) - 2 * x, 0, 2); assert.deepEqual(svar('3.1583'), [+mx.toFixed(2), +mn.toFixed(2)]); nara(mn, 2 - 2 * log(2), 1e-6); }
  { const [mx, mn] = extrem((x) => -(x ** 3) + 3 * x * x + 9 * x, -2, 4); assert.deepEqual(svar('3.1585'), [Math.round(mn), Math.round(mx)]); }
  { const [mx, mn] = extrem((t) => 0.1 * t ** 3 - 1.8 * t * t + 8.1 * t + 12, 0, 12); assert.deepEqual(svar('3.1586'), [+mx.toFixed(1), +mn.toFixed(1)]); }
  { const b = svar('3.1587'); nara(extrem((x) => x * x + b * x + 50, -50, 50)[1], 1, 1e-6); }
  { const b = svar('3.1588'), f = (x) => x ** 3 - 8 * x * x; nara(extrem(f, 0, b)[0], 0, 1e-9); assert.ok(extrem(f, 0, b + 0.1)[0] > 0); }
  { const k = svar('3.1589'), f = (x) => x ** 3 + k * x; nara(extrem(f, 0, 3)[1], f(2), 1e-6); }
  nara(Math.sqrt(extrem((t) => (25 - 4 * t) ** 2 + (3 * t) ** 2, 0, 10)[1]), svar('3.1590'));
  { const cc = svar('3.1591'); nara(extrem((x) => x ** 3 - 3 * x * x + cc, -1, 4)[0], 5); }
  { const [mx, mn] = extrem((x) => exp(2 * x) - 4 * exp(x), 0, 1); assert.deepEqual(svar('3.1592'), [Math.round(mx), Math.round(mn)]); nara(mn, -4, 1e-6); }
  assert.deepEqual([svar('3.1563'), svar('3.1564'), svar('3.1567'), svar('3.1570'), svar('3.1579')], [13, -7, -6, 700, [9, -3]]);
});

test('flervalens rätta svar', () => {
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('3.1569'), 'Största värdet är 4 och minsta värdet är 0.');
  assert.equal(ratt('3.1584'), '\\(4\\)');
});
