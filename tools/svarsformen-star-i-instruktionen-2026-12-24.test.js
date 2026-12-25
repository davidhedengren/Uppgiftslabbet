// Kvalitetslyftet omgång 248: hur svaret skrivs står i instruktionen, inte i frågan.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

test('Frågan säger inte hur svaret skrivs i svarsrutan eller hur många decimaler det ska ha inom parentes', () => {
  const fel = [];
  for (const fil of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
    const w = {};
    new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w);
    for (const q of Object.values(w).find(Array.isArray)) {
      if (q.historisk) continue;
      const text = [q.t, q.spelIntro, ...(q.spelDelar || []).flatMap(d => [d.t, d.fraga])].join(' ')
        .replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]*>/g, ' ');
      if (/svarsrutan|sqrt\(|\([^()]*(?:en|två|tre|fyra) decimal(?:er)?\)/.test(text)) fel.push(`${fil} ${q.id}`);
    }
  }
  assert.deepEqual(fel, []);
});
