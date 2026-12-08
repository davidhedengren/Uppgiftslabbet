'use strict';
/* Ma3c sinussatsen – två fall, påfyllnad 2026-12-08 (agent/MA3_SINUSSATSEN_TVA_FALL_2026-12-08.md):
   32 kort 4.795–4.826, omskrivna uppgiftstexter (4.206, 4.38, 4.112, 4.131, 4.243, 4.401, 5.15, 4.498–4.501)
   och nya ledtrådar. Kontrollerar metadata, nivåer, facit, flerval och räknar om alla svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 sinussatsen_tva_fall 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === 'sinussatsen_tva_fall'); assert.ok(t, id); return t; };
const lika = (id, v) => { const q = Q(id); assert.ok(Math.abs(q.rättSvar - v) <= Math.max(q.tolerans || 0, 1e-9), `${id}: ${q.rättSvar} ≠ ${v}`); };
const R = Math.PI / 180, S = (v) => Math.sin(v * R), C = (v) => Math.cos(v * R), ASIN = (x) => Math.asin(x) / R;
// tredje sidan c ur A, a, b: c² − 2bc·cos A + b² − a² = 0
const tredje = (A, a, b) => { const m = b * C(A), d = Math.sqrt(a * a - (b * S(A)) ** 2); return [m - d, m + d]; };

test('32 kort 4.795–4.826 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '4.' + (795 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'sinussatsen_tva_fall', q.id);
    assert.equal(q.kap, 4, q.id);
    assert.deepEqual(q.kurs, ['1c'], q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Sinussatsen med två fall': 17, 'Antal möjliga trianglar': 15 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|ges av|abc-formeln|mellanliggande|markera/;
  for (const q of nya) {
    assert.doesNotMatch(q.t, FORBJUDET, q.id);
    assert.doesNotMatch(q.ledtrad, FORBJUDET, q.id);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 25, q.id + ': för kort ledtråd');
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar, q.id);
    }
  }
});

test('talsvaren räknas om', () => {
  lika('4.795', 180 - 72); lika('4.796', 1); lika('4.797', 80); lika('4.798', 180 - 40 - (180 - 48));
  lika('4.799', 2); assert.ok(10 * S(35) < 7 && 7 < 10);
  lika('4.800', 12 * S(30)); lika('4.802', 8 * 0.5 / 5);
  lika('4.805', 1); lika('4.806', 0); assert.ok(3 < 10 * S(25));
  const B807 = ASIN(9 * S(40) / 7);
  assert.deepEqual(Q('4.807').rättSvar, [55.7, 124.3]); assert.ok(Math.abs(B807 - 55.7) < 0.05);
  lika('4.808', ASIN(8 * S(50) / 10)); lika('4.809', 10 * S(45)); lika('4.810', 0);
  lika('4.811', 2); assert.ok(6 * S(28) < 4 && 4 < 6);
  lika('4.812', ASIN(10 * S(35) / 7));
  lika('4.813', 180 - 30 - (180 - ASIN(10 * S(30) / 6)));
  lika('4.814', Math.ceil(10 * S(40))); lika('4.815', 180 - 2 * ASIN(8 * S(35) / 6)); lika('4.816', 1);
  lika('4.818', tredje(30, 6, 10)[1]);
  const [c1, c2] = tredje(40, 5, 7);
  assert.ok(Math.abs(Math.max(...Q('4.819').rättSvar) - c2) < 0.05 && Math.abs(Math.min(...Q('4.819').rättSvar) - c1) < 0.05);
  lika('4.820', 0.5 * 8 * tredje(35, 6, 8)[0] * S(35));
  lika('4.821', [6, 7, 8, 9].filter((a) => 10 * S(30) < a && a < 10).length);
  lika('4.822', 7 + 9 + tredje(40, 7, 9)[0]);
  const [k1, k2] = tredje(30, 6, 10); lika('4.823', k1 * k2);
  lika('4.824', Math.sqrt(4 + (10 * S(40)) ** 2));
  const [m1, m2] = tredje(35, 6, 9); lika('4.825', m2 / m1);
  lika('4.826', ASIN(0.6));
});

test('flervalen har rätt svar och figurerna finns', () => {
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.match(ratt('4.801'), /a=5/); assert.equal(ratt('4.803'), 'De är lika stora.');
  assert.equal(ratt('4.804'), 'Det finns ingen sådan triangel.'); assert.match(ratt('4.817'), /a=b\\sin A/);
  for (const id of ['4.799', '4.800', '4.811', '4.812', '4.819']) assert.match(Q(id).t, /<svg/, id);
  assert.equal(Q('4.807').svarsstruktur, 'mängd'); assert.equal(Q('4.819').svarsstruktur, 'mängd');
});

test('äldre uppgiftstexter är omskrivna', () => {
  const T = (id) => B.find((x) => x.id === id).t;
  assert.doesNotMatch(T('4.206'), /dessutom/);
  assert.doesNotMatch(T('4.112'), /mellanliggande/);
  assert.doesNotMatch(T('4.38'), /Från punkt A mäts/);
  for (const id of ['4.498', '4.499', '4.500', '4.501']) assert.match(T(id), /står mitt emot vinkeln \\\(A\\\)/, id);
});
