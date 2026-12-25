/* Kvalitetslyftet omgång 269: viloenergin som facit räknar med står i instruktionen. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
test('Kort i Fy2 kap 6 som räknar med 938 eller 0,511 MeV anger värdet', () => {
  const window = {}, fel = [];
  new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgifter2.js'), 'utf8'))(window);
  const undantag = new Set(['6.31', '6.41', '6.349']); // viloenergin är det som söks, eller samma tal som svaret
  for (const q of Object.values(window).find(Array.isArray)) {
    if (q.historisk || !q.id.startsWith('6.') || undantag.has(q.id)) continue;
    const delar = q.spelDelar?.length ? q.spelDelar : [q];
    for (const d of delar) for (const [i, a] of [[/938/, /938/], [/0\{,\}511/, /0,511/]]) {
      if (i.test(d.s || '') && !a.test((d.kgInstruktion || '') + (d.t || '') + (d.fraga || ''))) fel.push(q.id + (d.etikett || ''));
    }
  }
  assert.deepEqual(fel, []);
});
