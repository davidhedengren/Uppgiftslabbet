/* Kvalitetslyftet omgång 280: den som inte ser diagrammet får samma avläsningar som den som ser det.
   Raderna står i figurbeskrivningar-2-2026-12-24.txt. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter(q => !q.historisk); };
const B = Object.fromEntries(['uppgifter', 'uppgifterma1', 'uppgiftermato1', 'uppgiftermato2'].map(f => [f, bank(f)]));
const svgar = t => [...t.matchAll(/<svg[\s\S]*?<\/svg>/g)].map(m => m[0]);
const etikett = s => (s.slice(0, s.indexOf('>')).match(/ aria-label="([^"]*)"/) || [])[1] || '';
const TOM = /^(Vektorerna ritade|Grafen till funktionen med punkten där tangenten|Massa och volym med spridda|Koordinatsystem med graf|Rät linje|Två (parallella )?räta linjer|Hastighet som funktion av tid|Komplexa talplanet med numrerade axlar där)[^0-9]*$/;

test('inget diagram har bara en allmän beskrivning', () => {
  const fel = [];
  for (const f in B) for (const q of B[f]) for (const s of svgar(q.t)) if (TOM.test(etikett(s))) fel.push(`${f} ${q.id}: ${etikett(s)}`);
  assert.deepEqual(fel, []);
});

test('vektorerna i beskrivningen är de som frågan anger', () => {
  let antal = 0;
  for (const q of B.uppgifterma1) for (const s of svgar(q.t)) {
    if (!/ritade? från origo\.$/.test(etikett(s))) continue;
    const fraga = q.t.replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/\\,/g, '');
    for (const m of etikett(s).matchAll(/([a-z]) = \(([−\d]+), ([−\d]+)\)/g)) {
      const x = fraga.match(new RegExp(`\\\\vec ${m[1]}=\\((-?\\d+),\\s*(-?\\d+)\\)`));
      assert.ok(x, `${q.id} ${m[0]}`);
      assert.deepEqual([x[1], x[2]], [m[2].replace('−', '-'), m[3].replace('−', '-')], q.id);
      antal++;
    }
  }
  assert.ok(antal > 60, `bara ${antal} vektorer`);
});

test('beskrivningen läser inte ut skärningspunkten som eleven ska bestämma', () => {
  for (const [id, punkt] of [['2.464', '(2, 3)'], ['2.465', '(2, 1)'], ['2.466', '(−2, 1)'], ['2.467', '(−1, 3)'], ['2.468', '(2, 6)'], ['2.458', '(3, 5)'], ['2.469', '(3, 0)']])
    assert.ok(!etikett(svgar(B.uppgifterma1.find(q => q.id === id).t)[0]).includes(punkt), id);
});

test('figuren i Ma3c 2.402 markerar inte tangeringspunkten', () => {
  const q = B.uppgiftermato1.find(q => q.id === '2.402');
  assert.doesNotMatch(svgar(q.t)[0], /<circle|>P</);
});
