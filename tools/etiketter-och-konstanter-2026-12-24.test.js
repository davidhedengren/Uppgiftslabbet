// Kvalitetslyftet omgång 216: samma konstanter i hela kortet och etiketter som inte ligger över kurvor eller föremål.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

function bank(fil) {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'))(w);
  return new Map(Object.values(w).find(Array.isArray).map((q) => [q.id, q]));
}
const fy1 = bank('uppgifter.js');
const fy2 = bank('uppgifter2.js');
const matf1 = bank('uppgiftermatf1.js');
const ma3c = bank('uppgiftermato1.js');
const ma4 = bank('uppgiftermato2.js');
const svg = (q, falt = 't', n = 0) => [...q[falt].matchAll(/<svg[\s\S]*?<\/svg>/g)][n][0];
const plats = (s, text) => {
  const m = [...s.matchAll(/<text\b([^>]*)>([^<]*)/g)].filter((x) => x[2].trim() === text).at(-1);
  assert.ok(m, text);
  return ['x', 'y'].map((a) => Number(m[1].match(new RegExp(`(?:^|\\s)${a}="([-\\d.]+)"`))[1]));
};

test('elementarladdningen skrivs med samma antal siffror i hela kortet', () => {
  for (const id of ['9.819', '9.823']) {
    const facit = fy1.get(id).s;
    assert.match(facit, /1\{?,\}?602/, id);
    assert.doesNotMatch(facit, /1\{?,\}?60(?!2)\s*(?:\\cdot|·)/, id);
  }
});

test('absoluta nollpunkten är −273,15 °C i Fy2 4.456', () => {
  assert.match(fy2.get('4.456').s, /273\{?,\}?15/);
});

test('vinkelbågen i Fy2 1.29 flyttas med resten av figuren', () => {
  const s = svg(fy2.get('1.29'));
  assert.ok(s.indexOf('vinkelbåge') < s.lastIndexOf('</g>'));
  assert.equal((s.match(/<g[ >]/g) || []).length, (s.match(/<\/g>/g) || []).length);
});

test('enhetscirklarna i Ma3c 4.411, 4.415 och 4.423 har en vinkelbåge', () => {
  for (const id of ['4.411', '4.415', '4.423']) assert.match(svg(ma3c.get(id)), /<path d="M (?:[-\d.]+ [-\d.]+(?: L )?){20,}"/, id);
});

test('etiketterna står fria från kurvor, föremål och axlar', () => {
  const vantat = [
    [svg(matf1.get('3.10')), '6,0 m/s', [331, 185]],
    [svg(ma3c.get('1.176')), 'V', [140, 140]],
    [svg(ma3c.get('2.39')), 't', [340, 56]],
    [svg(ma3c.get('3.253')), 'y', [199, 30]],
    [svg(ma3c.get('1.244'), 's'), 'x ≈ −1,861', [87, 124]],
    [svg(ma3c.get('1.255'), 's'), 'y = −1', [85.7, 168]],
    [svg(ma4.get('1.04')), '120°', [143, 103]],
    [svg(ma4.get('3.10')), 'tid (min)', [415, 212]],
    [svg(ma4.get('3.218')), 'y = x² − 1', [265, 87.7]],
    [svg(ma4.get('4.664')), 'klockan', [392, 198]],
  ];
  for (const [s, text, vid] of vantat) assert.deepEqual(plats(s, text), vid, text);
});
