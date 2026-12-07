'use strict';
/* Ma3c derivatans definition, påfyllnad och språkgenomläsning 2026-12-07 (agent/MA3_DERIVATANS_DEFINITION_2026-12-07.md):
   32 kort 2.1346–2.1377 och omskrivna texter i äldre kort. Kontrollerar metadata, nivåer, facit, flerval och räknar om
   svaren självständigt, derivatorna numeriskt med mycket små h. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 derivatans_definition 2026-12-07');
const Q = (id) => { const t = B.find((x) => x.id === id); assert.ok(t, id); return t; };
/* Derivatan numeriskt med central differenskvot och litet h. */
const D = (f, a) => (f(a + 1e-6) - f(a - 1e-6)) / 2e-6;
const nara = (a, b, e = 1e-6) => assert.ok(Math.abs(a - b) < e, `${a} ≠ ${b}`);
const js = (s) => s.replace(/(\d)([a-z(])/g, '$1*$2').replace(/\^/g, '**');
const lika = (id, f, v) => {
  const g = Function(v, 'return ' + js(Q(id).rättSvar));
  for (const x of [-2.5, -1, 0.3, 0.5, 3, 7]) nara(g(x), f(x), 1e-6);
};

test('32 kort 2.1346–2.1377 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1346 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'derivatans_definition', q.id);
    assert.equal(q.kap, 2, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Derivatans definition': 16, 'Tolka differenskvoter och gränsvärden': 16 });
  /* Miniräknare bara där decimaler kvadreras eller kuberas. */
  assert.deepEqual(nya.filter((q) => q.miniräknare).map((q) => q.id), ['2.1347', '2.1363', '2.1372', '2.1377']);
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|abc-formeln|[Dd]essutom|sammanlagd|approximera/;
  for (const q of nya) {
    assert.match(q.s, /facit-steglista/, q.id);
    const steg = [...q.s.matchAll(/<li>([\s\S]*?)<\/li>/g)];
    assert.ok(steg.length >= 2, q.id);
    for (const m of steg) assert.match(m[1], /^<p class="facit-rubrik">/, q.id);
    assert.ok(steg.some((m) => /^<p class="facit-rubrik">[^]*?\\\(/.test(m[1])), q.id + ': formel i en rubrik');
    for (const m of steg) assert.doesNotMatch(m[1].match(/^<p class="facit-rubrik">([^]*?)<\/p>/)[1], /^(Kontroll|Tolkning|Rimlighet|Funktionsvärdena|Sätt in värdena från tabellen|Rimlighet i grafen)\.?$/, q.id);
    assert.doesNotMatch(q.t + q.s + q.ledtrad, FORBJUDET, q.id);
    assert.doesNotMatch(q.t, /exakt|decimal|heltal|avrund|Använd derivatans definition för att/i, q.id);
    for (const m of (q.t + q.s + q.ledtrad).matchAll(/\\\(([\s\S]*?)\\\)/g)) assert.doesNotMatch(m[1], /[<>]/, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar, q.id);
    }
  }
  assert.equal(new Set(nya.map((q) => q.s)).size, nya.length, 'inga identiska facit');
  assert.equal(nya.filter((q) => /<svg/.test(q.t)).length, 3, 'tre kort med graf i frågan');
});

test('svaren räknas om självständigt', () => {
  nara(Q('2.1346').rättSvar, ((9 + 1) - (1 + 1)) / 2);
  nara(Q('2.1347').rättSvar, (11.62 - 11) / 0.1);
  nara(Q('2.1349').rättSvar, D((x) => 4 - 2 * x, 1));
  lika('2.1350', (h) => (2 + h) ** 2, 'h');
  assert.equal(Q('2.1351').rättSvar, 6);
  nara(Q('2.1352').rättSvar, D((x) => x * x + 4, 0));
  nara(Q('2.1353').rättSvar, D((t) => 20 + 3 * t, 5));
  assert.equal(Q('2.1354').rättSvar, '\\(6h+h^2\\)');
  for (const h of [0.5, 2]) assert.equal((3 + h) ** 2 - 9, 6 * h + h * h);
  nara(Q('2.1357').rättSvar, (160 - 152) / 2);
  nara(Q('2.1358').rättSvar, D((x) => x * x - 4 * x, 3));
  nara(Q('2.1359').rättSvar, D((x) => 3 * x * x, -1));
  nara(Q('2.1361').rättSvar, D((t) => t * t + 2 * t, 2));
  nara(Q('2.1362').rättSvar, D((x) => 5 - x * x, 2));
  nara(Q('2.1363').rättSvar, (4.1 ** 2 - 3.9 ** 2) / 0.2);
  lika('2.1364', (h) => ((1 + h) ** 2 + 3 - 4) / h, 'h');
  nara(Q('2.1365').rättSvar, D((x) => 0.5 * x * x + 10 * x, 10));
  assert.equal(Q('2.1366').rättSvar, 12);
  nara(Q('2.1367').rättSvar, D((x) => 0.5 * x * x, 2));
  assert.equal(2 * Q('2.1368').rättSvar, 10);
  assert.ok((1.5 ** 2 - 1) / 0.5 > D((x) => x * x, 1)); assert.equal(Q('2.1369').rättSvar, 'Större');
  lika('2.1370', (x) => D((t) => t * t - 6 * t, x), 'x');
  nara(Q('2.1371').rättSvar, D((x) => x ** 3 - x, 2));
  nara(Q('2.1372').rättSvar, D((r) => Math.PI * r * r, 3));
  nara(D((x) => Q('2.1373').rättSvar * x * x, 1), 10);
  nara(Q('2.1374').rättSvar, D((x) => 2 / x, 1));
  lika('2.1375', (x) => D((t) => t ** 3, x), 'x');
  nara(D((x) => x * x + Q('2.1376').rättSvar * x, 2), 7);
  nara(Q('2.1377').rättSvar, (1.1 ** 3 - 0.9 ** 3) / 0.2 - D((x) => x ** 3, 1));
});

test('nivå 3 i området har egna svar', () => {
  for (const q of nya) assert.ok(![7, '1/6'].includes(q.rättSvar), q.id);
});

test('språkgenomläsningen av äldre kort', () => {
  for (const q of B.filter((x) => x.omr === 'derivatans_definition')) {
    assert.doesNotMatch(q.t, /Använd derivatans definition (för att|och) bestäm|f\\prime|ska vi|skriver vi|Eleven skriver|approximera/, q.id);
  }
  assert.match(Q('2.801').t, /Bestäm \\\(f'\(3\)\\\) med hjälp av derivatans definition om \\\(f\(x\)=x\^2\\\)\./);
  assert.doesNotMatch(Q('2.25').t, /Svara med/);
});
