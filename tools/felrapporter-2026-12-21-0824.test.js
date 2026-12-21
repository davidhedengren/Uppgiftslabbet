'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

function kort(bank, id) {
  const ctx = {window: {}};
  vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifter' + bank + '.js'), 'utf8'), ctx);
  const q = ctx.window['BANK' + bank.toUpperCase()].find(q => q.id === id);
  assert.ok(q.spel && q.självrättning && !q.spelDelar);
  assert.equal(q.svarFormat, 'numeriskt');
  assert.equal(q.geogebra, false);
  assert.doesNotMatch(q.t + q.s + q.ledtrad, /<p>\s*<\/p>/);
  return JSON.parse(JSON.stringify(q));
}

test('Ma1 5.672 kräver en ökning i hela procent och utesluter gemensamma ändpunkter', () => {
  const q = kort('ma1', '5.672');
  assert.deepEqual(q.kurs, ['1a', '1b', '1c']);
  assert.match(q.t, /21 %.*nästa mätning ökar stödet.*±2 procentenheter i båda/);
  assert.match(q.t, /lägsta resultatet i hela procent.*inte får ha någon gemensam punkt/);
  const fungerar = x => x > 21 && x - 2 > 21 + 2;
  for (const x of [2, 25]) assert.equal(fungerar(x), false);
  assert.equal(q.rättSvar, Array.from({length: 101}, (_, i) => i).find(fungerar));
  assert.match(q.s, /25 %.*23–27 %.*26 %/);
  assert.deepEqual([q.tolerans, q.svarEnhet, q.traningsniva, q.miniräknare], [0, '%', 3, true]);
});

test('Ma3 1.1568 visar båda grenarna och frågar efter gränsvärdet från höger på nivå 2', () => {
  const q = kort('mato1', '1.1568');
  assert.deepEqual(q.kurs, ['1b', '1c']);
  assert.deepEqual([q.omr, q.traningsniva, q.arbetsinsats, q.niva, q.poang, q.miniräknare],
    ['deriverbarhet', 2, 2, 'E', '1/0/0', false]);
  assert.ok(q.t.includes(String.raw`\begin{cases}x^2 &amp; x\lt 3\\x+21 &amp; x\ge 3\end{cases}`));
  assert.match(q.t, /går mot 3 från höger/);
  assert.match(q.ledtrad, /3\{,\}01/);
  const f = x => x < 3 ? x*x : x + 21;
  assert.ok(Math.abs(f(3 + 1e-7) - q.rättSvar) < 1e-6);
  assert.notEqual(q.rättSvar, 3 ** 2);
  assert.equal(q.rättSvar, 3 + 21);
  assert.match(q.s, /3\+21=24.*närmar sig 24/);
});
