'use strict';
// Kvalitetslyftet omgång 315: låneräntor per månad är högst 2 %, och facit i de två ändrade korten räknas om.
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const las = (fil) => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter((q) => !q.historisk);
};
const BANKER = { ma1: las('uppgifterma1.js'), matf1: las('uppgiftermatf1.js') };
const text = (h) => h.replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\{,\}/g, ',').replace(/\s+/g, ' ');

test('ingen månadsränta är högre än 2 %', () => {
  let antal = 0;
  for (const [namn, bank] of Object.entries(BANKER)) {
    for (const q of bank) {
      const t = text(q.t);
      for (const m of t.matchAll(/månadsränt(?:a|an)(?: är| på)? (\d+(?:,\d+)?)( %)?|(\d+(?:,\d+)?) % (?:månadsränta|ränta per månad)/g)) {
        const r = Number((m[1] ?? m[3]).replace(',', '.')) * (m[1] && !m[2] ? 100 : 1);
        antal++;
        assert.ok(r <= 2, `${namn} ${q.id}: ${m[0]}`);
      }
    }
  }
  assert.ok(antal >= 12, String(antal));
});

test('svaren är omräknade', () => {
  const lan = BANKER.matf1.find((q) => q.id === '2.700');
  let b = 3000;
  for (let i = 0; i < 3; i++) b = 1.015 * b - 200;
  assert.equal(Math.round(b), lan.rättSvar[0]);
  assert.match(lan.spelDelar[0].s, /Cirka 2 528 kr/);
  const blad = BANKER.ma1.find((q) => q.id === '6.09');
  assert.equal(Number(blad.rättSvar[0]), 24000 * 0.015 + 1200);
  assert.match(blad.spelDelar[0].s, /1 560 kr/);
});
