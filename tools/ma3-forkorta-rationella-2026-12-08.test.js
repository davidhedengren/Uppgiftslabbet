'use strict';
/* Ma3c/Ma3b förkorta rationella uttryck, påfyllnad 2026-12-08 (agent/MA3_FORKORTA_RATIONELLA_2026-12-08.md):
   32 kort 1.1368–1.1399 och åtta omskrivna äldre kort. Kontrollerar metadata, nivåer, facit och flerval. Förkortade
   svar jämförs numeriskt med det ursprungliga uttrycket, och villkor och talsvar räknas om. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 forkorta_rationella 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === 'forkorta_rationella'); assert.ok(t, id); return t; };
const js = (s) => s.replace(/\^/g, '**').replace(/(\d|\))(?=[x(])/g, '$1*').replace(/x(?=[x(])/g, 'x*');
const f = (s) => Function('x', 'return ' + js(s));
const lika = (svar, ursprung, id) => {
  const g = f(svar);
  for (const x of [-2.5, 0.3, 1.7, 3.2, 7.9]) {
    const u = ursprung(x);
    assert.ok(Math.abs(g(x) - u) < 1e-9 * Math.max(1, Math.abs(u)), id + ' x=' + x);
  }
};
const forkortat = (id, ursprung) => {
  const q = Q(id);
  assert.equal(q.svarFormat, 'förkortat_uttryck', id);
  lika(q.rättSvar, ursprung, id);
};

test('32 kort 1.1368–1.1399 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1368 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'forkorta_rationella', q.id);
    assert.equal(q.kap, 1, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    assert.equal(q.miniräknare, false, q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Förkorta rationella uttryck': 22, 'Förenkla och ange definitionsvillkor': 10 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|abc-formeln|inte tillåtna/;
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
});

test('förkortningar, villkor och talsvar räknas om', () => {
  forkortat('1.1368', (x) => 12 * x * x / (8 * x)); forkortat('1.1369', (x) => (5 * x + 10) / 5);
  forkortat('1.1370', (x) => x * (x - 7) / (4 * (x - 7))); forkortat('1.1372', (x) => (x * x + 3 * x) / x);
  forkortat('1.1376', (x) => (4 * x - 8) / (6 * x - 12)); forkortat('1.1378', (x) => 2 * (x + 1) ** 2 / (6 * (x + 1)));
  forkortat('1.1380', (x) => (x * x - 100) / (2 * x - 20)); forkortat('1.1381', (x) => (x * x - x - 12) / (x - 4));
  forkortat('1.1382', (x) => (x * x - 8 * x + 16) / (x * x - 16)); forkortat('1.1384', (x) => (x ** 3 + 2 * x * x) / (x * x + 2 * x));
  forkortat('1.1387', (x) => (x * x + 5 * x + 6) / (x + 3)); forkortat('1.1388', (x) => (x * x - 9) / (3 - x));
  forkortat('1.1392', (x) => (x ** 3 - 9 * x) / (x * x - 6 * x + 9)); forkortat('1.1393', (x) => ((x - 2) ** 2 - 1) / (x - 3));
  forkortat('1.1394', (x) => (x ** 4 - 1) / (x * x + 1)); forkortat('1.1396', (x) => (x ** 3 - 8) / (x * x - 4));
  forkortat('1.1398', (x) => ((x + 1) ** 2 - 4) / (x * x + 4 * x + 3));
  for (const [id, u, noll] of [['1.1385', (x) => (x * x - 25) / (x * x + 5 * x), (x) => x * x + 5 * x],
    ['1.1391', (x) => (2 * x * x - 8) / (x * x + x - 6), (x) => x * x + x - 6]]) {
    const q = Q(id);
    assert.deepEqual(q.svarFormat, ['förkortat_uttryck', ['numeriskt', 'numeriskt']], id);
    lika(q.rättSvar[0], u, id);
    for (const x of q.rättSvar[1]) assert.equal(noll(x), 0, id + ' ' + x);
  }
  assert.equal(Q('1.1373').rättSvar, -3); assert.equal(Q('1.1375').rättSvar, 13 + 7);
  assert.deepEqual(Q('1.1377').rättSvar, [-5, 2]); assert.equal(Q('1.1383').rättSvar, -2);
  assert.equal(Q('1.1386').rättSvar, 2); assert.equal(Q('1.1389').rättSvar, 5);
  assert.deepEqual(Q('1.1395').rättSvar, [1, -6]);
  for (const x of [0.3, 4.1]) assert.ok(Math.abs((x * x + x - 6) / (x * x - 9) - (x - 2) / (x - 3)) < 1e-9);
  for (const a of Q('1.1397').rättSvar) assert.ok([2, -2].some((x) => x * x + a * x - 10 === 0), 'a=' + a);
  assert.deepEqual(Q('1.1397').rättSvar.slice().sort(), [-3, 3]);
  const [x0, v] = Q('1.1399').rättSvar;
  assert.equal(x0, 3); assert.ok(Math.abs(v - (x0 + 2) / (x0 + 3)) < 1e-12);
  assert.equal(x0 * x0 - x0 - 6, 0); assert.equal(x0 * x0 - 9, 0);
});

test('språkgenomläsningen av äldre kort', () => {
  for (const id of ['1.1086', '1.1087', '1.1088', '1.1089', '1.1090', '1.1091']) {
    const q = Q(id);
    assert.doesNotMatch(JSON.stringify(q), /inte tillåtna i uttrycket/, id);
    assert.match(q.t, /Ange för vilka \\\(x\\\) uttrycket inte är definierat\./, id);
  }
  assert.doesNotMatch(Q('1.502').t, /Förenklat uttryck|x\\\)-värde/);
  assert.doesNotMatch(Q('1.03').t, /Det rationella uttrycket|alla reella/);
});
