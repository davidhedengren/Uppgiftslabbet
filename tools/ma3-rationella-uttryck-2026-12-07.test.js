'use strict';
/* Ma3c rationella uttryck, påfyllnad och språkgenomläsning 2026-12-07 (agent/MA3_RATIONELLA_UTTRYCK_2026-12-07.md):
   32 kort 1.1272–1.1303 och omskrivna texter i äldre kort. Kontrollerar metadata, nivåer, facit, flerval och räknar om
   svaren självständigt. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 rationella_uttryck 2026-12-07');
const Q = (id) => { const t = B.find((x) => x.id === id); assert.ok(t, id); return t; };
const INTE = 'Ange för vilka \\(x\\) uttrycket inte är definierat.';
/* Heltalsnollställen till ett polynom (givet som funktion) i intervallet −20..20. */
const nollor = (f) => { const r = []; for (let x = -20; x <= 20; x++) if (Math.abs(f(x)) < 1e-12) r.push(x); return r; };

test('32 kort 1.1272–1.1303 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1272 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'rationella_uttryck', q.id);
    assert.equal(q.kap, 1, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    assert.equal(q.miniräknare, false, q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Definitionsmängd för rationella uttryck': 16, 'Räkna med rationella uttryck': 16 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|abc-formeln|[Dd]essutom|sammanlagd|uteslutas|förbjudna|tillåtna i originaluttrycket/;
  for (const q of nya) {
    assert.match(q.s, /facit-steglista/, q.id);
    const steg = [...q.s.matchAll(/<li>([\s\S]*?)<\/li>/g)];
    assert.ok(steg.length >= 2, q.id);
    for (const m of steg) assert.match(m[1], /^<p class="facit-rubrik">/, q.id);
    assert.ok(steg.some((m) => /^<p class="facit-rubrik">[^]*?\\\(/.test(m[1])), q.id + ': formel i en rubrik');
    for (const m of steg) assert.doesNotMatch(m[1].match(/^<p class="facit-rubrik">([^]*?)<\/p>/)[1], /^(Kontroll|Tolkning|Jämför|I grafen|Invertera|Nollstället|pq-formeln|Rimlighet|Med bråk)\.?$/, q.id);
    assert.doesNotMatch(q.t + q.s + q.ledtrad, FORBJUDET, q.id);
    assert.doesNotMatch(q.t, /exakt(?! ett)|decimal|heltal|avrund/i, q.id);
    for (const m of (q.t + q.s + q.ledtrad).matchAll(/\\\(([\s\S]*?)\\\)/g)) assert.doesNotMatch(m[1], /[<>]/, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar, q.id);
    }
  }
  assert.equal(new Set(nya.map((q) => q.s)).size, nya.length, 'inga identiska facit');
  assert.ok(nya.some((q) => /<svg/.test(q.t)), 'minst en graf');
});

test('frågan om definitionsmängd står i ett eget stycke efter uttrycket', () => {
  for (const q of B.filter((x) => x.omr === 'rationella_uttryck' && x.t.includes(INTE))) {
    assert.match(q.t, new RegExp('</p>\\s*<p>' + INTE.replace(/[\\()]/g, '\\$&')), q.id);
  }
  for (const id of ['1.1273', '1.1276', '1.1278', '1.1284', '1.1289', '1.424']) assert.ok(Q(id).t.includes(INTE), id);
});

test('svaren räknas om självständigt', () => {
  assert.equal(Q('1.1272').rättSvar, (3 + 3) / (3 - 1));
  assert.deepEqual(nollor((x) => x + 4), [Q('1.1273').rättSvar]);
  assert.equal(Q('1.1275').rättSvar, 2); assert.equal((2 - 2) / (2 + 5), 0);
  assert.deepEqual(nollor((x) => 2 * x - 6), [Q('1.1276').rättSvar]);
  assert.equal(Q('1.1277').rättSvar, 3 / 4);
  assert.deepEqual(nollor((x) => x * (x - 7)), Q('1.1278').rättSvar);
  assert.equal(Q('1.1279').rättSvar, 4 / (-2 + 3));
  assert.deepEqual(nollor((x) => x - 1), [Q('1.1280').rättSvar]);
  assert.equal(Q('1.1282').rättSvar, 30 / 3);
  assert.equal(Q('1.1283').rättSvar, -2.5);
  assert.deepEqual(nollor((x) => x * x + 3 * x), Q('1.1284').rättSvar);
  const x85 = Q('1.1285').rättSvar; assert.equal((x85 + 5) / (x85 - 1), 3);
  assert.equal(Q('1.1287').rättSvar, (2000 + 15 * 100) / 100);
  assert.equal(4 ** 2 - Q('1.1288').rättSvar, 0);
  assert.deepEqual(nollor((x) => x * x + 2 * x - 8), Q('1.1289').rättSvar);
  assert.equal(Q('1.1290').rättSvar, 50 * 5 / (25 + 25));
  assert.equal(Q('1.1291').rättSvar, nollor((x) => x ** 3 - 4 * x).length);
  assert.equal(Q('1.1293').rättSvar, 6 * 3 / (6 + 3));
  assert.equal(Q('1.1294').rättSvar, 1 / 1 + 1 / 2);
  const b = Q('1.1295').rättSvar; assert.ok(b > 0); assert.equal(b * b / 4 - 9, 0); assert.deepEqual(nollor((x) => x * x + b * x + 9), [-3]);
  assert.equal(2 / (40 + Q('1.1296').rättSvar), 0.025);
  assert.equal(Q('1.1297').rättSvar, 3);
  for (const x of Q('1.1298').rättSvar) { assert.notEqual(x, -1); assert.ok(Math.abs((x - 1) / (x + 1) - (x - 1)) < 1e-12); }
  assert.deepEqual(nollor((x) => (x - 1) - (x - 1) * (x + 1)), [0, 1]);
  assert.ok(Math.abs(1 / 10 - 1 / 30 - 1 / Q('1.1299').rättSvar) < 1e-12);
  const [a, bb] = Q('1.1300').rättSvar; assert.equal(bb / -2, -1); assert.equal((4 * a + bb) / 2, 7);
  assert.ok(Math.abs(1 / 6 + 1 / Q('1.1301').rättSvar - 1 / 4) < 1e-12);
  const [k, x02] = Q('1.1302').rättSvar; assert.deepEqual(nollor((x) => x * x - 2 * x + k), [x02]); assert.equal(4 - 4 * k, 0);
  const v = Q('1.1303').rättSvar; assert.ok(Math.abs(10 / v + 10 / (v + 5) - 5 / 3) < 1e-12);
  assert.equal(Q('1.1274').alternativ.find((x) => x.ratt).txt, '\\(\\dfrac{1}{x^2+1}\\)');
  assert.equal(Q('1.1292').alternativ.find((x) => x.ratt).txt, '\\(\\dfrac{x}{x^2-4}\\)');
});

test('språkgenomläsningen av äldre kort', () => {
  for (const q of B.filter((x) => x.omr === 'rationella_uttryck')) {
    assert.doesNotMatch(q.t, /måste uteslutas|inte är tillåtna|förbjudna x-värden|Använd GeoGebra/, q.id);
  }
  assert.match(Q('1.424').t, /Uttrycket är \\\[\\frac\{x\+1\}\{x-4\}\\\]/);
});
