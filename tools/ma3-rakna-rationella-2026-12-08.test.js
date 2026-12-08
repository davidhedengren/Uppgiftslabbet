'use strict';
/* Ma3c/Ma3b räkna med rationella uttryck, påfyllnad 2026-12-08 (agent/MA3_RAKNA_RATIONELLA_2026-12-08.md):
   32 kort 1.1336–1.1367 och fem omskrivna äldre kort. Kontrollerar metadata, nivåer, facit och flerval. Förenklade
   svar jämförs numeriskt med det ursprungliga uttrycket i flera punkter, och talsvar räknas om. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 rakna_rationella 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === 'rakna_rationella'); assert.ok(t, id); return t; };
/* Svar som JavaScript: 2x^2(x+1) → 2*x**2*(x+1), 10a/(a-10) → 10*a/(a-10). En variabel per uttryck. */
const js = (s) => s.replace(/\^/g, '**').replace(/(\d|\))(?=[xva(])/g, '$1*').replace(/([xva])(?=[xva(])/g, '$1*');
const f = (s) => Function('x', 'v', 'a', 'return ' + js(s));
const lika = (id, ursprung) => {
  const q = Q(id), g = f(q.rättSvar);
  for (const x of [-2.5, 0.3, 1.7, 3.2, 7.9, 25]) {
    const u = ursprung(x);
    assert.ok(Math.abs(g(x, x, x) - u) < 1e-9 * Math.max(1, Math.abs(u)), id + ' x=' + x);
  }
  assert.equal(q.svarFormat, 'förkortat_uttryck', id);
  assert.equal(q.svarstyp, 'uttryck', id);
};

test('32 kort 1.1336–1.1367 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1336 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'rakna_rationella', q.id);
    assert.equal(q.kap, 1, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    assert.equal(q.miniräknare, false, q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Räkna med rationella uttryck': 12, 'Multiplicera rationella uttryck': 5, 'Dividera rationella uttryck': 8,
    'Rationella uttryck i tillämpningar och grafer': 7 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|abc-formeln/;
  for (const q of nya) {
    assert.match(q.s, /facit-steglista/, q.id);
    const steg = [...q.s.matchAll(/<li>([\s\S]*?)<\/li>/g)];
    assert.ok(steg.length >= 2, q.id);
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
  }
  assert.equal(new Set(nya.map((q) => q.s)).size, nya.length, 'inga identiska facit');
  assert.equal(nya.filter((q) => /<svg/.test(q.t)).length, 2, 'två kort med figur');
  assert.doesNotMatch(nya.map((q) => q.t).join(''), /lodr|vågr/);
});

test('förenklade uttryck räknas om', () => {
  lika('1.1336', (x) => (3 / x) * (x * x / 6)); lika('1.1338', (x) => 3 / x + 5 / x); lika('1.1339', (x) => x / 3 - x / 6);
  lika('1.1343', (x) => 6 / x / 3); lika('1.1344', (v) => 240 / v); lika('1.1346', (x) => 2 + 1 / x); lika('1.1347', (x) => (x + 2) / 4 * 8);
  lika('1.1348', (x) => (x * x - 9) / (4 * x) * (2 * x) / (x + 3)); lika('1.1349', (x) => (x * x + 2 * x) / (x * x - 1) * (x + 1) / x);
  lika('1.1351', (x) => 2 / x + 1 / (x - 3)); lika('1.1352', (x) => x / (x * x - 4) - 2 / (x * x - 4));
  lika('1.1353', (x) => (x * x - 16) / 3 / ((x + 4) / 6)); lika('1.1354', (x) => (x / 3) / (x * x / 6));
  lika('1.1356', (x) => ((x * x - 1) / x) / ((x + 1) / x)); lika('1.1357', (x) => 1 / x + 1 / (2 * x));
  lika('1.1358', (x) => 4 * x ** 3 / (x + 1) / (2 * x / (x + 1) ** 2));
  lika('1.1359', (v) => 240 / v - 240 / (v + 20)); lika('1.1360', (x) => (x + 1) / (x * x - x) - 1 / (x - 1));
  lika('1.1362', (x) => 1 / (1 / x + 1 / (x + 2))); lika('1.1364', (x) => (1 / x - 1 / 2) / (x - 2));
  lika('1.1365', (a) => 1 / (1 / 10 - 1 / a));
  const tal = (id, u) => { for (const x of [-2.5, 0.3, 3.2, 7.9]) assert.ok(Math.abs(u(x) - Q(id).rättSvar) < 1e-9, id + ' x=' + x); };
  tal('1.1341', (x) => (x / 2) / (x / 6)); tal('1.1350', (x) => (x + 4) / (x - 1) - 5 / (x - 1));
  tal('1.1361', (x) => (x * x + 5 * x + 6) / (x * x - 4) / ((x + 3) / (x - 2)));
  tal('1.1366', (x) => (x ** 3 - x) / (x * x + 2 * x + 1) / ((x * x - x) / (2 * x + 2)));
  assert.equal(Q('1.1337').rättSvar, (3 + 1) / 3 * 3 / (3 - 1));
  assert.equal(Q('1.1345').rättSvar, (8 / 5) * 5 / 2);
  assert.deepEqual(Q('1.1363').rättSvar, [2, 2]);
  for (const x of [0.3, 3.2, 7.9]) assert.ok(Math.abs(2 / (x - 1) + 2 / (x + 1) - 4 * x / (x * x - 1)) < 1e-9);
  const a = Q('1.1367').rättSvar;
  for (const x of [0.3, 4.2, 7.9]) assert.ok(Math.abs(x / (x - a) - a / (x + a) - (x * x + 9) / (x * x - 9)) < 1e-9);
  assert.equal(Q('1.1359').kgInstruktion, 'Skriv svaret som ett enda förkortat bråk.');
});

test('språkgenomläsningen av äldre kort', () => {
  for (const id of ['1.204', '1.885']) assert.match(Q(id).t, /Ange för vilka \\\(x\\\) uttrycket inte är definierat\./, id);
  assert.doesNotMatch(Q('1.204').t, /reella x-värden|inga värden saknas/);
  assert.doesNotMatch(Q('1.885').t, /saknar uttrycket ett värde/);
  assert.match(Q('1.854').t, /^<p>Ett rep som är /);
  assert.match(Q('1.854').t, /Delningen går jämnt upp, utan någon rest\./);
  assert.doesNotMatch(Q('1.921').t, /pauser görs/);
  assert.doesNotMatch(Q('1.922').t, /Svara med/);
  assert.equal(Q('1.922').kgInstruktion, 'Svara med ett uttryck i kr.');
});
