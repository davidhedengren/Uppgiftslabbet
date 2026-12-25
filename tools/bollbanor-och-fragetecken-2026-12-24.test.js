/* Kvalitetslyftet omgång 263: figurer som visade svaret, och beskrivningar som inte berättade vad figuren visar.
   Se bollbanor-och-fragetecken-2026-12-24.py och figurbeskrivningar-2-2026-12-24.txt. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const ROT = path.join(__dirname, '..');
const FILER = {fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2'};
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(ROT, f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const B = Object.fromEntries(Object.entries(FILER).map(([k, f]) => [k, new Map(bank(f).map(q => [q.id, q]))]));
const texter = x => typeof x === 'string' ? [x] : x && typeof x === 'object' ? Object.values(x).flatMap(texter) : [];
const figurer = q => texter(q).flatMap(t => [...t.matchAll(/<svg[\s\S]*?<\/svg>/g)].map(m => m[0]));

test('Bollbanan ritas inte fram till muren eller målet', () => {
  for (const [id, x] of [['1.67', 191], ['1.72', 190], ['1.73', 270], ['1.74', 405], ['1.75', 180]]) {
    const alla = figurer(B.fy2.get(id)).flatMap(s => [...s.matchAll(/<polyline points="([^"]+)"/g)].map(m => m[1]));
    assert.ok(alla.length > 1);
    for (const p of alla) assert.ok(+p.trim().split(/\s+/).at(-1).split(',')[0] < x, id);
  }
});

test('Frågetecknet i Ma1 4.02 och 4.50 står inte vid fel sida', () => {
  for (const id of ['4.02', '4.50']) for (const s of figurer(B.ma1.get(id))) assert.doesNotMatch(s, />\?<\/text>/);
});

test('Subtraktionerna i Ma4 4.172 har parenteser', () => {
  const s = figurer(B.mato2.get('4.172'))[0];
  assert.equal([...s.matchAll(/>−\(<\/text>/g)].length, 3);
  for (const t of ['− 2x²)', '− 8x)', '− 6)']) assert.ok(s.includes(`>${t}</text>`), t);
});

test('En figurs beskrivning berättar vad figuren visar', () => {
  const fel = [];
  for (const k in B) for (const q of B[k].values()) {
    if (q.historisk) continue;
    for (const s of figurer(q.t)) {
      const a = (s.slice(0, s.indexOf('>')).match(/ aria-label="([^"]*)"/) || [])[1] || '';
      if (/korrekt|tydligt (markerad|uppradade)|tydlig (positiv|negativ|korrelation)|^(Kalkylblad|Graf till funktionen f|Enhetscirkel med en radie|Enhetscirkeln med punkten P|Triangel med given|Två kuber med givna mått|Vattenyta och angivet djup|En fjäder som dras ut)\.?$/.test(a)) fel.push(`${k} ${q.id}: ${a}`);
    }
  }
  assert.deepEqual(fel, []);
});
