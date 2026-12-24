// Kvalitetslyftet omgång 262: vektorns namn står inte på en axel, grupperna har olika färg och enheterna är rätt skrivna.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const las = fil => {
  const window = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'))(window);
  return new Map(Object.values(window).find(Array.isArray).map(q => [q.id, q]));
};
const ma1 = las('uppgifterma1.js');

test('vektorns namn ligger inte på y-axeln', () => {
  for (const id of ['4.07', '4.163', '4.235', '4.25', '4.486', '4.487', '4.506', '4.515', '4.516']) {
    const svg = ma1.get(id).t.match(/<svg[\s\S]*?<\/svg>/)[0];
    const axel = Number(svg.match(/<text x="([\d.]+)"[^>]*>y<\/text>/)[1]) - 9;
    for (const m of svg.matchAll(/<text x="([\d.]+)" y="[\d.]+"[^>]*font-size="17"[^>]*>[a-z]<\/text>/g)) {
      assert.ok(Math.abs(Number(m[1]) - axel) > 5, `${id}: ${m[0]}`);
    }
  }
});

test('grupperna i 5.74 har tydligt olika färg', () => {
  assert.match(ma1.get('5.74').t, /#315F91/);
  assert.match(ma1.get('5.74').t, /#C8641B/);
  assert.doesNotMatch(ma1.get('5.74').t, /#3F7FB8/);
});

test('ord och enheter i figurerna', () => {
  assert.doesNotMatch(ma1.get('6.90').t, /a×b</);
  for (const fil of ['uppgifter.js', 'uppgifter2.js']) for (const q of las(fil).values()) {
    const text = JSON.stringify(q);
    assert.doesNotMatch(text, /kJ\/\(kg[ \u00a0]K\)/, q.id);
    assert.doesNotMatch(text, /[Gg]ångvägs?skillnad|gångvägarna/, q.id);
  }
});
