'use strict';
/* Ma3c areasatsen, påfyllnad 2026-12-08 (agent/MA3_AREASATSEN_2026-12-08.md):
   32 kort 4.763–4.794 och femton omskrivna äldre kort (text eller ledtråd). Kontrollerar metadata, nivåer,
   facit, flerval och att alla talsvar räknas om från uppgiftens mått. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 areasatsen 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === 'areasatsen'); assert.ok(t, id); return t; };
const S = (g) => Math.sin(g * Math.PI / 180), C = (g) => Math.cos(g * Math.PI / 180), D = (x) => Math.asin(x) * 180 / Math.PI;
const T = (a, b, v) => a * b * S(v) / 2;
const nara = (id, v, i) => {
  const q = Q(id), r = i === undefined ? q.rättSvar : q.rättSvar[i], tol = i === undefined ? q.tolerans : q.tolerans[i];
  assert.ok(Math.abs(r - v) <= Math.max(tol, 1e-9) + 1e-9, `${id}: ${r} ≠ ${v}`);
};

test('32 kort 4.763–4.794 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '4.' + (763 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'areasatsen', q.id);
    assert.equal(q.kap, 4, q.id);
    assert.deepEqual(q.kurs, ['1c'], q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Areasatsen': 16, 'Areasatsen i sammansatta figurer och omvända problem': 16 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av/;
  for (const q of nya) {
    assert.doesNotMatch(q.t, FORBJUDET, q.id);
    assert.doesNotMatch(q.ledtrad, FORBJUDET, q.id);
    assert.doesNotMatch(q.t, /\\\\\(/, q.id + ': dubbelt bakstreck');
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 25, q.id + ': för kort ledtråd');
    assert.doesNotMatch(q.ledtrad, /\b(sin|cos) \d|\bAB och AC\b|\blös ut x\b/, q.id + ': matematik i ren text');
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar, q.id);
    }
  }
});

test('talsvaren räknas om från måtten', () => {
  nara('4.763', T(7, 10, 35)); nara('4.765', T(6, 8, 150)); nara('4.766', T(3.2, 4.5, 75));
  nara('4.767', 80); nara('4.768', T(12, 12, 60)); nara('4.769', 0.5); nara('4.770', T(8.4, 5.6, 48));
  nara('4.771', T(4, 7, 115)); nara('4.772', T(40, 25, 30)); nara('4.773', S(90) / S(30)); nara('4.774', T(5, 6.5, 128));
  nara('4.775', 2 * T(6, 6, 70)); nara('4.776', D(18 / T(5, 9, 90))); nara('4.777', 2 * 25 / (8 * S(50)));
  nara('4.778', T(4.5, 6, 52)); nara('4.779', T(7, 9, 60)); nara('4.780', T(6, 10, 40) + T(7, 10, 55));
  nara('4.781', S(60) / S(30)); nara('4.782', 9 * S(40)); nara('4.783', 180 - D(12 / T(6, 8, 90)));
  nara('4.784', T(8, 6, 72)); nara('4.785', D(40 / (8 * 6))); nara('4.786', T(5, 8, Math.acos((25 + 64 - 49) / 80) * 180 / Math.PI));
  nara('4.787', 30 * 2 / 5 / 2); nara('4.788', 12 * T(10, 10, 30)); nara('4.789', Math.sqrt(50));
  nara('4.790', 45, 0); nara('4.790', 135, 1);
  nara('4.791', Math.sqrt(36 + 64 - 96 * C(60)), 0); nara('4.791', Math.sqrt(36 + 64 - 96 * C(120)), 1);
  nara('4.792', 9 * 12 * S(70) / 2); nara('4.793', T(8, 5, 60) / ((8 + 5) * S(30) / 2)); nara('4.794', 50 * S(3.6));
  assert.equal(Q('4.790').svarsstruktur, 'mängd');
  assert.equal(Q('4.791').svarsstruktur, 'mängd');
  assert.equal(Q('4.791').rättSvar.length, 2);
});

test('flervalets rätta svar', () => {
  const q = Q('4.764');
  assert.equal(q.alternativ.find((a) => a.ratt).txt, 'Två sidor och vinkeln mellan dem');
});

test('fyrhörningen i 4.780 heter ABCD och har diagonalen BD', () => {
  assert.match(Q('4.780').t, /Fyrhörningen \\\(ABCD\\\) delas av diagonalen \\\(BD\\\)/);
});

test('språkgenomläsningen av äldre kort', () => {
  for (const id of ['4.125', '4.311', '4.129', '4.204', '4.247']) {
    assert.doesNotMatch(Q(id).t, /mellanliggande/, id);
    assert.match(Q(id).t, /vinkeln mellan (dem|sidorna)|Vinkeln( \\\(v\\\))? mellan (dem|sidorna)/, id);
  }
  assert.match(Q('4.22').t, /två sidor som är 6,0 cm/);
  for (const id of ['4.438', '4.450', '4.462', '4.467']) assert.doesNotMatch(Q(id).ledtrad, /Vinkeln behöver inte vara rät/, id);
  assert.equal(new Set(['4.438', '4.450', '4.462', '4.467'].map((id) => Q(id).ledtrad)).size, 4);
  for (const id of ['4.509', '4.511']) assert.match(Q(id).ledtrad, /\\\(\\sin v\\\)/, id);
  for (const id of ['4.204', '4.420']) assert.doesNotMatch(Q(id).ledtrad, /mellanliggande/, id);
  // svaren är oförändrade
  // 4.125 frågar sedan 2026-12-17 efter höjden mot sidan 11 cm (dubblett av 4.17).
  nara('4.125', 2 * T(8, 11, 42) / 11); nara('4.204', T(6.4, 6.4, 38));
});
