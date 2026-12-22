'use strict';
/* Felrapporter från Kunskapsgymmet 2026-12-10 10:57 (tools/sprak/felrapporter_2026-12-10_1057.py):
   Ma2 4.2070 (tabellen på höjden), Fy1 8.636 (2 h 24 min i facit) och Ma4 3.58 (skuggat område). */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const bank = (fil, namn) => { const c = { window: {} }; vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'), c); return c.window[namn]; };
const hitta = (b, id) => { const q = b.find((x) => x.id === id); assert.ok(q, id); return q; };

test('Ma2 4.2070: tabellen står på höjden och svaret är oförändrat', () => {
  const q = hitta(bank('uppgifterma2.js', 'BANKMA2'), '4.2070');
  assert.match(q.t, /<th scope="col">Årstid<\/th><th scope="col">Relativ frekvens<\/th>/);
  assert.match(q.t, /<tr><td>Sommar<\/td><td>\?<\/td><\/tr>/);
  assert.equal((q.t.match(/<tr>/g) || []).length, 5);
  assert.equal(q.rättSvar, 144); assert.ok(Math.abs((1 - 0.22 - 0.18 - 0.12) * 300 - 144) < 1e-9);
});

test('Fy1 8.636: facit nämner 2 h 24 min', () => {
  const q = hitta(bank('uppgifter.js', 'BANK'), '8.636');
  assert.match(q.s, /2,4 h, det vill säga 2 h 24 min/);
  assert.equal(q.rättSvar, 2.4); assert.equal(0.8 * 4.5 / 1.5, 2.4); assert.equal(0.4 * 60, 24);
});

test('Ma4 3.58: området under kurvan är skuggat och facit följer mallen', () => {
  const q = hitta(bank('uppgiftermato2.js', 'BANKMATO2'), '3.58');
  assert.match(q.t, /och \\\(x\\\)-axeln är skuggat i figuren/);
  const poly = q.t.match(/<polygon points="([^"]+)" fill="#f2a493"/);
  assert.ok(poly, 'skuggning');
  const pts = poly[1].split(' ').map((p) => p.split(',').map(Number));
  assert.deepEqual([pts[0][1], pts[pts.length - 1][1]], [205.8, 205.8], 'skuggningen slutar på x-axeln');
  assert.ok(q.t.indexOf('<polygon') < q.t.indexOf('<polyline'), 'kurvan ritas ovanpå skuggningen');
  assert.match(q.s, /facit-steglista/); assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/); assert.match(q.s, /facit-svar/);
  assert.equal(q.rättSvar, '(1088*pi)/(15)');
  assert.ok(Math.abs(2 * (48 - 16 / 3 - 32 / 5) - 1088 / 15) < 1e-12);
});
