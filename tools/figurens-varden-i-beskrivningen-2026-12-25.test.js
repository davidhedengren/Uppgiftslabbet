/* Kvalitetslyftet omgång 276: värdena i figuren står i frågan eller i figurens beskrivning, och titeln säger samma sak.
   Se figurens-varden-i-beskrivningen-2026-12-25.py och raderna i figurbeskrivningar-2-2026-12-24.txt. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter(q => !q.historisk); };
const FILER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const B = Object.fromEntries(FILER.map(f => [f, bank(f)]));
const texter = x => typeof x === 'string' ? [x] : x && typeof x === 'object' ? Object.values(x).flatMap(texter) : [];
const etikett = s => (s.slice(0, s.indexOf('>')).match(/ aria-label="([^"]*)"/) || [])[1] || '';
const ren = x => x.replace(/<[^>]+>/g, '').replace(/&#8722;|−|–/g, '-').replace(/&nbsp;|[\u00a0\u202f]/g, ' ').replace(/\{,\}/g, ',').replace(/\\[,;! ]/g, ' ').replace(/(\d) (?=\d{3})/g, '$1');

test('titeln i en figur säger samma sak som beskrivningen', () => {
  const fel = [];
  for (const f of FILER) for (const q of B[f]) for (const t of texter(q)) for (const m of t.matchAll(/<svg[\s\S]*?<\/svg>/g)) {
    const titel = m[0].match(/^<svg[^>]*>\s*<title[^>]*>([^<]*)<\/title>/);
    if (titel && etikett(m[0]) && titel[1] !== etikett(m[0])) fel.push(`${f} ${q.id}`);
  }
  assert.deepEqual([...new Set(fel)], []);
});

test('laddningar, resistanser och krafter i figuren går att läsa utan att se den', () => {
  const fel = [];
  for (const q of B.uppgifter) {
    const svg = [...q.t.matchAll(/<svg[\s\S]*?<\/svg>/g)].map(m => m[0]);
    if (!svg.length || !/^(coulomb|falt|kopplingar|kraftvektorer|moment)$/.test(q.omr)) continue;
    const text = ren(q.t.replace(/<svg[\s\S]*?<\/svg>/g, ' ')) + ' ' + svg.map(s => ren(etikett(s))).join(' ');
    const tal = new Set([...text.matchAll(/\d+(?:,\d+)?/g)].map(m => +m[0].replace(',', '.')));
    for (const s of svg) for (const m of s.matchAll(/<text[^>]*>([\s\S]*?)<\/text>/g)) {
      const v = ren(m[1]).match(/(\d+(?:,\d+)?) ?(?:nC|µC|Ω|V|N|N\/C|kg|m)$/);
      if (v && !tal.has(+v[1].replace(',', '.')) && !tal.has(+v[1].replace(',', '.') * 1000)) fel.push(`${q.id}: ${ren(m[1])}`);
    }
  }
  assert.deepEqual(fel, []);
});

test('beskrivningen nämner samma föremål som frågan, och resterna är borta', () => {
  const q = id => B.uppgifter.find(x => x.id === id);
  for (const [id, ord] of [['6.46', 'sten'], ['6.113', 'järnbit'], ['5.207', 'tvättkorg'], ['5.208', 'kälke'], ['4.851', 'pulka'], ['5.211', 'vagn']]) assert.match(etikett(q(id).t.match(/<svg[\s\S]*?<\/svg>/)[0]), new RegExp(ord), id);
  for (const x of B.uppgifter) assert.doesNotMatch(texter(x).join(' '), /från varje kloss tyngdpunkt/, x.id);
  assert.doesNotMatch(q('4.102').s, /82/);
  assert.match(q('4.475').ledtrad, /Blomkrukan/);
  assert.doesNotMatch(q('4.896').ledtrad, /tåg/);
});
