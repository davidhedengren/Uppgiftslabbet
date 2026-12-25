'use strict';
// Kvalitetslyftet omgång 314: idrottskorten håller sig inom verkliga rekord och friktionstal.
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
const kort = (bank, id) => bank.find((q) => q.id === id);
const text = (q) => q.t.replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ');

test('sprintern på 19,8 s och 10,5 m/s har inget angivet kön', () => {
  for (const q of [kort(FY1, '3.128'), kort(MA3C, '1.1641')]) {
    assert.doesNotMatch(text(q) + q.s, /(?<!\p{L})(hon|hennes)(?!\p{L})/iu, q.id);
  }
});

test('glidande skidor har friktionstal högst 0,2', () => {
  let antal = 0;
  for (const q of FY1) {
    const t = text(q);
    const m = t.match(/friktionstal\S*[^.]*?0,(\d+)/i);
    if (!m || !/skidåkare|skidorna/i.test(t) || /bromsar|plogar|på tvären|ramlar/.test(t)) continue;
    antal++;
    assert.ok(Number(`0.${m[1]}`) <= 0.2, `${q.id}: 0,${m[1]}`);
  }
  assert.ok(antal >= 6, String(antal));
  assert.match(text(kort(FY1, '4.442')), /skidorna på tvären/);
  assert.match(text(kort(FY1, '4.578')), /plogar med konstant fart/);
});

test('Ma3c 3.331 handlar om cyklister överallt', () => {
  const q = kort(MA3C, '3.331');
  assert.doesNotMatch(q.t + q.s + q.ledtrad + q.svarEtiketter, /löpar|sprung/);
  assert.deepEqual(q.svarEtiketter, ['cyklist 1', 'cyklist 2']);
});
