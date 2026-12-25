/* Kvalitetslyftet omgång 270: 17,2 = 6,5u står före u = 17,2/6,5 när ekvationen har termer att räkna ihop. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
test('Facit i stötkorten visar den hopräknade ekvationen innan farten löses ut', () => {
  const window = {}, fel = [];
  new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgifter.js'), 'utf8'))(window);
  for (const q of Object.values(window).find(Array.isArray)) {
    if (q.historisk || q.omr !== 'kollisioner') continue;
    for (const [d, s] of [['', q.s], ...(q.spelDelar || []).map((x) => [x.etikett, x.s])]) {
      const rader = [...(s || '').matchAll(/\\\[(.*?)\\\]/g)].map((m) => m[1]);
      rader.forEach((r, i) => {
        const m = r.match(/^u=\\frac\{(-?[\d{},\\]+)\}\{([\d{},\\]+)\}(?=\\approx|=)/);
        if (m && i && /\)u$/.test(rader[i - 1])) fel.push(`${q.id}${d}: ${rader[i - 1]}`);
      });
    }
  }
  assert.deepEqual(fel, []);
});
