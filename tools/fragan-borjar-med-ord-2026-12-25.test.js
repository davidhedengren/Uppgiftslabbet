/* Kvalitetslyftet omgång 290: frågan säger vad symbolen står för innan den används, och fristående formler har inga små bråk. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const FILER = {fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2'};
const B = Object.fromEntries(Object.entries(FILER).map(([k, f]) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return [k, Object.values(w).find(Array.isArray).filter(q => !q.historisk)]; }));
// En del av ett tal ("\(\dfrac58\) av ett tal är 45") och en värdetabell får stå först.
const start = h => /^\\\((?!\d|\\d?frac\d|\\d?frac\{\d)/.test((h || '').replace(/<table[\s\S]*/, '').replace(/<[^>]+>/g, '').trim());

test('ingen fråga börjar med en lös symbol', () => {
  const fel = [];
  for (const [k, bank] of Object.entries(B)) for (const q of bank) {
    if (start(q.t)) fel.push(`${k} ${q.id}`);
    for (const d of q.spelDelar || []) if (start(d.t || q.spelIntro)) fel.push(`${k} ${q.id}${d.etikett}`);
  }
  assert.deepEqual(fel, []);
});

test('bråk i fristående formler skrivs inte med \\tfrac', () => {
  const fel = [];
  for (const [k, bank] of Object.entries(B)) for (const q of bank) {
    const s = JSON.stringify([q.t, q.s, q.ledtrad, q.spelIntro, q.spelDelar, q.alternativ]).replace(/\\\\/g, '\\');
    for (const m of s.matchAll(/\\\[([\s\S]*?)\\\]/g)) {
      // exponenter, index och nästlade bråk får vara små
      let d = 0;
      for (const t of m[1].match(/\\[a-zA-Z]+|\\.|[{}]|[^\\{}]+/g) || []) { if (t === '{') d++; else if (t === '}') d--; else if (t === '\\tfrac' && d === 0) fel.push(`${k} ${q.id}`); }
    }
  }
  assert.deepEqual([...new Set(fel)], []);
});
