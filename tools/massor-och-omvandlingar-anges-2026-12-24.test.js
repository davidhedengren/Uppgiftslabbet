// Kvalitetslyftet omgång 250: eleven får de massor och omvandlingstal som facit räknar med.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const ren = x => (x || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]*>/g, ' ').replace(/\{,\}/g, ',').replace(/\s+/g, ' ');
const delar = fil => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter(q => !q.historisk).flatMap(q => (q.spelDelar || []).length
    ? q.spelDelar.map(d => [q.id + d.etikett, `${ren(d.t || (q.spelIntro || '') + ' ' + (d.fraga || ''))} ${d.kgInstruktion || ''}`, ren(d.s)])
    : [[q.id, `${ren(q.t)} ${q.kgInstruktion || ''}`, ren(q.s)]]);
};

test('Fy1: massorna för väteatom, proton, neutron och elektron står i det eleven ser', () => {
  const fel = [];
  let antal = 0;
  for (const [id, fraga, facit] of delar('uppgifter')) {
    for (const tal of ['1,0078', '1,00727', '1,0086', '0,000549']) {
      if (!facit.includes(tal)) continue;
      antal++;
      if (!fraga.includes(tal)) fel.push(`${id} ${tal}`);
    }
    if (/3,7 ?\\cdot ?10\^\{10\}/.test(facit) && /Ci\b/.test(fraga) && !fraga.includes('3,7·10¹⁰ Bq')) fel.push(`${id} Ci`);
  }
  assert.deepEqual(fel, []);
  assert.ok(antal > 60, `bara ${antal} värden kontrollerades`);
});

test('Fy2: 1 pc i ljusår anges när facit räknar med det', () => {
  const fel = delar('uppgifter2')
    .filter(([id, fraga, facit]) => id.startsWith('5.') && /3,26(?:16)?(?=~?\\text\{ljusår\}|\\?\)? ljusår)/.test(facit) && !/3,26/.test(fraga));
  assert.deepEqual(fel.map(x => x[0]), []);
});
