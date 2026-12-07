'use strict';
/* Ma3c trigonometriska tillämpningar, påfyllnad och språkgenomläsning 2026-12-07 (agent/MA3_TRIG_TILLAMPNINGAR_2026-12-07.md):
   32 kort 4.635–4.666 och omskrivna texter i äldre kort. Kontrollerar metadata, nivåer, facit, flerval och räknar om svaren. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 trig_tillampningar 2026-12-07');
const Q = (id) => { const t = B.find((x) => x.id === id); assert.ok(t, id); return t; };
const R = (v) => v * Math.PI / 180, sin = (v) => Math.sin(R(v)), cos = (v) => Math.cos(R(v));
const acos = (x) => Math.acos(x) * 180 / Math.PI, asin = (x) => Math.asin(x) * 180 / Math.PI;
const cs = (a, b, v) => Math.sqrt(a * a + b * b - 2 * a * b * cos(v));
const nara = (id, v) => { const q = Q(id); assert.ok(Math.abs(q.rättSvar - v) <= Math.max(q.tolerans, 0.005) + 1e-9, `${id}: ${q.rättSvar} ≠ ${v}`); };

test('32 kort 4.635–4.666 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '4.' + (635 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 };
  for (const q of nya) {
    assert.equal(q.omr, 'trig_tillampningar', q.id);
    assert.equal(q.kap, 4, q.id);
    assert.deepEqual(q.kurs, ['1c'], q.id + ': Ma3b saknar trigonometri');
    niv[q.traningsniva]++;
    if (q.traningsniva === 4) assert.equal(q.poang, '0/2/0', q.id);
    if (q.svarstyp === 'numeriskt' && q.id !== '4.645' && q.id !== '4.666') assert.equal(q.miniräknare, true, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande/;
  for (const q of nya) {
    assert.match(q.s, /facit-steglista/, q.id);
    const steg = [...q.s.matchAll(/<li>([\s\S]*?)<\/li>/g)];
    assert.ok(steg.length >= 2, q.id);
    for (const m of steg) assert.match(m[1], /^<p class="facit-rubrik">/, q.id);
    assert.ok(steg.some((m) => /^<p class="facit-rubrik">[^]*?\\\(/.test(m[1])), q.id + ': formel i en rubrik');
    assert.doesNotMatch(q.t + q.s + q.ledtrad, FORBJUDET, q.id);
    const svarsrad = q.s.slice(q.s.indexOf('facit-svar'));
    if (!svarsrad.includes('\\(')) assert.doesNotMatch(svarsrad, /\{,\}/, q.id + ': LaTeX-komma i svarsraden');
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar, q.id);
    }
  }
  assert.equal(new Set(nya.map((q) => q.s)).size, nya.length, 'inga identiska facit');
});

test('svaren räknas om självständigt', () => {
  nara('4.635', 0.5 * 6 * 4.5 * sin(40));
  nara('4.636', Math.sqrt(112));
  nara('4.638', 0.5 * 30 * 45 * sin(120));
  nara('4.639', cs(3, 3, 100));
  nara('4.640', 0.5 * 4.2 * 6 * sin(75));
  nara('4.641', 50 * sin(40) / sin(75));
  nara('4.643', cs(4, 4, 110));
  assert.equal(Q('4.645').rättSvar, 0.5);
  nara('4.646', cs(16, 17, 25));
  nara('4.647', asin(0.6));
  nara('4.648', acos((121 + 169 - 7.32 ** 2) / 286));
  nara('4.649', 40 * sin(65));
  nara('4.650', cs(400, 300, 110));
  nara('4.652', 24 * Math.sqrt(3));
  nara('4.653', 40 * sin(58) / sin(50));
  nara('4.654', 1 / (1.2 * sin(50)));
  nara('4.655', 12.5 * sin(120));
  nara('4.656', acos((3.2 ** 2 + 2.1 ** 2 - 2.6 ** 2) / (2 * 3.2 * 2.1)));
  const A = acos((100 ** 2 + 85 ** 2 - 70 ** 2) / 17000), s = (100 + 70 + 85) / 2;
  nara('4.658', Math.sqrt(s * (s - 100) * (s - 70) * (s - 85)));
  nara('4.658', 0.5 * 100 * 85 * sin(A));
  nara('4.659', 50 * sin(32) * sin(48) / sin(16));
  nara('4.660', cs(8, 12, 45));
  nara('4.661', 180 - asin(0.6));
  const bc = Math.sqrt(57);
  nara('4.662', acos((49 + 57 - 64) / (14 * bc)));
  const ac = cs(40, 50, 80), D = acos((900 + 2025 - ac * ac) / 2700);
  nara('4.663', 1000 * sin(80) + 675 * sin(D));
  nara('4.664', 6 * sin(30) / sin(45) * sin(75));
  assert.deepEqual(Q('4.665').rättSvar, [cs(10, 12, 30), cs(10, 12, 150)].map((x) => Math.round(x * 100) / 100));
  const x = Q('4.666').rättSvar; assert.ok(Math.abs((20 - x) ** 2 - (100 + x * x - 20 * x * cos(60))) < 1e-9);
});

test('språkgenomläsningen av äldre kort', () => {
  const omr = B.filter((q) => q.omr === 'trig_tillampningar');
  for (const q of omr) assert.doesNotMatch(q.t, /observationspunkt|till objektet|mellanliggande vinkel|Konstruera situationen|Välj själv lämplig|Dessutom|triangulär|avrunda till närmaste/, q.id);
  assert.deepEqual(Q('4.03').svarEtiketter, ['A till masten (m)', 'B till masten (m)']);
  assert.notEqual(Q('4.73').t, Q('4.106').t);
  assert.notEqual(Q('4.23').t.replace(/<svg[\s\S]*<\/svg>/, ''), Q('4.108').t.replace(/<svg[\s\S]*<\/svg>/, ''));
});
