/* Kvalitetslyftet omgång 281: frågor med verb, punkter med decimaltal skrivs med semikolon.
   Se direkta-fragor-och-punkter-2026-12-25.py. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter(q => !q.historisk); };
const FILER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const B = Object.fromEntries(FILER.map(f => [f, bank(f)]));
const falt = (v, k = '') => typeof v === 'string' ? [[k, v]] : v && typeof v === 'object' ? Object.entries(v).flatMap(([n, x]) => falt(x, Array.isArray(v) ? k : n)) : [];

test('en punkt med decimaltal har semikolon mellan koordinaterna', () => {
  const fel = [];
  for (const f of FILER) for (const q of B[f]) for (const [k, v] of falt(q)) {
    if (/^(typ|familj)/.test(k)) continue;
    const t = v.replace(/<img[^>]*>|<path[^>]*>/g, '').replace(/ (?:points|d|transform|viewBox)="[^"]*"/g, '').replace(/\\,/g, ' ');
    for (const m of t.matchAll(/\([-−]?\d+(?:,\d+|\{,\}\d+)?,\s?[-−]?\d+(?:,\d+|\{,\}\d+)?\)/g))
      if (/\d,\d+,\s?[-−]?\d|\d,\s?[-−]?\d+,\d|\{,\}/.test(m[0])) fel.push(`${f} ${q.id} ${m[0]}`);
  }
  assert.deepEqual(fel, []);
});

test('Fy1 frågar hur lång tid det tar att öka farten', () => {
  const fel = B.uppgifter.filter(q => falt(q).some(([k, v]) => /^(t|fraga)$/.test(k) && /tar (?:en|\p{L}+s) fartökning|tar accelerationen\?/u.test(v))).map(q => q.id);
  assert.deepEqual(fel, []);
});

test('lådprincipens sista steg förklarar varför en till räcker', () => {
  const kort = B.uppgiftermatf1.filter(q => /Nu är alla lådor fulla, så nästa räcker/.test(q.s));
  assert.equal(kort.length, 18);
  for (const q of B.uppgiftermatf1) assert.doesNotMatch(q.s || '', /En till än i det värsta fallet/, q.id);
});
