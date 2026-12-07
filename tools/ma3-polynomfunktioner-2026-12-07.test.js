'use strict';
/* Ma3c polynomfunktioner, påfyllnad och språkgenomläsning 2026-12-07 (agent/MA3_POLYNOMFUNKTIONER_2026-12-07.md):
   32 kort 1.1145–1.1176 och omskrivna texter i äldre kort. Kontrollerar metadata, nivåer, facit, flerval och räknar om svaren. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 polynomfunktioner 2026-12-07');
const Q = (id) => { const t = B.find((x) => x.id === id); assert.ok(t, id); return t; };

test('32 kort 1.1145–1.1176 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1145 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 };
  for (const q of nya) {
    assert.equal(q.omr, 'polynomfunktioner', q.id);
    assert.equal(q.kap, 1, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    assert.equal(q.miniräknare, false, q.id);
    niv[q.traningsniva]++;
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  for (const q of nya.filter((x) => x.traningsniva === 4)) assert.ok(['0/2/0', '0/1/2'].includes(q.poang), q.id);
  assert.ok(nya.filter((q) => q.t.includes('<svg')).length >= 10);
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|abc-formeln|[Dd]essutom|sammanlagd/;
  for (const q of nya) {
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /class="facit-svar"/, q.id);
    const steg = [...q.s.matchAll(/<li>([\s\S]*?)<\/li>/g)];
    assert.ok(steg.length >= 2, q.id);
    for (const m of steg) assert.match(m[1], /^<p class="facit-rubrik">/, q.id);
    assert.ok(steg.some((m) => /^<p class="facit-rubrik">[^]*?\\\(/.test(m[1])), q.id + ': formel i en rubrik');
    assert.doesNotMatch(q.t + q.s + q.ledtrad, FORBJUDET, q.id);
    assert.ok(String(q.ledtrad).replace(/<[^>]+>/g, '').trim().length >= 15, q.id);
    for (const m of (q.t + q.s + q.ledtrad).matchAll(/\\\(([\s\S]*?)\\\)/g)) assert.doesNotMatch(m[1], /[<>]/, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar, q.id);
    }
  }
  assert.equal(new Set(nya.map((q) => q.s)).size, nya.length, 'inga identiska facit');
  assert.ok(nya.filter((q) => /^<p>Bestäm/.test(q.t) || /<p>Bestäm/.test(q.t)).length <= 18, 'varierade uppmaningar');
});

test('svaren räknas om', () => {
  const max = (f, a, b) => Math.max(...Array.from({ length: 2001 }, (_, i) => f(a + (b - a) * i / 2000)));
  assert.equal(Q('1.1145').rättSvar, max((x) => -((x - 2) ** 2) + 5, 0, 4));
  assert.equal(Q('1.1146').rättSvar, (1 + 5) / 2);
  assert.deepEqual(Q('1.1147').rättSvar, [-2, 4]);
  assert.equal(Q('1.1148').rättSvar, 2);
  assert.deepEqual(Q('1.1150').rättSvar, [-2, 0, 3]);
  assert.equal(4 + 2 * Q('1.1151').rättSvar + 3, 3);
  assert.deepEqual(Q('1.1152').rättSvar, [0, -4]);
  assert.equal(Q('1.1154').rättSvar, Math.min(...[0, 1, 2, 3, 4, 5].map((x) => (x - 3) ** 2 - 2)));
  assert.equal(Q('1.1156').rättSvar, -2 * 25 + 40 * 5 - 50);
  assert.ok(Math.abs(Q('1.1157').rättSvar - max((x) => -0.05 * x * x + 0.6 * x + 2, 0, 12)) < 1e-9);
  assert.equal(Q('1.1158').rättSvar, '-(x+1)(x-5)');
  assert.equal(Q('1.1159').rättSvar, max((x) => x * (40 - 2 * x), 0, 20));
  const [a, b] = Q('1.1160').rättSvar; for (const x of [-3, 4]) assert.equal(x * x + a * x + b, 0);
  const cc = Q('1.1161').rättSvar; assert.equal(16 - 32 + cc, 3);
  const f19 = (x) => (x - 1) ** 2 * (x + 2); let n = 0;
  for (let x = -3; x < 3; x += 0.001) if ((f19(x) - 2) * (f19(x + 0.001) - 2) < 0) n++;
  assert.equal(Q('1.1162').rättSvar, n);
  assert.equal(Q('1.1163').rättSvar, 4);
  const r = Q('1.1164').rättSvar; assert.equal(r ** 3 - 7 * r + 6, 0);
  assert.equal(Q('1.1165').rättSvar, 30); assert.equal(-900 + 1800 - 500, max((x) => -x * x + 60 * x - 500, 0, 60));
  assert.deepEqual(Q('1.1167').rättSvar, [2, 4]); for (const x of [2, 4]) assert.equal(-x * x + 6 * x - 5, 3);
  assert.equal(Q('1.1169').rättSvar, max((x) => x * (30 - 3 * x), 0, 10));
  assert.equal(Q('1.1170').rättSvar, 4);
  assert.equal(Q('1.1171').rättSvar, '-2(x+1)(x-5)'); assert.equal(-2 * 1 * -5, 10);
  assert.ok(Math.abs(Q('1.1172').rättSvar - 0.4) < 1e-12);
  assert.ok(Math.abs(Q('1.1174').rättSvar - max((x) => x * (6 - 2 * x), 0, 3)) < 1e-9);
  const [bb, c2] = Q('1.1175').rättSvar; for (const x of [-2, 5]) assert.equal(x ** 3 + bb * x * x + c2 * x, 0);
  const [a3, b3, c3] = Q('1.1176').rättSvar; assert.equal(c3, -10); assert.equal(-b3 / (2 * a3), 3); assert.equal(a3 * 9 + b3 * 3 + c3, 8);
  assert.ok(a3 < 0);
});

test('språkgenomläsningen av äldre kort: inget ”Dessutom”, ”Låt” eller ”parametern” kvar', () => {
  const omr = B.filter((q) => q.omr === 'polynomfunktioner');
  for (const q of omr) {
    const t = q.t + (q.spelIntro || '') + (q.spelDelar || []).map((d) => (d.t || '') + (d.fraga || '')).join('');
    assert.doesNotMatch(t, /Dessutom|dessutom|<p>Låt |parametern|används endast|definieras av/, q.id);
  }
  assert.match(Q('1.217').t, /Bestäm \\\(p\(0\)\\\)/);
  assert.equal(Q('1.217').rättSvar, -10);
});
