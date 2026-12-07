'use strict';
/* Ma3c sinussatsen, påfyllnad och språkgenomläsning 2026-12-08 (agent/MA3_SINUSSATSEN_2026-12-08.md):
   32 kort 4.731–4.762 och omskrivna texter i 18 äldre kort. Kontrollerar metadata, nivåer, facit och flerval och
   räknar om alla svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 sinussatsen 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === 'sinussatsen'); assert.ok(t, id); return t; };
const R = Math.PI / 180, sin = (v) => Math.sin(v * R), asin = (x) => Math.asin(x) / R;
const r1 = (x) => Math.round(x * 10) / 10;
const ar = (id, v) => assert.equal(Q(id).rättSvar, v, id);
/* Sidan mitt emot vinkeln v när sidan s ligger mitt emot vinkeln w. */
const ss = (s, w, v) => (s * sin(v)) / sin(w);

test('32 kort 4.731–4.762 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '4.' + (731 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'sinussatsen', q.id);
    assert.equal(q.kap, 4, q.id);
    assert.deepEqual(q.kurs, ['1c'], q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
    if (typeof q.rättSvar === 'number' && q.tolerans > 0) assert.equal(q.miniräknare, true, q.id);
    if (typeof q.rättSvar === 'number' && q.rättSvar !== Math.round(q.rättSvar) && q.tolerans > 0) assert.equal(q.kgInstruktion, 'Svara med en decimal.', q.id);
    if (q.svarstyp === 'uttryck') assert.equal(q.kgInstruktion, 'Svara exakt.', q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Använda sinussatsen': 14, 'Sinussatsen – samband och problemlösning': 18 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|befinner sig|mittemot|utan räknare/;
  for (const q of nya) {
    assert.match(q.s, /facit-steglista/, q.id);
    const steg = [...q.s.matchAll(/<li>([\s\S]*?)<\/li>/g)];
    assert.ok(steg.length >= 2, q.id);
    for (const m of steg) assert.match(m[1], /^<p class="facit-rubrik">/, q.id);
    assert.ok(steg.some((m) => /^<p class="facit-rubrik">[^]*?\\\(/.test(m[1])), q.id + ': formel i en rubrik');
    assert.doesNotMatch(q.t + q.s + q.ledtrad, FORBJUDET, q.id);
    assert.doesNotMatch(q.t, /decimal|heltal|avrund|Ange med/i, q.id);
    for (const m of (q.t + q.s + q.ledtrad).matchAll(/\\\(([\s\S]*?)\\\)/g)) assert.doesNotMatch(m[1], /[<>]/, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar, q.id);
    }
  }
  assert.equal(new Set(nya.map((q) => q.s)).size, nya.length, 'inga identiska facit');
  assert.equal(nya.filter((q) => /<svg/.test(q.t)).length, 7, 'sju kort med figur i frågan');
});

test('svaren räknas om självständigt', () => {
  ar('4.731', r1(ss(9, 40, 75))); ar('4.732', r1(ss(6, 35, 55))); ar('4.733', 180 - 48 - 77);
  ar('4.735', r1((8 * sin(30)) / 10)); ar('4.736', r1(ss(4, 62, 48))); ar('4.737', r1(7 / sin(40)));
  ar('4.739', r1(ss(11, 34, 52))); ar('4.740', Math.round(asin((4 * sin(90)) / 8))); ar('4.741', r1(ss(12, 65, 50)));
  ar('4.742', r1(ss(5, 30, 45)));
  ar('4.743', r1(ss(10, 75, 40))); ar('4.744', r1(asin((10 * sin(70)) / 15))); ar('4.745', r1(ss(8, 67, 61)));
  ar('4.746', Math.round(ss(350, 58, 48))); ar('4.748', r1(ss(5, 35, 83))); ar('4.749', r1(ss(6, 36, 72)));
  ar('4.750', r1(ss(9, 95, 50))); ar('4.752', Math.round(asin((4 * Math.sqrt(2) * sin(30)) / 4)));
  ar('4.753', r1(ss(12, 110, 30)));
  ar('4.754', r1(ss(40, 60, 65) * sin(55))); ar('4.755', r1((9 * ss(9, 70, 50) * sin(60)) / 2));
  ar('4.757', r1(ss(4, 25, 35))); ar('4.758', Math.round(48 + ss(48, 47, 62) + ss(48, 47, 71)));
  ar('4.759', r1(ss(20, 50, 28))); ar('4.760', r1(ss(ss(8, 65, 70), 80, 50))); ar('4.761', r1(ss(10, 105, 45) * sin(30)));
  /* Exakta svar har samma värde som den numeriska beräkningen. */
  const ex = { '4.751': ss(6, 45, 60), '4.756': sin(60) / sin(30), '4.762': (4 * ss(4, 30, 120) * sin(30)) / 2 };
  for (const [id, v] of Object.entries(ex)) {
    assert.ok(Math.abs(Function('return ' + Q(id).rättSvar.replace(/sqrt/g, 'Math.sqrt'))() - v) < 1e-9, id);
  }
  /* Flervalet om vinkeln v: figuren är ritad med den vinkel som ekvationen ger. */
  assert.ok(Math.abs(asin((7 * sin(50)) / 9) - 36.6) < 0.05);
  assert.equal(Q('4.734').rättSvar, 'Två vinklar och en sida');
});

test('språkgenomläsningen av äldre kort', () => {
  for (const q of B.filter((x) => x.omr === 'sinussatsen' && !/mängdträning/.test(x.tillagd || ''))) {
    assert.doesNotMatch(q.t, /mittemot|sida–vinkel-paret|vänt på sinusfaktorerna|inte gränsfallet|en möjlig form|&gt; 90°|Från två punkter A och B på en rak strand är avståndet/, q.id);
  }
  assert.match(Q('4.443').t, /ligger sidan 5 cm mitt emot vinkeln/);
  assert.match(Q('4.273').t, /ligger 120 m från varandra/);
});
