// Kvalitetslyftet omgång 244: i Ma1:s överslag skrivs en exakt produkt eller summa av heltal med likhetstecken.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

test('heltalsräkningar som går jämnt ut har inget ungefärtecken', () => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgifterma1.js'), 'utf8'))(w);
  const n = s => Number(s.replace(/\s/g, ''));
  const fel = [];
  for (const q of Object.values(w).find(Array.isArray)) {
    if (q.historisk) continue;
    for (const x of [q.t, q.s, q.ledtrad, ...(q.alternativ || []).flatMap(a => [a.txt, a.kommentar])]) {
      const ren = (x || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/\\cdot/g, ' · ').replace(/\\approx/g, ' ≈ ').replace(/\\,/g, ' ');
      for (const m of ren.matchAll(/(?<![\d,^+\-−·] ?)(\d[\d\s]*?)\s*([·+])\s*(\d+)\s*≈\s*(\d[\d\s]*\d|\d)(?![\d,^])/g)) {
        const [a, b] = [n(m[1]), n(m[3])];
        if ((m[2] === '·' ? a * b : a + b) === n(m[4])) fel.push(`${q.id}: ${m[0]}`);
      }
    }
  }
  assert.deepEqual(fel, []);
});
