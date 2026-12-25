'use strict';
/* Felrapporter Kunskapsgymmet 2026-12-11 07:56 (tools/sprak/felrapporter_2026-12-11_0756.py):
   polära svar i Ma4 rättas som polär form (Euler eller cos/sin), 4.107 c frågar efter |1/z|,
   största gemensamma faktor i Ma2 1.1435/1.1467/1.1479, mellansteget i Ma2 3.2146 och rubriken i Ma1 2.600. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm');
const bank = (f) => { const c = { window: {} }; vm.runInNewContext(fs.readFileSync(f, 'utf8'), c); return Object.values(c.window).find(Array.isArray); };
const M4 = bank('uppgiftermato2.js'), M2 = bank('uppgifterma2.js'), M1 = bank('uppgifterma1.js');
const Q = (B, id) => B.find((q) => q.id === id);
const F = (q) => (Array.isArray(q.svarFormat) ? q.svarFormat : [q.svarFormat]);

test('polära svar i Ma4 har formatet polar eller polar_0_2pi', () => {
  const polar = { '4.51': [1], '4.200': [0, 1, 2], '4.201': [0, 1, 2], '4.204': [0, 1, 2, 3], '4.205': [0, 1], '4.208': [0, 1, 2], '4.296': [0, 1, 2, 3], '4.430': [0] };
  const intervall = { '4.87': [0, 1, 2, 3], '4.105': [0], '4.114': [0, 1, 2], '4.301': [0, 1, 2, 3] };
  for (const [id, ix] of Object.entries(polar)) for (const i of ix) assert.equal(F(Q(M4, id))[i], 'polar', id + ' ' + i);
  for (const [id, ix] of Object.entries(intervall)) {
    for (const i of ix) assert.equal(F(Q(M4, id))[i], 'polar_0_2pi', id + ' ' + i);
    assert.match(Q(M4, id).t, /0\\le v&lt;2\\pi/, id);
  }
  assert.equal(JSON.stringify(F(Q(M4, '4.206'))), JSON.stringify(['uttryck', 'uttryck', 'uttryck']), '4.206 tränar argumentintervallet och står kvar');
});

test('4.107 c frågar efter |1/z| och svaret är 1/2', () => {
  const q = Q(M4, '4.107');
  assert.equal(JSON.stringify(q.rättSvar), JSON.stringify(['16-16\\sqrt3 i', null, 0.5]));
  assert.match(q.t, /c\) Bestäm \\\(\\left\|\\dfrac\{1\}\{z\}\\right\|\\\) och kontrollera/);
  assert.match(q.spelDelar[2].fraga, /^<p>Bestäm \\\(\\left\|\\dfrac\{1\}\{z\}\\right\|\\\)/);
  for (const s of [q.s, q.spelDelar[2].s]) {
    assert.match(s, /Absolutbelopp(?:et)?: \\\(\|a\+bi\|=\\sqrt\{a\^2\+b\^2\}\\\)/);
    assert.match(s, /\\left\|\\dfrac\{1\}\{z\}\\right\|=\\dfrac12/);
  }
  assert.match(q.spelDelar[2].s, /Förläng med konjugatet/);
});

test('Ma2: största gemensamma faktor, 3.2146 och oförändrade kort', () => {
  for (const [id, r] of [['1.1435', '3a(3a+2)'], ['1.1467', '5b(2a-3)'], ['1.1479', 'xy(x-y)']]) {
    assert.equal(Q(M2, id).svarFormat, 'största_faktor', id); assert.equal(Q(M2, id).rättSvar, r, id);
  }
  for (const id of ['1.1277', '1.1436', '1.1437']) assert.equal(Q(M2, id).svarFormat, 'faktoriserat', id);
  assert.equal(Q(M2, '1.1436').rättSvar, '(x-7)(x+7)');
  const s = Q(M2, '3.2146').s;
  assert.match(s, /Hela sidan: \\\(AB=AD\+DB\\\)/); assert.match(s, /2\+3=5\\\) delar/);
  assert.match(s, /Topptriangelsatsen: \\\(\\dfrac\{DE\}\{BC\}=\\dfrac\{AD\}\{AB\}\\\)/);
  assert.equal(Q(M2, '3.2146').rättSvar, 20);
  assert.equal(8 * 5 / 2, 20);
});

test('Ma1 2.600 har formeln i rubriken och en kontroll i grafen', () => {
  const q = Q(M1, '2.600');
  assert.equal(q.rättSvar, 12.5); assert.equal(0.5 * 5 ** 2, 12.5);
  assert.match(q.s, /facit-rubrik">Sätt in \\\(x=5\\\) i \\\(y=0\{,\}5x\^2\\\)/);
  assert.match(q.s, /Kontroll i grafen/);
});
