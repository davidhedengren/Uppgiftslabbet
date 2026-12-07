'use strict';
/* Ma3c trigonometriska ekvationer, påfyllnad och språkgenomläsning 2026-12-07 (agent/MA3_TRIG_EKVATIONER_2026-12-07.md):
   32 kort 4.667–4.698 och omskrivna texter i äldre kort. Kontrollerar metadata, nivåer, facit, flerval och räknar om
   svaren genom att söka alla lösningar i intervallet med steg om 0,01°. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 trig_ekvationer 2026-12-07');
const Q = (id) => { const t = B.find((x) => x.id === id); assert.ok(t, id); return t; };
const R = Math.PI / 180, sin = (v) => Math.sin(v * R), cos = (v) => Math.cos(v * R);
/* Alla nollställen till f i [a, b) avrundade till en decimal, via teckenbyte eller minimum nära noll. */
const nollor = (f, a = 0, b = 360) => {
  const r = [];
  for (let k = Math.round(a * 100); k < Math.round(b * 100); k++) {
    const x = k / 100, y = f(x), y1 = f(x + 0.01);
    if (Math.abs(y) < 1e-12 || (y * y1 < 0 && Math.abs(y) <= Math.abs(y1))) r.push(Math.round(x * 10) / 10);
    else if (y * y1 < 0) r.push(Math.round((x + 0.01) * 10) / 10);
  }
  return [...new Set(r)];
};
const lika = (id, f, a, b) => assert.deepEqual(nollor(f, a, b), [].concat(Q(id).rättSvar), id);

test('32 kort 4.667–4.698 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '4.' + (667 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'trig_ekvationer', q.id);
    assert.equal(q.kap, 4, q.id);
    assert.deepEqual(q.kurs, ['1c'], q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
    /* Decimalsvar kräver räknare och har en instruktion i Kunskapsgymmet. */
    const dec = [].concat(q.rättSvar).some((x) => typeof x === 'number' && x !== Math.round(x));
    if (dec) { if (q.id !== '4.679') assert.equal(q.miniräknare, true, q.id); assert.equal(q.kgInstruktion, 'Svara med en decimal.', q.id); }
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Lösa trigonometriska ekvationer': 20, 'Trigonometriska ekvationer i sammanhang': 12 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|befinner sig/;
  for (const q of nya) {
    assert.match(q.s, /facit-steglista/, q.id);
    const steg = [...q.s.matchAll(/<li>([\s\S]*?)<\/li>/g)];
    assert.ok(steg.length >= 2, q.id);
    for (const m of steg) assert.match(m[1], /^<p class="facit-rubrik">/, q.id);
    assert.ok(steg.some((m) => /^<p class="facit-rubrik">[^]*?\\\(/.test(m[1])), q.id + ': formel i en rubrik');
    for (const m of steg) assert.doesNotMatch(m[1].match(/^<p class="facit-rubrik">([^]*?)<\/p>/)[1], /^(Kontroll|Tolkning|Dela med 3|De andra alternativen|Den andra lösningen)\.?$/, q.id);
    assert.doesNotMatch(q.t + q.s + q.ledtrad, FORBJUDET, q.id);
    assert.doesNotMatch(q.t, /exakt|decimal|heltal|avrund|Ange med/i, q.id);
    for (const m of (q.t + q.s + q.ledtrad).matchAll(/\\\(([\s\S]*?)\\\)/g)) assert.doesNotMatch(m[1], /[<>]/, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar, q.id);
    }
  }
  assert.equal(new Set(nya.map((q) => q.s)).size, nya.length, 'inga identiska facit');
  assert.equal(nya.filter((q) => /<svg/.test(q.t)).length, 5, 'fem kort med figur i frågan');
});

test('svaren räknas om självständigt', () => {
  lika('4.667', (x) => sin(x) + 0.5);
  assert.equal(Q('4.668').rättSvar, 90); assert.ok(Math.abs(sin(90) - 1) < 1e-12);
  lika('4.669', (x) => sin(x));
  assert.equal(nollor((x) => sin(x) - 0.3).length, Q('4.670').rättSvar);
  assert.equal(Q('4.671').rättSvar, 0);
  lika('4.672', (x) => cos(x) + 1);
  for (const x of [30, 150]) assert.ok(Math.abs(sin(x) - 0.5) < 1e-12);
  lika('4.674', (v) => 6 * sin(v) - 3, 0, 90);
  lika('4.675', (v) => 5 * cos(v) - 2.5, 0, 90);
  lika('4.676', (v) => 40 * sin(v) - 20);
  lika('4.677', (v) => 300 * sin(v) - 240, 0, 90);
  lika('4.678', (v) => cos(v) + 1);
  assert.deepEqual(nollor((x) => sin(x) + 0.8).map((x) => Math.round(x)), [233, 307]); assert.equal(Q('4.679').rättSvar, 306.9);
  lika('4.680', (x) => 3 * sin(x) + 3);
  lika('4.681', (x) => sin(x) - 0.45);
  lika('4.682', (x) => cos(x) + 0.25);
  lika('4.683', (x) => 2 * cos(x) - Math.sqrt(3));
  lika('4.685', (x) => sin(x) - sin(20));
  lika('4.686', (v) => 10 * cos(v) + 5);
  lika('4.687', (v) => 6 * cos(v) - 4.2);
  lika('4.688', (v) => 25 - 20 * cos(v) - 40);
  lika('4.689', (v) => 0.8 * sin(v) + 0.6);
  lika('4.690', (x) => 5 * cos(x) + 2);
  lika('4.691', (x) => sin(x) - 0.5, 0, 720);
  lika('4.692', (x) => sin(x) - cos(30));
  const [a, b] = nollor((v) => 20 - 16 * cos(v) - 28); assert.equal(b - a, Q('4.693').rättSvar);
  lika('4.694', (v) => 6 * sin(v) - 1.5, 0, 90);
  lika('4.695', (x) => sin(x) * (2 * cos(x) - 1));
  const d = nollor((v) => 300 * sin(v) - 240, 0, 90)[0] - nollor((v) => 300 * sin(v) - 150, 0, 90)[0];
  assert.ok(Math.abs(d - Q('4.696').rättSvar) < 0.06);
  const [aa, x2] = Q('4.697').rättSvar; assert.ok(Math.abs(aa * sin(150) - 3) < 1e-12); assert.deepEqual(nollor((x) => aa * sin(x) - 3), [x2, 150]);
  assert.deepEqual(nollor((x) => sin(x) - cos(x)).filter((x) => sin(x) < 0), [Q('4.698').rättSvar]);
});

test('språkgenomläsningen av äldre kort', () => {
  for (const q of B.filter((x) => x.omr === 'trig_ekvationer' && !/mängdträning/.test(x.tillagd || ''))) {
    assert.doesNotMatch(q.t, /i intervallet [^.]*\):<\/p>|Ange med en decimal|Använd enhetscirkeln eller graferna|befinner sig/, q.id);
  }
  assert.equal(Q('4.31').t, '<p>Lös ekvationen \\(\\sin x=\\dfrac{1}{2}\\) för \\(0^\\circ\\le x\\lt360^\\circ\\).</p>');
  for (const id of ['4.238', '4.239']) assert.equal(Q(id).kgInstruktion, 'Svara med en decimal.');
});
