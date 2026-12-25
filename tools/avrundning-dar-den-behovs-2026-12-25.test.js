/* Kvalitetslyftet omgång 293: "Avrunda till N decimaler." utan bokstav står bara när alla delfrågor behöver avrundas. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const N = {en: 1, två: 2, tre: 3, fyra: 4, fem: 5};
const decimaler = x => { for (let d = 0; d < 6; d++) if (Math.abs(x - +x.toFixed(d)) < 1e-9 * Math.max(1, Math.abs(x))) return d; return 9; };

test('avrundningen gäller bara delfrågor med avrundade svar', () => {
  const fel = [];
  for (const f of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
    const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w);
    for (const q of Object.values(w).find(Array.isArray)) {
      const m = !q.historisk && !(q.spelDelar || []).length && (q.kgInstruktion || '').match(/^Avrunda till (en|två|tre|fyra|fem) decimal(?:er)?\.$/);
      if (!m || !Array.isArray(q.rättSvar) || !/<ol type="a"|(?:>|^)\s*a\)/.test(q.t)) continue;
      if (q.rättSvar.some(r => typeof r === 'string' || typeof r === 'number' && decimaler(r) < N[m[1]])) fel.push(`${f} ${q.id}`);
    }
  }
  assert.deepEqual(fel, []);
});
