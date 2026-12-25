// Omgång 341: inversa funktioner skrivs sin⁻¹(…), cos⁻¹(…) och tan⁻¹(…) i alla banker, som på räknaren.
const test = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), path = require('path');
for (const f of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'])
  test(f + ': inversa funktioner har ett skrivsätt', () => {
    const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w);
    for (const q of Object.values(w).find(Array.isArray)) {
      const text = [q.t, q.s, q.ledtrad, q.kgInstruktion, ...(q.spelDelar || []).flatMap(d => [d.t, d.s, d.ledtrad, d.kgInstruktion])].join(' ');
      assert.doesNotMatch(text, /arc(sin|cos|tan)/, q.id);
      assert.doesNotMatch(text, /(sin|cos|tan)\^\{-1\}\s*(\d|\\[dt]?frac)/, q.id);
    }
  });
