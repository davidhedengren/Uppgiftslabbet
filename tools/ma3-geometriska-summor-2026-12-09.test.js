'use strict';
/* Ma3 geometriska_summor, påfyllnad 2026-12-09 (agent/MA3_GEOMETRISKA_SUMMOR_2026-12-09.md):
   32 kort 4.923–4.954. Kontrollerar metadata, nivåer, facit, deluppgifter, flerval, unika svar i området och räknar om
   alla svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 geometriska_summor 2026-12-09');
const Q = (id) => { const t = nya.find((x) => x.id === id); assert.ok(t, id); return t; };
const svar = (id) => Q(id).rättSvar;
const nara = (a, b, e = 1e-6, m = '') => assert.ok(Math.abs(a - b) < e, `${m} ${a} ≠ ${b}`);
const S = (a, k, n) => a * (k ** n - 1) / (k - 1);
const minstN = (f, mal) => { let n = 1; while (!f(n, mal)) n++; return n; };

test('32 kort 4.923–4.954 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '4.' + (923 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 };
  for (const q of nya) {
    assert.equal(q.omr, 'geometriska_summor', q.id);
    assert.equal(q.kap, 4, q.id);
    assert.deepEqual(q.kurs, ['1b'], q.id);
    niv[q.traningsniva]++;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
    if (q.traningsniva === 1) assert.equal(q.miniräknare, false, q.id + ': nivå 1 utan räknare');
  }
  assert.deepEqual(niv, { 1: 11, 2: 7, 3: 8, 4: 6 });
  assert.equal(Q('4.953').geogebra, true);
});

test('facit, ledtrådar, stil och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|abc-formeln/;
  const GENERISK = /facit-rubrik">(Steg \d+|Lös ekvationen|Lös|Förenkla|Beräkna|Svar|Sätt in|Kontrollera|Kontroll|Summaformeln)<\/p>/;
  for (const q of nya) {
    const allt = q.t + q.s + q.ledtrad + (q.spelDelar || []).map((d) => d.s + d.ledtrad + (d.fraga || '')).join('')
      + (q.alternativ || []).map((a) => a.txt + (a.kommentar || '')).join('');
    assert.doesNotMatch(allt, FORBJUDET, q.id);
    assert.doesNotMatch(allt, /[\t\x08\x0c]/, q.id + ': styrtecken (trasig LaTeX)');
    assert.ok(!allt.includes("\\'"), q.id + ': accent i stället för prim');
    assert.doesNotMatch(allt, GENERISK, q.id + ': allmän rubrik');
    assert.doesNotMatch(q.t, /<p>(Grafen visar|Tabellen visar|Diagrammet visar)/, q.id + ': stilguiden');
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 20, q.id + ': för kort ledtråd');
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
  assert.match(Q('4.946').s, /<svg/, '4.946: grafisk lösning av andragradsekvationen');
  assert.match(Q('4.946').s, /pq-formeln/, '4.946: pq-formeln som alternativ');
  for (const id of ['4.929', '4.938', '4.940']) assert.match(Q(id).t, /<svg/, id + ': figur');
});

test('mängdträning med deluppgifter: samma inledning, egna facit och stigande nivå', () => {
  const del = nya.filter((q) => q.spelDelning === 'deluppgifter').map((q) => q.id);
  assert.deepEqual(del, ['4.934', '4.941']);
  for (const id of del) {
    const q = Q(id);
    assert.equal(q.spelDelar.length, q.rättSvar.length, id);
    assert.ok(q.spelIntro && q.t.startsWith(q.spelIntro), id + ': gemensam inledning');
    for (const d of q.spelDelar) {
      assert.match(d.s, /facit-rubrik[^>]*>[^<]*\\\(/, id + d.etikett + ': rubrik med formel');
      assert.doesNotMatch(d.ledtrad + (d.fraga || ''), /som i [a-d]\)|från [a-d]\)/, id + d.etikett + ': hänvisar till annan del');
    }
    assert.ok(q.spelDelar.every((d, i) => i === 0 || d.traningsniva >= q.spelDelar[i - 1].traningsniva), id + ': stigande nivå');
  }
});

test('inga svar upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === 'geometriska_summor' && q.svarstyp !== 'alternativ' && q.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ')) {
    const krock = omr.filter((w) => w.id !== q.id && JSON.stringify(w.rättSvar) === JSON.stringify(q.rättSvar)).map((w) => w.id);
    assert.deepEqual(krock, [], q.id);
  }
});

test('svaren räknas om', () => {
  nara(svar('4.923'), 6 / -3);
  nara(svar('4.924'), 48 * 4);
  nara(svar('4.926'), 2 * 3 ** 4);
  nara(svar('4.927'), S(1, 3, 4));
  nara(svar('4.928'), S(5, 2, 6));
  nara(svar('4.929'), 1 + 4 + 16 + 64);
  assert.deepEqual(svar('4.930'), [6, 2, 5]);
  nara(svar('4.932'), 180000 / 200000);
  nara(svar('4.933'), S(1, -3, 5));
  { const [a, b, cc] = svar('4.934'); nara(a, 1000 * 1.1); nara(b, 1000 * 1.1 ** 3); nara(cc, S(1000, 1.1, 4)); }
  nara(svar('4.935'), S(500, 1.02, 10), 0.01);
  nara(svar('4.936'), S(2000, 0.85, 7), 0.5);
  nara(svar('4.937'), S(64, 0.5, 7));
  nara(svar('4.938'), S(2, 1.5, 6));
  nara(S(svar('4.939'), 3, 5), 1331);
  nara(svar('4.940'), S(32, 0.5, 6));
  { const [a, b, cc] = svar('4.941'); nara(a, 5 * 3 ** 5); nara(b, S(5, 3, 6)); nara(S(5, 3, cc), 16400); }
  nara(svar('4.942'), S(3, 2, 9)); nara(3 * 2 ** 8, 768);
  nara(svar('4.943'), S(3, 0.75, 6), 1e-4);
  nara(svar('4.944'), S(4, 3, 6)); nara(4 * 3, 12); nara(4 * 3 ** 4, 324);
  assert.equal(svar('4.945'), minstN((n) => S(2, 1.1, n) > 40));
  { const k = svar('4.946'); assert.ok(k < 0); nara(4 + 4 * k + 4 * k * k, 172); }
  nara(svar('4.947'), S(200, 0.3, 5), 0.01);
  nara(svar('4.949'), S(18, 3, 6)); nara(18 * 27, 486);
  { const [a, k] = svar('4.950'); nara(S(a, k, 2), 15); nara(S(a, k, 4), 75); }
  nara(S(svar('4.951'), 1.04, 10), 100000, 1);
  assert.equal(svar('4.952'), minstN((n) => S(2, 0.8, n) > 9.8));
  nara(S(8, svar('4.953'), 4), 65);
  assert.equal(svar('4.954'), minstN((n) => 250 - S(150, 0.4, n) < 0.1));
});

test('flervalens rätta svar', () => {
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.match(ratt('4.925'), /2,\\;6,\\;18,\\;54/);
  assert.equal(ratt('4.931'), '\\(\\dfrac{3(2^6-1)}{2-1}\\)');
  assert.equal(ratt('4.948'), 'Bidrag B ger mest.');
  assert.ok(10 * 30000 + 1000 * 45 > S(30000, 1.03, 10));
});
