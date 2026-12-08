'use strict';
/* Ma3c cosinussatsen, påfyllnad 2026-12-08 (agent/MA3_COSINUSSATSEN_2026-12-08.md):
   32 kort 4.827–4.858, 24 omskrivna uppgiftstexter och 34 ledtrådar i äldre kort. Kontrollerar metadata, nivåer,
   facit, flerval och att alla talsvar räknas om från uppgiftens mått. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 cosinussatsen 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === 'cosinussatsen'); assert.ok(t, id); return t; };
const S = (g) => Math.sin(g * Math.PI / 180), C = (g) => Math.cos(g * Math.PI / 180), AC = (x) => Math.acos(x) * 180 / Math.PI;
const sida = (a, b, v) => Math.sqrt(a * a + b * b - 2 * a * b * C(v));
const vinkel = (a, b, mot) => AC((a * a + b * b - mot * mot) / (2 * a * b));
const nara = (id, v, i) => {
  const q = Q(id), r = i === undefined ? q.rättSvar : q.rättSvar[i], tol = i === undefined ? q.tolerans : q.tolerans[i];
  assert.ok(Math.abs(r - v) <= Math.max(tol, 1e-6) + 1e-9, `${id}: ${r} ≠ ${v}`);
};

test('32 kort 4.827–4.858 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '4.' + (827 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'cosinussatsen', q.id);
    assert.equal(q.kap, 4, q.id);
    assert.deepEqual(q.kurs, ['1c'], q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Använda cosinussatsen': 16, 'Cosinussatsen – samband och problemlösning': 16 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera/;
  for (const q of nya) {
    assert.doesNotMatch(q.t, FORBJUDET, q.id);
    assert.doesNotMatch(q.ledtrad, FORBJUDET, q.id);
    assert.doesNotMatch(q.t, /\\\\\(/, q.id + ': dubbelt bakstreck');
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 25, q.id + ': för kort ledtråd');
    assert.doesNotMatch(q.ledtrad, /\bcos \d|\bsidorna x\b/, q.id + ': matematik i ren text');
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar, q.id);
    }
  }
});

test('talsvaren räknas om från måtten', () => {
  nara('4.827', sida(6, 9, 50)); nara('4.829', sida(5, 8, 60)); nara('4.830', vinkel(3, 5, 7)); nara('4.831', (16 + 25 - 36) / 40);
  nara('4.832', sida(2, 3.5, 70)); nara('4.833', sida(5, 6, 130)); nara('4.835', sida(16, 18, 24)); nara('4.836', sida(5, 8, 65));
  nara('4.837', vinkel(4, 6, 8)); nara('4.838', vinkel(10, 11, 9));
  nara('4.839', sida(10, 7, 55)); nara('4.840', vinkel(8, 9, 7)); nara('4.841', sida(12, 8, 140)); nara('4.842', vinkel(10, 10, 7));
  nara('4.843', sida(5, 8, 90) - sida(5, 8, 60)); nara('4.844', vinkel(5, 5, 8));
  nara('4.845', vinkel(6, Math.hypot(2, 4), Math.hypot(4, 4))); nara('4.847', 12 + 15 + sida(12, 15, 110));
  nara('4.848', vinkel(9, 6, 11)); nara('4.849', sida(10, 10, 75));
  nara('4.850', 8); assert.ok(Math.abs(sida(5, 8, 60) - 7) < 1e-9);
  nara('4.851', vinkel(6.5, 6.5, 5)); nara('4.852', 7 * 8 * S(vinkel(7, 8, 13)) / 2);
  nara('4.853', 5 / S(20)); assert.ok(Math.abs(sida(5 / S(20), 5 / S(20), 40) - 10) < 1e-9);
  const ac = sida(10, 7, 50); nara('4.854', vinkel(10, ac, 7));
  for (let i = 0; i < 2; i++) { const c_ = Q('4.855').rättSvar[i]; assert.ok(Math.abs(sida(9, c_, 40) - 7) < 0.01, '4.855 ' + c_); }
  nara('4.856', Math.sqrt(2 * (25 + 49) - 64)); assert.ok(Math.abs(sida(5, 7, vinkel(5, 7, 8)) - 8) < 1e-9);
  nara('4.857', 1.5); assert.ok(Math.abs(sida(15, 24, 60) - 21) < 1e-9);
  nara('4.858', Math.sqrt(37)); assert.ok(Math.abs(Math.hypot((8 + 6 * C(60)) / 2, 6 * S(60) / 2) - Math.sqrt(37)) < 1e-9);
  assert.equal(Q('4.855').svarsstruktur, 'mängd');
});

test('flervalens rätta svar', () => {
  assert.equal(Q('4.828').alternativ.find((a) => a.ratt).txt, 'Tre sidor är kända och en vinkel söks.');
  assert.match(Q('4.834').alternativ.find((a) => a.ratt).txt, /c\^2\\gt a\^2\+b\^2/);
  assert.equal(Q('4.846').alternativ.find((a) => a.ratt).txt, 'Trubbvinklig');
  assert.ok(vinkel(6, 7, 10) > 90);
});

test('språkgenomläsningen av äldre kort', () => {
  for (const id of ['4.02', '4.107', '4.111', '4.115', '4.137', '4.245', '4.270']) assert.doesNotMatch(Q(id).t, /mellanliggande/, id);
  for (const id of ['4.270', '4.272', '4.289', '4.523']) assert.doesNotMatch(Q(id).t, /markerade|alltså/, id);
  assert.doesNotMatch(Q('4.284').t + Q('4.288').t, /triangelsats/);
  assert.doesNotMatch(Q('4.419').t, /så vinkeln mellan/);
  for (const id of ['4.549', '4.550', '4.558', '4.561']) assert.match(Q(id).t, /Bestäm (\\\(x\\\)|den tredje sidan)\.<\/p>/, id);
  for (const id of ['4.552', '4.555', '4.557', '4.559', '4.566']) assert.doesNotMatch(Q(id).t, /[A-Z]{2} = \d/, id);
  const led = ['4.284', '4.285', '4.286', '4.287', '4.446', '4.447', '4.461', '4.464'].map((id) => Q(id).ledtrad);
  assert.equal(new Set(led).size, led.length);
  for (const q of B.filter((x) => x.omr === 'cosinussatsen')) assert.doesNotMatch(q.ledtrad || '', /mellanliggande|cos 90/, q.id);
  // svaren är oförändrade
  nara('4.02', sida(7, 9, 48)); nara('4.284', sida(5.2, 7.4, 48)); nara('4.549', 5); nara('4.561', 1.5);
});
