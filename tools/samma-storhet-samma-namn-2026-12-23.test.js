'use strict';
// Omgång 103: en storhet har ett namn i hela fysiken.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const las = (fil) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w); return Object.values(w)[0]; };
const text = (q) => JSON.stringify([q.t, q.s, q.ledtrad, q.spelIntro, q.alternativ, q.spelDelar, q.kgInstruktion]).replace(/<img[^>]*>/g, '');

test('Fy2: period, egenlängd och magnetiskt flöde', () => {
  const fel = las('uppgifter2').filter((q) => /periodtid|svängningstid|vilolängd|magnetflöde/i.test(text(q))).map((q) => q.id);
  assert.deepEqual(fel, []);
});
test('Fy1: momentarm och kraftmoment', () => {
  const fel = las('uppgifter').filter((q) => /hävarm|vridmoment/i.test(text(q))).map((q) => q.id);
  assert.deepEqual(fel, []);
});
test('rubrikerna för fjädern och pendeln är lika i alla kort', () => {
  for (const q of las('uppgifter2')) for (const [, r] of String(q.s || '').matchAll(/<p class="facit-rubrik">([^<]*T=2\\pi\\sqrt[^<]*)/g)) {
    assert.doesNotMatch(r, /\\[dt]?frac (mk|lg)/, q.id);
  }
});
