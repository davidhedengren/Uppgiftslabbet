'use strict';
/* Ma3c/Ma3b talet e, påfyllnad 2026-12-08 (agent/MA3_TALET_E_2026-12-08.md):
   32 kort 2.1474–2.1505 och elva omskrivna äldre kort. Kontrollerar metadata, nivåer, facit och flerval. Derivator
   jämförs numeriskt med en differenskvot, och alla talsvar räknas om. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 talet_e 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && (x.omr === 'talet_e' || (x.omrTidigare || []).includes('talet_e'))); assert.ok(t, id); return t; }; /* 2026-12-17: e- och ln-kort flyttade till sina områden (tools/mato1-exponential-ordning-2026-12-17.py) */
const { exp, log: ln, E } = Math;
const js = (s, v = 'x') => s.replace(/^y=/, '').replace(/(\d)e/g, '$1*e').replace(/\^/g, '**').replace(/ln\(/g, 'Math.log(').replace(/\be\b/g, 'Math.E')
  .replace(new RegExp(`(\\d|\\))(?=[${v}(M])`, 'g'), '$1*');
const f = (s, v = 'x') => Function(v, 'return ' + js(s, v));
const derivata = (id, F, v = 'x') => {
  const g = f(Q(id).rättSvar, v), h = 1e-6;
  for (const x of [-1.3, 0, 0.7, 2.1]) {
    const d = (F(x + h) - F(x - h)) / (2 * h);
    assert.ok(Math.abs(g(x) - d) < 1e-5 * Math.max(1, Math.abs(d)), id + ' x=' + x);
  }
};
const nara = (id, v, d = 9) => assert.ok(Math.abs(Q(id).rättSvar - v) <= 0.5 * 10 ** -d + 1e-12, id + ': ' + Q(id).rättSvar + ' ≠ ' + v);

test('32 kort 2.1474–2.1505 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1474 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.ok(q.omr === 'talet_e' || (q.omrTidigare || []).includes('talet_e'), q.id);
    assert.equal(q.kap, 2, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    if (q.svarstyp === 'uttryck' || q.svarstyp === 'alternativ') assert.equal(q.miniräknare, false, q.id);
    niv[q.traningsniva]++;
    const fu = q.omr === 'talet_e' ? q.familj : q.familjTidigare[q.familjTidigare.length - 1]; fam[fu] = (fam[fu] || 0) + 1; // flyttade kort räknas i sin gamla familj
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Derivera e^kx': 12, 'Tangenter och lutning för e^kx': 10, 'Talet e i grafer och modeller': 10 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|abc-formeln|ges av|ᵗ|ᵃ/;
  for (const q of nya) {
    assert.match(q.s, /facit-steglista/, q.id);
    const steg = [...q.s.matchAll(/<li>([\s\S]*?)<\/li>/g)];
    assert.ok(steg.length >= 1, q.id);
    for (const m of steg) assert.match(m[1], /^<p class="facit-rubrik">/, q.id);
    assert.ok(steg.some((m) => /^<p class="facit-rubrik">[^]*?\\\(/.test(m[1])), q.id + ': formel i en rubrik');
    assert.doesNotMatch(q.t + q.s + q.ledtrad, FORBJUDET, q.id);
    assert.doesNotMatch(q.t, /decimal|Svara som|Svara med|Ange med|svarsfält/i, q.id);
    for (const m of (q.t + q.s + q.ledtrad).matchAll(/\\\(([\s\S]*?)\\\)/g)) assert.doesNotMatch(m[1], /[<>]/, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar, q.id);
    }
    if (q.svarstyp === 'numeriskt' && q.miniräknare) assert.ok(q.kgInstruktion, q.id + ': precision i kgInstruktion');
  }
  assert.equal(new Set(nya.map((q) => q.s)).size, nya.length, 'inga identiska facit');
  assert.equal(nya.filter((q) => /<svg/.test(q.t)).length, 2, 'två kort med graf');
});

test('derivator och uttryckssvar räknas om', () => {
  derivata('2.1474', (x) => exp(4 * x)); derivata('2.1475', (x) => exp(x) + x ** 3); derivata('2.1476', (x) => 2 * exp(-3 * x));
  derivata('2.1480', (t) => 400 * exp(0.2 * t), 't'); derivata('2.1481', (x) => 6 * exp(0.5 * x));
  derivata('2.1487', (x) => exp(x) - exp(-x)); derivata('2.1490', (x) => (exp(x) + 1) ** 2);
  derivata('2.1491', (x) => exp(3 * x) / exp(x)); derivata('2.1495', (x) => exp(x + 2));
  const t = f(Q('2.1488').rättSvar); for (const x of [-1, 0.5, 2]) assert.ok(Math.abs(t(x) - (1 + 2 * x)) < 1e-12);
  assert.ok(Math.abs(f(Q('2.1499').rättSvar)(0) - ln(3)) < 1e-12); assert.ok(Math.abs(2 * exp(2 * ln(3)) - 18) < 1e-9);
  assert.equal(Q('2.1502').rättSvar, 'e');
});

test('talsvaren räknas om', () => {
  nara('2.1478', -2 * exp(0)); assert.ok(Math.abs(Q('2.1479').rättSvar - ln(3)) <= Q('2.1479').tolerans);
  nara('2.1483', 5); nara('2.1484', 3 * exp(0)); nara('2.1485', 20 + 70);
  nara('2.1486', exp(ln(5))); nara('2.1489', 60 * exp(1.5), 0); nara('2.1492', 0.5); assert.ok(Math.abs(2 * exp(1) - 2 * E) < 1e-12);
  nara('2.1493', -16 * exp(-0.6), 2);
  const a = 2, tx = a - 1; nara('2.1497', tx);
  nara('2.1498', 1000 / 0.4); nara('2.1500', -exp(0.7) * exp(-0.7));
  const s = 4 * ln(2); assert.ok(Math.abs(60 * (1 - exp(-0.5 * s)) - 45) < 1e-9); nara('2.1501', 30 * exp(-0.5 * s));
  assert.deepEqual(Q('2.1503').rättSvar, [4, -3]);
  const tt = 5 * ln(4 / 3); assert.ok(Math.abs(30 * exp(0.3 * tt) - 40 * exp(0.1 * tt)) < 1e-9); nara('2.1504', tt, 2);
  assert.ok(Math.abs(exp(2) * (1 - 2) + exp(2)) < 1e-12); nara('2.1505', 2);
});

test('flervalens rätta svar', () => {
  assert.equal(Q('2.1477').rättSvar, '\\(5e^{5x}\\)');
  assert.equal(Q('2.1494').rättSvar, '\\(k=-3\\)');
  assert.equal(Q('2.1496').rättSvar, 'Linje B');
  assert.match(Q('2.1482').rättSvar, /avtagande/);
});

test('språkgenomläsningen av äldre kort', () => {
  assert.doesNotMatch(Q('2.80').t, /<p>För \\\(f\(x\)/); assert.match(Q('2.80').spelDelar[1].t, /gäller att/);
  assert.doesNotMatch(Q('2.20').t + Q('2.20').spelDelar[1].t, /vid x = 0/);
  assert.doesNotMatch(Q('2.159').t, /unika/); assert.doesNotMatch(Q('2.169').t, /initialt/);
  assert.doesNotMatch(Q('2.174').t, /&gt;|Bestäm basen/); assert.doesNotMatch(Q('2.179').t, /exponentiell funktion/);
  assert.doesNotMatch(Q('2.1200').t, /k &gt; 0/);
  for (const id of ['2.748', '2.758']) { assert.doesNotMatch(Q(id).t, /decimal/, id); assert.ok(Q(id).kgInstruktion, id); }
  for (const id of ['2.159', '2.169', '2.174', '2.179', '2.224', '2.229'])
    assert.doesNotMatch(Q(id).ledtrad, /Tänk så här|Identifiera först|måste man skilja|i princip inte form|punkt–riktningsformen/, id);
  assert.match(Q('2.20').ledtrad, /tangentpunkten/);
  assert.equal(Q('2.748').rättSvar, 8.15); assert.equal(Q('2.758').rättSvar, 5.44);
});

test('nya facit för 2.159, 2.169, 2.174 och 2.179', () => {
  for (const id of ['2.159', '2.169', '2.174', '2.179']) {
    const s = Q(id).s;
    assert.doesNotMatch(s, /[Aa]lltså|initialt/, id);
    const steg = [...s.matchAll(/<li>([\s\S]*?)<\/li>/g)];
    assert.ok(steg.length >= 3, id);
    for (const m of steg) assert.match(m[1], /^<p class="facit-rubrik">/, id);
    assert.match(s, /facit-svar/, id);
  }
  assert.match(Q('2.174').s, /e\^2/); assert.match(Q('2.179').s, /sqrt e/);
});
