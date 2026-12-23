'use strict';
// Omgång 105: ingenting "tar ut sig", och facit upprepar inte rubriken.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const BANKER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const las = (fil) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w); return Object.values(w)[0]; };
const text = (q) => JSON.stringify([q.t, q.s, q.ledtrad, q.spelIntro, q.alternativ, q.spelDelar]).replace(/<img[^>]*>/g, '');

test('faktorer förkortas bort och krafter tar ut varandra', () => {
  for (const b of BANKER) for (const q of las(b)) assert.doesNotMatch(text(q), /(?<![\p{L}])tar? ut sig(?!\p{L})/u, b + ' ' + q.id);
});
test('stycket under en rubrik är inte rubriken en gång till', () => {
  const ren = (s) => s.replace(/<[^>]+>/g, '').replace(/[.:,]/g, '').replace(/\s+/g, ' ').trim().toLowerCase();
  for (const b of BANKER) for (const q of las(b)) {
    if (q.historisk) continue;
    for (const m of String(q.s || '').matchAll(/<p class="facit-rubrik">([\s\S]*?)<\/p>\s*<p>([\s\S]*?)<\/p>/g)) {
      const r = ren(m[1]);
      if (r.split(' ').length > 3) assert.ok(!ren(m[2]).startsWith(r), b + ' ' + q.id + ': ' + r);
    }
  }
});
test('Fy1 5.639 och Ma3c 4.633 ger samma värde när man slår dem på räknaren', () => {
  const a = las('uppgifter').find((q) => q.id === '5.639').s;
  assert.match(a, /19\{,\}444\^2/);
  assert.ok(Math.abs(1500 * 19.444 ** 2 / 2000 - 283.6) < 0.06 && Math.abs(11.2 * 8.444 - 94.6) < 0.06);
  const c = las('uppgiftermato1').find((q) => q.id === '4.633').s;
  assert.match(c, /\\sin6\{,\}87\^\\circ/);
});
