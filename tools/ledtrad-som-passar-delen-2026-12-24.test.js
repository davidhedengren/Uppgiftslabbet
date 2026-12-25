// Kvalitetslyftet omgång 247: ledtråden passar den del som eleven ser.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const bank = fil => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter(q => !q.historisk);
};
const ren = x => (x || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]*>/g, ' ');

test('Ma4: ledtråden frågar inte efter kvadrant när vinkeln ligger på en axel', () => {
  const fel = [];
  for (const q of bank('uppgiftermato2')) for (const d of q.spelDelar || []) {
    const fraga = ren(d.t || d.fraga);
    const vinkel = fraga.match(/\\(?:sin|cos|tan)\s*\(?(-?\d+)\^\\circ/);
    if (!vinkel || Number(vinkel[1]) % 90 !== 0 || (fraga.match(/\^\\circ/g) || []).length > 1) continue;
    if (/kvadrant/.test(ren(d.ledtrad || q.ledtrad))) fel.push(q.id + d.etikett);
  }
  assert.deepEqual(fel, []);
});

test('Ma1 4.581: facit hänvisar inte till en variabel a som inte finns i uppgiften', () => {
  const q = bank('uppgifterma1').find(x => x.id === '4.581');
  assert.doesNotMatch(ren(q.s), /Jämför med \\\(a\\\)/);
  assert.match(ren(q.s), /Roten ur 25 är 5, inte 7/);
});
