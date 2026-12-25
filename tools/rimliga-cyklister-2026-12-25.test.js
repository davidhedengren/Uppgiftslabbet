'use strict';
// Kvalitetslyftet omgång 316: cyklister har rimligt luftmotstånd och rimlig fart, och små askar kostar ören.
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const las = (fil) => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter((q) => !q.historisk);
};
const FY1 = las('uppgifter.js');
const MA3C = las('uppgiftermato1.js');
const MA4 = las('uppgiftermato2.js');

test('Fy1 5.574 har ett luftmotstånd som passar en cyklist', () => {
  const q = FY1.find((x) => x.id === '5.574');
  const sin = (g) => Math.sin((g * Math.PI) / 180);
  assert.ok(Math.abs(q.rättSvar[0] - (80 * 9.82 * sin(3)) / 144) < 1e-9);
  assert.ok(Math.abs(q.rättSvar[1] - (80 * 9.82 * sin(1.5) + 0.29 * 25) * 5) < 1e-9);
  assert.ok(q.rättSvar[0] > 0.15 && q.rättSvar[0] < 0.4);
  assert.match(q.spelDelar[0].s, /0,286 kg\/m/);
  assert.match(q.spelDelar[1].s, /139 W/);
});

test('Ma4 3.526 och 3.26 har rimlig fart', () => {
  const raket = MA4.find((x) => x.id === '3.526');
  const fart = (5 / Math.cos((39 * Math.PI) / 180) ** 2) * ((2.5 * Math.PI) / 180);
  assert.ok(Math.abs(raket.rättSvar - fart) < 0.001);
  assert.match(raket.s, /cirka 0,36 km\/s/);
  assert.doesNotMatch(MA4.find((x) => x.id === '3.26').t, /cyklist/i);
});

test('ingen cyklist i Ma3c kör fortare än 16 m/s på linjär acceleration', () => {
  let antal = 0;
  for (const q of MA3C) {
    const m = q.t.match(/cyklist[^]*?v\(t\)=(\d+(?:\{,\}\d+)?)\+(\d*(?:\{,\}\d+)?)t/);
    const tid = q.t.match(/under (?:de första )?(\d+) sekunder|=(\d+)\\?\)?\?/);
    if (!m || !tid) continue;
    const tal = (s) => (s === '' ? 1 : Number(s.replace('{,}', '.')));
    antal++;
    assert.ok(tal(m[1]) + tal(m[2]) * Number(tid[1] ?? tid[2]) <= 16, q.id);
  }
  assert.ok(antal >= 2, String(antal));
});

test('Ma3c 3.226 räknar i öre', () => {
  const q = MA3C.find((x) => x.id === '3.226');
  assert.equal(q.svarEnhet, 'öre');
  assert.doesNotMatch(q.t.replace(/<svg[^]*?<\/svg>/g, '') + q.s, /kr/);
});
