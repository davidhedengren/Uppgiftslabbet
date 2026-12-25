/* Kvalitetslyftet omgång 289: uppräknade tal skrivs 4, 12, 36 med mellanrum, så att kommat inte läses som decimaltecken. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const FILER = {fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2'};
const FALT = new Set(['t', 's', 'ledtrad', 'fraga', 'spelIntro', 'txt', 'kommentar', 'kgInstruktion']);
const yta = f => { let d = 0, ut = ''; for (let i = 0; i < f.length; i++) { const c = f[i], esc = f[i - 1] === '\\'; if ('([{'.includes(c) && !esc) d++; ut += d ? '·' : c; if (')]}'.includes(c) && !esc) d--; } return ut; };

test('inga uppräknade tal står tätt med bara ett komma emellan', () => {
  const fel = [];
  for (const [k, f] of Object.entries(FILER)) {
    const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w);
    for (const q of Object.values(w).find(Array.isArray)) {
      if (q.historisk) continue;
      const ga = (o, falt) => {
        if (typeof o === 'string') {
          if (FALT.has(falt)) for (const m of o.replace(/<svg[\s\S]*?<\/svg>/g, '').matchAll(/\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]/g))
            if (/(?<![\d\\])-?\d+,(?=-?\d)/.test(yta(m[1] ?? m[2]))) fel.push(`${k} ${q.id}`);
        } else if (o && typeof o === 'object') for (const i in o) ga(o[i], Array.isArray(o) ? falt : i);
      };
      ga(q, '');
    }
  }
  assert.deepEqual([...new Set(fel)], []);
});
