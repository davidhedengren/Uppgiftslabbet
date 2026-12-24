// Kvalitetslyftet omgång 260: formler i figurerna har mellanslag runt + och −, och kartorna visar vägens längd som text.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const bank = fil => {
  const window = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'))(window);
  return Object.values(window).find(Array.isArray).filter(q => !q.historisk);
};

test('formler i matematikfigurerna skrivs med mellanslag', () => {
  for (const fil of ['uppgifterma1.js', 'uppgiftermatf1.js', 'uppgiftermato1.js', 'uppgiftermato2.js']) {
    for (const q of bank(fil)) for (const [svg] of JSON.stringify(q).matchAll(/<svg[\s\S]*?<\/svg>/g)) {
      for (const [, text] of svg.matchAll(/<text\b[^>]*>([^<]*)</g)) assert.doesNotMatch(text, /[a-z²³)][+−]\d|\d[a-z][+−]|=.*\w[+−]\w/, `${fil} ${q.id}: ${text}`);
    }
  }
});

test('en krökt väg har ingen rak måttpil', () => {
  const ma1 = bank('uppgifterma1.js');
  for (const id of ['7.11', '7.97', '7.98', '7.202']) {
    const t = ma1.find(q => q.id === id).t;
    assert.doesNotMatch(t, /<line x1="60" y1="225"|verkligen/, id);
    assert.match(t, /längd på kartan: \d,\d cm/, id);
  }
});

test('ledtråden och facit följer diagramtypen', () => {
  for (const q of bank('uppgifterma1.js')) {
    const aria = (q.t.match(/aria-label="([^"]*)/) || [])[1] || '';
    if (/^Linjediagram/.test(aria)) assert.doesNotMatch(`${q.ledtrad} ${q.s}`, /stapel|staplar/i, q.id);
  }
});
