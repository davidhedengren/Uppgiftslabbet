// Kvalitetslyftet omgång 239: "= X ≈ Y" i facit är rätt avrundat från de siffror som visas.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const bank = fil => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter(q => !q.historisk);
};
const FILER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const TAL = String.raw`-?\d[\d\\,]*(?:\{,\}\d+)?(?:\\cdot10\^\{?-?\d+\}?)?`;
const tal = s => {
  const m = s.replace(/\\,/g, '').replace('{,}', '.').match(/^(-?\d+(?:\.\d+)?)(?:\\cdot10\^\{?(-?\d+)\}?)?$/);
  return m && { varde: Number(m[1]) * 10 ** Number(m[2] || 0), steg: 10 ** (Number(m[2] || 0) - (m[1].split('.')[1] || '').length), siffror: m[1].length };
};

test('visade tal avrundas rätt', () => {
  const fel = [];
  let antal = 0;
  for (const fil of FILER) for (const q of bank(fil + '.js')) for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s)]) {
    for (const m of (s || '').matchAll(new RegExp(String.raw`=\s*(${TAL})(?:\\ ?\\(?:mathrm|text)\{[^}]*\})?\\approx\s*(${TAL})(\s*(?:\\[, ])*\\%)?`, 'g'))) {
      const a = tal(m[1]), b = tal(m[2]);
      if (!a || !b) continue;
      const x = m[3] ? a.varde * 100 : a.varde;
      if (Math.abs(b.varde / x - 1) > 0.2 || m[1].startsWith('-1{,}602')) continue;
      antal++;
      const avvikelse = Math.abs(b.varde) - Math.abs(x);
      if (Math.abs(avvikelse) > 0.5 * b.steg * (1 + 1e-6) || (a.siffror > b.siffror && Math.abs(avvikelse + 0.5 * b.steg) < 1e-9 * Math.abs(x))) fel.push(`${fil} ${q.id}: ${m[0]}`);
    }
  }
  assert.ok(antal > 40, String(antal));
  assert.deepEqual([...new Set(fel)], []);
});

test('Ma3c 2.784 ger samma svar med avrundat a', () => {
  const q = bank('uppgiftermato1.js').find(x => x.id === '2.784');
  assert.match(q.t, /450e\^\{0\{,\}11t\}/);
  assert.deepEqual(q.rättSvar, [1.1163, 11.6, 76.9]);
  assert.equal(Math.round(Math.exp(0.11) * 1e4) / 1e4, 1.1163);
  assert.equal(Math.round((1.1163 - 1) * 1000) / 10, 11.6);
  assert.equal(Math.round((Math.exp(0.11) - 1) * 1000) / 10, 11.6);
  assert.equal(Math.round(450 * 0.11 * Math.exp(0.44) * 10) / 10, 76.9);
});

test('u är inte både fart och massenhet', () => {
  for (const id of ['5.428', '5.429']) {
    const q = bank('uppgifter.js').find(x => x.id === id);
    assert.match(q.s, /atommassenheter/);
    assert.doesNotMatch(q.s, /\\\(u\\\)|0u[=\\+]/, id);
  }
});

test('svarsraderna säger vad talet är', () => {
  const rader = (fil, id) => [...bank(fil).find(x => x.id === id).s.matchAll(/<p class="facit-svar"><strong>Svar:<\/strong> (.*?)<\/p>/g)].map(m => m[1]);
  assert.deepEqual(rader('uppgifterma1.js', '7.779'), ['23 kartonger']);
  assert.deepEqual(rader('uppgiftermatf1.js', '1.167').slice(1), ['44 element.', '32 element.']);
  assert.deepEqual(rader('uppgiftermatf1.js', '1.172'), ['734 tal.', '266 tal.']);
  assert.deepEqual(rader('uppgiftermato1.js', '1.920'), ['1,5 gånger så mycket.']);
  assert.deepEqual(rader('uppgiftermato1.js', '1.931'), ['Minst 2 gånger.']);
  assert.deepEqual(rader('uppgiftermato1.js', '3.734'), ['Den minsta ökningen är cirka 1,467 kg/år och den största är 6,51 kg/år.']);
});
