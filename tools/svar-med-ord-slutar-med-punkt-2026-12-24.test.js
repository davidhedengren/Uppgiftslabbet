/* Kvalitetslyftet omgång 272: svarsrader med ord slutar med punkt, och ett kort blandar inte. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const RAD = /<p class="facit-svar"><strong>Svar:<\/strong>([\s\S]*?)<\/p>/g;
const slut = (x) => /[.!?…]$/.test(x);
const ord = (x) => /[a-zåäöA-ZÅÄÖ]{3,} (?:[\s\S]*[a-zåäö]{2,})/.test(x.replace(/\\\([\s\S]*?\\\)/g, ' ').replace(/<[^>]+>/g, ' '));
for (const f of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
  test(`${f}: svar med ord har punkt`, () => {
    const window = {}, fel = [];
    new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(window);
    for (const q of Object.values(window).find(Array.isArray)) {
      if (q.historisk) continue;
      const rader = [...(q.s || '').matchAll(RAD)].map((m) => m[1].trim()).filter(Boolean);
      const utan = rader.filter((r) => !slut(r));
      if (utan.some(ord) || (utan.length && utan.length < rader.length)) fel.push(`${q.id}: ${utan[0].slice(0, 60)}`);
    }
    assert.deepEqual(fel, []);
  });
}
