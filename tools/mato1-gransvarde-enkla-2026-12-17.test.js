'use strict';
/* Gränsvärde i Ma3c, nivå 1–2 (användarbeslut 2026-12-17): inga vänster- och högergränsvärden i gransvarde (de kommer
   med deriverbarhet), svåra kort flyttade uppåt och tolv raka kort tillagda.
   tools/mato1-gransvarde-nivaer-2026-12-17.py och tools/bygg-mato1-gransvarde-enkla-2026-12-17.py. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const Q = (id) => { const t = B.find((x) => x.id === id); assert.ok(t, id); return t; };
const GV = B.filter((q) => q.omr === 'gransvarde');
const FLYTT = ['1.483', '1.941', '1.1568', '1.1661', '1.1666', '1.1670', '1.1502', '1.1517', '3.51', '3.816', '1.1516', '1.1579', '1.1679', '1.276', '1.277', '1.1687'];
const UPP_1_2 = ['1.1501', '1.1504', '1.1506', '1.1507', '1.1565', '1.1567', '1.1664', '1.1665', '1.1667', '1.1668'];
const UPP_2_3 = ['1.436', '1.437', '1.525', '1.1575', '3.803', '3.804', '1.1515', '1.1578', '1.1677', '1.1674', '1.1681'];
const ENSIDIG = /vänstergränsvärde|högergränsvärde|ensidig|\\to\s*-?[\d.,{}]+\^\{?[-+]/i;

test('gransvarde har inga vänster- och högergränsvärden', () => {
  for (const q of GV) assert.doesNotMatch(JSON.stringify([q.t, q.s, q.ledtrad, q.alternativ, q.spelIntro, q.spelDelar]), ENSIDIG, q.id);
});

test('korten med ensidiga gränsvärden ligger i deriverbarhet och behåller sin nivå', () => {
  for (const id of FLYTT) {
    const q = Q(id);
    assert.equal(q.omr, 'deriverbarhet', id); assert.equal(q.kap, 3, id);
    assert.equal(q.familj, 'Vänster- och högergränsvärden', id);
    assert.ok(q.omrTidigare.includes('gransvarde'), id);
  }
});

test('svåra kort är flyttade uppåt en nivå', () => {
  for (const id of UPP_1_2) { const q = Q(id); assert.equal(q.omr, 'gransvarde', id); assert.equal(q.traningsniva, 2, id); assert.equal(q.niva, 'E', id); }
  for (const id of UPP_2_3) { const q = Q(id); assert.equal(q.omr, 'gransvarde', id); assert.deepEqual([q.traningsniva, q.niva, q.poang], [3, 'C', '0/1/0'], id); }
});

test('tolv raka kort på nivå 1 och 2 med omräknade svar', () => {
  const nya = B.filter((q) => q.tillagd === 'ma3 gransvarde enkla 2026-12-17');
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 12 }, (_, i) => '1.' + (1693 + i)));
  assert.deepEqual(nya.map((q) => q.traningsniva), [1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2]);
  const lim = (f, a, h = 1e-7) => (f(a - h) + f(a + h)) / 2, oo = (f) => f(1e9);
  const facit = [8 * 5 - 3, (-2) ** 3 - 7, 16 + 8 + 2, 5 ** 2 + 2 ** 2, (1 + 6) / (1 + 4), (2 + 7) / (2 + 3), oo((x) => 31 - 4 / x), null,
    lim((x) => (x * x + 6 * x) / (x + 6), -6), lim((x) => (4 * x * x - 36) / (x - 3), 3), oo((x) => (x + 3) / (5 * x)), oo((x) => (7 * x + 4) / (4 * x - 1))];
  nya.forEach((q, i) => {
    assert.equal(q.omr, 'gransvarde', q.id); assert.equal(q.spel, true, q.id);
    if (facit[i] === null) return;
    assert.ok(Math.abs(q.rättSvar - facit[i]) < 1e-5, `${q.id}: ${q.rättSvar} ≠ ${facit[i]}`);
  });
  const mc = Q('1.1700');
  assert.equal(mc.alternativ.filter((a) => a.ratt).length, 1);
  assert.equal(mc.alternativ[0].ratt, false);
  assert.equal(mc.alternativ.find((a) => a.ratt).txt, 'Kvoten närmar sig 0');
});

test('nivå 1 i gransvarde är fortfarande ett rejält urval', () => {
  const n = (t) => GV.filter((q) => q.traningsniva === t && q.spel).length;
  assert.ok(n(1) >= 30, n(1)); assert.ok(n(2) >= 40, n(2));
});

test('korten om vänster- och högergränsvärden i kontinuitet ligger i deriverbarhet på nivå 3', () => {
  for (const id of ['1.927', '1.1442', '1.1447', '1.1592', '1.1611']) {
    const q = Q(id);
    assert.equal(q.omr, 'deriverbarhet', id); assert.equal(q.kap, 3, id); assert.equal(q.familj, 'Vänster- och högergränsvärden', id);
    assert.deepEqual([q.traningsniva, q.niva, q.poang], [3, 'C', '0/1/0'], id);
    assert.ok(q.omrTidigare.includes('kontinuitet'), id);
  }
  const fraga = /vänster- och högergränsvärde|vänstergränsvärde|högergränsvärde|\\to\s*-?[\d.,{}]+\^\{?[-+]/i;
  for (const q of B.filter((w) => w.omr === 'kontinuitet')) assert.doesNotMatch(q.t, fraga, q.id);
});

test('talet e finns inte i gransvarde och kontinuitet, och modellerna har kvar sina gränsvärden', () => {
  const e = /(?<![a-zA-Zåäö\\])e\^|e⁰|e upphöjt|\\mathrm\{e\}|\\ln|\\exp/;
  for (const q of B.filter((w) => w.omr === 'gransvarde' || w.omr === 'kontinuitet')) {
    assert.doesNotMatch(JSON.stringify([q.t, q.s, q.ledtrad, q.alternativ, q.spelDelar]), e, q.id);
  }
  const bas = { '1.431': [0.6, 5000], '1.435': [0.85, 800], '1.520': [0.5, 100], '1.521': [0.7, 80], '1.1501': [0.95, 21], '1.1506': [0.82, 55],
    '1.1525': [0.65, 3000], '1.1565': [0.85, -18], '1.1584': [0.75, 39], '1.1665': [0.9, 220] };
  for (const [id, [a, svar]] of Object.entries(bas)) {
    const q = Q(id);
    assert.ok(q.t.includes(String(a).replace('.', '{,}') + '^{t}'), id);
    assert.equal(q.rättSvar, svar, id);
  }
  assert.deepEqual(Q('1.1680').rättSvar, [1500, 400]);
  assert.equal(Q('1.1527').rättSvar, 3.5); assert.equal(Q('1.454').rättSvar, 2 ** 0 + 7);
});

test('tillämpningsuppgifterna i gransvarde och kontinuitet ligger på minst nivå 2', () => {
  for (const id of ['1.942', '1.1570', '1.925', '1.926', '1.1434', '1.1594', '1.1601']) assert.equal(Q(id).traningsniva, 2, id);
  const sammanhang = /\bkr\b|modell|°C|timm|minut|sekund|kostnad|antal|avgift|porto|vattennivå|spänning|temperatur/i;
  for (const q of B.filter((w) => (w.omr === 'gransvarde' || w.omr === 'kontinuitet') && w.traningsniva === 1)) {
    assert.doesNotMatch(q.t.replace(/<svg[\s\S]*?<\/svg>/g, ''), sammanhang, q.id);
  }
});
