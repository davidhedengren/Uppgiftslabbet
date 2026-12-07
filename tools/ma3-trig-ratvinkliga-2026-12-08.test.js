'use strict';
/* Ma3c trigonometri i rätvinkliga trianglar, påfyllnad och språkgenomläsning 2026-12-08
   (agent/MA3_TRIG_RATVINKLIGA_2026-12-08.md): 32 kort 4.699–4.730 och omskrivna texter i 21 äldre kort.
   Kontrollerar metadata, nivåer, facit och flerval och räknar om alla svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 trig_ratvinkliga 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id); assert.ok(t, id); return t; };
const R = Math.PI / 180, sin = (v) => Math.sin(v * R), cos = (v) => Math.cos(v * R), tan = (v) => Math.tan(v * R);
const asin = (x) => Math.asin(x) / R, acos = (x) => Math.acos(x) / R, atan = (x) => Math.atan(x) / R;
const r1 = (x) => Math.round(x * 10) / 10;
const ar = (id, v) => assert.equal(Q(id).rättSvar, v, id);

test('32 kort 4.699–4.730 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '4.' + (699 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'trig_ratvinkliga', q.id);
    assert.equal(q.kap, 4, q.id);
    assert.deepEqual(q.kurs, ['1c'], q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
    /* Avrundade decimalsvar (tolerans > 0) kräver räknare. Exakta kvoter som 0,8 och 0,5 räknas utan. */
    if (typeof q.rättSvar === 'number' && q.rättSvar !== Math.round(q.rättSvar) && q.tolerans > 0) {
      assert.equal(q.miniräknare, true, q.id);
      assert.equal(q.kgInstruktion, 'Svara med en decimal.', q.id);
    }
    if (q.svarstyp === 'uttryck') assert.equal(q.kgInstruktion, 'Svara exakt.', q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Trigonometri i rätvinkliga trianglar': 22, 'Exakta trigonometriska värden': 10 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|befinner sig|mittemot k|utan räknare/;
  for (const q of nya) {
    assert.match(q.s, /facit-steglista/, q.id);
    const steg = [...q.s.matchAll(/<li>([\s\S]*?)<\/li>/g)];
    assert.ok(steg.length >= 2, q.id);
    for (const m of steg) assert.match(m[1], /^<p class="facit-rubrik">/, q.id);
    assert.ok(steg.some((m) => /^<p class="facit-rubrik">[^]*?\\\(/.test(m[1])), q.id + ': formel i en rubrik');
    for (const m of steg) {
      assert.doesNotMatch(m[1].match(/^<p class="facit-rubrik">([^]*?)<\/p>/)[1],
        /^(Kontroll|Skillnaden|Lägg ihop|Rätt uträkning|Ställ upp och lös|Lös ut [^ ]+|Två höjder)\.?$/, q.id);
    }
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
  assert.equal(nya.filter((q) => /<svg/.test(q.t)).length, 8, 'åtta kort med figur i frågan');
  /* Figurernas trianglar är ritade i rätt proportioner. */
  for (const [id, k] of [['4.699', 6 / 8], ['4.702', tan(40)], ['4.709', tan(30)]]) {
    const pts = Q(id).t.match(/<polygon points="([^"]+)"/)[1].split(' ').map((p) => p.split(',').map(Number));
    const [A, C, Bp] = pts;
    assert.ok(Math.abs((C[1] - Bp[1]) / (C[0] - A[0]) - k) < 0.02, id);
  }
});

test('svaren räknas om självständigt', () => {
  ar('4.699', 8 / 10); ar('4.700', 4 / 10); ar('4.701', r1(asin(0.5)));
  ar('4.702', r1(10 * sin(40))); ar('4.703', r1(30 * sin(50))); ar('4.704', r1(asin(3 / 8)));
  ar('4.705', Math.round(tan(45))); assert.equal(Q('4.706').rättSvar, '\\(\\dfrac{\\sqrt3}{2}\\)');
  ar('4.707', 'Tangens'); ar('4.708', r1(4 * cos(70))); ar('4.709', Math.round(6 * sin(30)));
  ar('4.710', Math.round(600 * sin(4)));
  ar('4.711', Math.round(25 / tan(8))); ar('4.712', r1(18 / sin(12))); ar('4.713', r1(asin(1.1 / 3.2)));
  ar('4.714', r1(acos(6 / 10))); ar('4.715', r1(4.5 * tan(27)));
  ar('4.717', r1(cos(asin(Math.sqrt(3) / 2)))); ar('4.720', r1(100 * tan(6))); ar('4.721', r1(atan(4 / 7)));
  ar('4.722', r1(30 * tan(34) - 12)); ar('4.723', r1(2 * 4 * sin(60))); ar('4.725', 15 / (1.8 / 2.4));
  ar('4.727', r1(12 + (12 / tan(35)) * tan(20))); ar('4.729', r1(acos(1.5 / 6) - acos(2.5 / 6)));
  ar('4.730', r1(30 * (sin(60) - sin(25))));
  /* Exakta svar: uttrycket har samma värde som den numeriska beräkningen. */
  const ex = { '4.716': 5 / cos(45), '4.718': tan(60), '4.724': (10 * cos(60) * 10 * sin(60)) / 2, '4.726': 6 * sin(60), '4.728': 2 * 6 * sin(60) };
  for (const [id, v] of Object.entries(ex)) {
    const u = Q(id).rättSvar;
    assert.ok(Math.abs(Function('return ' + u.replace(/sqrt/g, 'Math.sqrt'))() - v) < 1e-9, id);
  }
  assert.match(Q('4.719').rättSvar, /8\\sin35/);
});

test('språkgenomläsningen av äldre kort', () => {
  for (const q of B.filter((x) => x.omr === 'trig_ratvinkliga' && !/mängdträning/.test(x.tillagd || ''))) {
    assert.doesNotMatch(q.t, /mäts höjdvinkeln|befinner sig|elevationsvinkel|omskrivs|alltså|Konstruera situationen|mittemot k|utan räknare|vertikal vägg/, q.id);
  }
  assert.match(Q('4.492').t, /En regelbunden femhörning med sidan 5,0 cm är inskriven i en cirkel\./);
  assert.match(Q('4.114').t, /Sara ser en drönare under höjdvinkeln 35°/);
  assert.match(Q('4.490').t, /söder om öst–västlinjen\. Hur många minuter/);
});
