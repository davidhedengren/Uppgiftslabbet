// Kvalitetslyftet omgång 249: eleven får vattnets densitet när facit räknar med den.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const ren = x => (x || '').replace(/<svg[\s\S]*?<\/svg>/g, m => [...m.matchAll(/>([^<>]+)</g)].map(a => a[1]).join(' '))
  .replace(/<[^>]*>/g, ' ').replace(/\{,\}/g, ',').replace(/[\u00a0\u202f]|\\,/g, ' ');

test('Fy1 kapitel 6: densiteten 1 000 kg/m³ i facit står också i det eleven ser', () => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgifter.js'), 'utf8'))(w);
  const fel = [];
  let antal = 0;
  for (const q of Object.values(w).find(Array.isArray)) {
    if (q.historisk || !q.id.startsWith('6.')) continue;
    const delar = (q.spelDelar || []).length
      ? q.spelDelar.map(d => [q.id + d.etikett, `${d.t || (q.spelIntro || '') + (d.fraga || '')} ${d.kgInstruktion || ''}`, d.s])
      : [[q.id, `${q.t} ${q.kgInstruktion || ''}`, q.s]];
    for (const [id, fraga, facit] of delar) {
      if (!/1 ?000 ?\\cdot ?9,82 ?\\cdot|1 ?000 ?\\cdot ?9,82\}/.test(ren(facit))) continue;
      antal++;
      if (!/1 ?000|1,0+ ?(?:kg\/l|g\/cm|kg\/dm)|10\^|10³/.test(ren(fraga))) fel.push(id);
    }
  }
  assert.deepEqual(fel, []);
  assert.ok(antal > 20, `bara ${antal} delar kontrollerades`);
});
