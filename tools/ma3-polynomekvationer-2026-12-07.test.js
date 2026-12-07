'use strict';
/* Ma3c polynomekvationer, påfyllnad och språkgenomläsning 2026-12-07 (agent/MA3_POLYNOMEKVATIONER_2026-12-07.md):
   31 kort 1.1177–1.1207 och omskrivna texter i äldre kort. Kontrollerar metadata, nivåer, facit, flerval och löser
   ekvationerna självständigt. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 polynomekvationer 2026-12-07');
const Q = (id) => { const t = B.find((x) => x.id === id); assert.ok(t, id); return t; };
/* Reella rötter med teckenbyte och närhet till noll på ett fint rutnät. */
const rotter = (f, a = -10, b = 10, n = 200000) => {
  const ut = [];
  for (let i = 0; i < n; i++) {
    const x0 = a + (b - a) * i / n, x1 = a + (b - a) * (i + 1) / n;
    if (f(x0) === 0) ut.push(x0);
    else if (f(x0) * f(x1) < 0) ut.push((x0 + x1) / 2);
    else if (Math.abs(f(x0)) < 1e-9 && Math.abs(f(x0)) <= Math.abs(f(x1)) && Math.abs(f(x0)) <= Math.abs(f(x0 - (b - a) / n))) ut.push(x0);
  }
  return ut.map((x) => Math.round(x * 1000) / 1000).filter((x, i, a2) => i === 0 || Math.abs(x - a2[i - 1]) > 0.002);
};
const lika = (id, f) => {
  const svar = Q(id).rättSvar, r = rotter(f);
  assert.equal(svar.length, r.length, id + ': ' + r);
  svar.forEach((v, i) => assert.ok(Math.abs(v - r[i]) < 0.0015, `${id}: ${v} ≠ ${r[i]}`));
};

test('31 kort 1.1177–1.1207 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 31);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 31 }, (_, i) => '1.' + (1177 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 };
  for (const q of nya) {
    assert.equal(q.omr, 'polynomekvationer', q.id);
    assert.equal(q.kap, 1, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    niv[q.traningsniva]++;
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 4 });
  assert.equal(Q('1.1196').geogebra, true);
  assert.equal(Q('1.1196').kgInstruktion, 'Svara med tre decimaler.');
  assert.equal(nya.filter((q) => q.geogebra).length, 1);
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|abc-formeln|[Dd]essutom|polynomdivision/;
  for (const q of nya) {
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /class="facit-svar"/, q.id);
    const steg = [...q.s.matchAll(/<li>([\s\S]*?)<\/li>/g)];
    assert.ok(steg.length >= 2, q.id);
    for (const m of steg) assert.match(m[1], /^<p class="facit-rubrik">/, q.id);
    assert.ok(steg.some((m) => /^<p class="facit-rubrik">[^]*?\\\(/.test(m[1])), q.id + ': formel i en rubrik');
    assert.doesNotMatch(q.t + q.s + q.ledtrad, FORBJUDET, q.id);
    for (const m of (q.t + q.s + q.ledtrad).matchAll(/\\\(([\s\S]*?)\\\)/g)) assert.doesNotMatch(m[1], /[<>]/, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar, q.id);
    }
  }
  assert.equal(new Set(nya.map((q) => q.s)).size, nya.length, 'inga identiska facit');
});

test('ekvationerna löses självständigt', () => {
  lika('1.1177', (x) => x * (x - 5) * (x + 1));
  lika('1.1178', (x) => x * x * (x - 3));
  assert.equal(Q('1.1179').rättSvar ** 3 * 2, 54);
  lika('1.1180', (x) => 0.5 * (x + 3) * (x + 1) * (x - 2));
  lika('1.1182', (x) => x ** 3 - 6 * x * x + 11 * x - 6);
  lika('1.1183', (x) => x ** 4 - 16);
  assert.equal(Q('1.1184').rättSvar, rotter((x) => x * x + 9).length);
  assert.equal(Q('1.1186').rättSvar ** 3, 64);
  assert.equal(Q('1.1187').rättSvar, rotter((x) => (x - 3) ** 2 * (x + 1)).length);
  lika('1.1188', (x) => x ** 3 + 5 * x * x);
  lika('1.1189', (x) => (x - 1) * (x * x - 9));
  lika('1.1190', (x) => x ** 3 + x * x - 2 * x);
  lika('1.1191', (x) => x ** 3 - 4 * x * x);
  lika('1.1192', (x) => x ** 3 - 4 * x);
  assert.equal(Q('1.1193').rättSvar, rotter((x) => x ** 3 - x + 1).length);
  assert.equal(Q('1.1194').rättSvar, 2);
  lika('1.1196', (x) => x ** 3 - 3 * x + 1);
  lika('1.1197', (x) => (x * x - 4) * (x * x - 1));
  assert.equal(Q('1.1198').rättSvar, rotter((x) => x * x - 4 * x + 5).length);
  lika('1.1199', (x) => x ** 4 - 8 * x * x - 9);
  assert.equal((Q('1.1200').rättSvar + 1) ** 3 - Q('1.1200').rättSvar ** 3, 37);
  assert.deepEqual(rotter((x) => x ** 3 + x * x - 12, 0, 10), [Q('1.1201').rättSvar]);
  const a = Q('1.1202').rättSvar; assert.equal(rotter((x) => x * x + 4 * x + a).length, 2); assert.equal(rotter((x) => x * x + 4 * x + a + 1).length, 1);
  for (const cc of Q('1.1203').rättSvar) assert.equal(rotter((x) => x ** 3 - 3 * x - cc).length, 2);
  lika('1.1204', (x) => x ** 3 - 2 * x * x - 5 * x + 6);
  const r = rotter((x) => x ** 3 - Q('1.1205').rättSvar * x); assert.equal(r.length, 3); assert.equal(r[2] - r[0], 6);
  lika('1.1206', (x) => (x * x - 2 * x) ** 2 - 2 * (x * x - 2 * x) - 3);
  const [aa, bb] = Q('1.1207').rättSvar; for (const x of [-1, 0.5, 3]) assert.equal(x ** 3 + aa * x * x + bb * x, x * (x - 2) ** 2);
});

test('språkgenomläsningen av äldre kort', () => {
  const omr = B.filter((q) => q.omr === 'polynomekvationer');
  for (const q of omr) assert.doesNotMatch(q.t, /Lös ekvationen:|ges av|Du får använda GeoGebra|Ange svar med|beror på parametern/, q.id);
  for (const id of ['1.244', '1.245']) assert.equal(Q(id).kgInstruktion, 'Svara med tre decimaler.');
  assert.equal(Q('1.247').kgInstruktion, 'Svara med två decimaler.');
});
