// Ett delkort som räknar med ett tabellvärde ska också visa det (kgInstruktion på hela kortet syns inte på delkorten).
const { test } = require('node:test');
const assert = require('node:assert');
const fs = require('node:fs');
const path = require('node:path');

const las = (fil) => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'))(w);
  return Object.values(w).find(Array.isArray);
};
const ren = (s) => String(s || '')
  .replace(/<svg[\s\S]*?<\/svg>/g, (m) => ' ' + [...m.matchAll(/<text[^>]*>(.*?)<\/text>/g)].map((x) => x[1]).join(' ') + ' ')
  .replace(/<[^>]+>/g, ' ').replace(/\{,\}/g, ',').replace(/\\[,; ]|&nbsp;|[\u00a0\u2009\u202f]/g, '').replace(/(\d) (?=\d{3})/g, '$1');

for (const fil of ['uppgifter.js', 'uppgifter2.js']) {
  const bank = las(fil);
  test(`${fil}: delkorten visar de tabellvärden de räknar med`, () => {
    const fel = [];
    for (const q of bank) {
      if (!q.kgInstruktion || !(q.spelDelar || []).length) continue;
      const tal = [...ren(q.kgInstruktion).matchAll(/\d+(?:,\d+)?/g)].map((m) => m[0]).filter((x) => x.length > 1 && x !== '10');
      for (const d of q.spelDelar) {
        const syns = ren(q.spelIntro) + ren(d.t) + ren(d.fraga) + ren(d.kgInstruktion);
        const s = ren(d.s || q.s);
        for (const x of tal) if (s.includes(x) && !syns.includes(x)) fel.push(`${q.id}${d.etikett}: ${x}`);
      }
    }
    assert.deepStrictEqual(fel, []);
  });
}

test('ljudkorten i Fysik 2 anger ljudhastigheten som facit räknar med', () => {
  const fel = [];
  for (const q of las('uppgifter2.js')) {
    if (!['ljud_horsel', 'ljudvagor', 'interferens'].includes(q.omr)) continue;
    for (const d of (q.spelDelar || []).length ? q.spelDelar : [q]) {
      const s = ren(d.s || q.s);
      if (!/\\d?frac\{(\d+\\cdot)?340\}|=340\\cdot/.test(s)) continue;
      const t = ren(d.t || (q.spelIntro || q.t) + ' ' + (d.fraga || '')) + ren(d.kgInstruktion);
      if (!/340|331/.test(t)) fel.push(q.id + (d.etikett || ''));
    }
  }
  assert.deepStrictEqual(fel, []);
});
