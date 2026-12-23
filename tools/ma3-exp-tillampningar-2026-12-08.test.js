'use strict';
/* Ma3c/Ma3b exponentialmodeller, påfyllnad och språkgenomläsning 2026-12-08 (agent/MA3_EXP_TILLAMPNINGAR_2026-12-08.md):
   32 kort 2.1378–2.1409 och omskrivna texter i 16 äldre kort. Kontrollerar metadata, nivåer, facit och flerval och
   räknar om alla svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 exp_tillampningar 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === 'exp_tillampningar'); assert.ok(t, id); return t; };
const { exp: E, log: L } = Math, r1 = (x) => Math.round(x * 10) / 10, rd = (x, d) => Math.round(x * 10 ** d) / 10 ** d;
const ar = (id, v) => assert.equal(Q(id).rättSvar, v, id);

test('32 kort 2.1378–2.1409 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1378 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'exp_tillampningar', q.id);
    assert.equal(q.kap, 2, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
    if (typeof q.rättSvar === 'number' && q.tolerans > 0) { assert.equal(q.miniräknare, true, q.id); assert.ok(q.kgInstruktion, q.id); }
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Exponentialmodeller med e och ln': 25, 'Derivata i exponentialmodeller': 7 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|befinner sig|abc-formeln/;
  for (const q of nya) {
    assert.match(q.s, /facit-steglista/, q.id);
    const steg = [...q.s.matchAll(/<li>([\s\S]*?)<\/li>/g)];
    assert.ok(steg.length >= 2, q.id);
    for (const m of steg) assert.match(m[1], /^<p class="facit-rubrik">/, q.id);
    assert.ok(steg.some((m) => /^<p class="facit-rubrik">[^]*?\\\(/.test(m[1])), q.id + ': formel i en rubrik');
    assert.doesNotMatch(q.t + q.s + q.ledtrad, FORBJUDET, q.id);
    assert.doesNotMatch(q.t, /decimal|heltal|avrund|Ange med|exakt/i, q.id);
    for (const m of (q.t + q.s + q.ledtrad).matchAll(/\\\(([\s\S]*?)\\\)/g)) assert.doesNotMatch(m[1], /[<>]/, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar, q.id);
    }
  }
  assert.equal(new Set(nya.map((q) => q.s)).size, nya.length, 'inga identiska facit');
  assert.equal(nya.filter((q) => /<svg/.test(q.t)).length, 1, 'avsvalningsgrafen');
  assert.equal(nya.filter((q) => /<table/.test(q.t)).length, 1, 'besökartabellen');
});

test('svaren räknas om självständigt', () => {
  ar('2.1378', Math.round(300 * E(0.6))); ar('2.1380', r1(80 * E(-0.5))); ar('2.1381', r1(100 * (E(0.04) - 1)));
  ar('2.1384', r1(2.4 * E(0.12))); ar('2.1385', 22 + 68); ar('2.1386', r1(8 * E(-0.6))); ar('2.1387', r1(101 * E(-0.36)));
  ar('2.1389', r1(100 * E(-0.7)));
  ar('2.1390', r1(L(2) / 0.1)); ar('2.1391', Math.round(150 * E(0.6))); ar('2.1392', rd(L(2) / 5, 3));
  ar('2.1393', r1(L(4 / 3) / 0.03)); ar('2.1394', rd(L(1.03), 4)); ar('2.1395', r1((100 * E(1) - 100) / 2));
  ar('2.1396', r1(10 * L(3.5))); ar('2.1397', Math.round(50000 * E(-0.6))); ar('2.1398', r1(L(10) / 0.3)); ar('2.1400', rd(L(0.92), 4));
  assert.ok(Math.abs(4200 * E(13 * L(4 / 3) / 5) - Q('2.1401').rättSvar) <= Q('2.1401').tolerans);
  ar('2.1402', Math.round(1000 * E(0.5) - 1500)); ar('2.1403', Math.round(L(7.5) / (L(75 / 40) / 10)));
  ar('2.1404', r1(100 * (1 - 0.5 ** (1 / 8)))); ar('2.1405', r1(L(4 / 3) / 0.2));
  ar('2.1406', Math.round(200 * (1 + E(-0.8) + E(-1.6)))); ar('2.1407', r1((6 * L(3)) / L(2)));
  assert.ok(Math.abs(900 / L(1.06) - Q('2.1408').rättSvar) <= Q('2.1408').tolerans);
  assert.ok(Math.abs((5730 * L(1 / 0.7)) / L(2) - Q('2.1409').rättSvar) <= Q('2.1409').tolerans);
  /* Flervalen: rätt modell och rätt tolkning. */
  assert.match(Q('2.1379').rättSvar, /50e\^\{0\{,\}3t\}/);
  assert.equal(Q('2.1382').rättSvar, '20 °C');
  assert.match(Q('2.1388').rättSvar, /0\{,\}95\^t/);
  assert.ok(Math.abs(180000 * E(-0.45) - 115000) < 1000);
});

test('språkgenomläsningen av äldre kort', () => {
  for (const q of B.filter((x) => x.omr === 'exp_tillampningar' && !/mängdträning/.test(x.tillagd || ''))) {
    assert.doesNotMatch(q.t, /sammanlagd|dessutom|kontinuerlig variabel|Ett sönderfall beskrivs|Välj ett alternativ|med en decimal\.|En modell är/, q.id);
  }
  assert.equal(Q('3.656').kgInstruktion, 'Avrunda till en decimal.');
  assert.ok(Q('3.656').svarEnhet);
});
