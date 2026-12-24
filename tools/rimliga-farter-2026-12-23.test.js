// Omgång 168: farten passar föremålet i Fy1.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgifter.js'), 'utf8'))(w);
const ren = (x) => (x || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<img[^>]*>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/[\s\u00a0]+/g, ' ');
const TAK = [['curlingsten', 6], ['pulka', 15], ['kälke', 15], ['sparkcykel', 8]];
test('Curlingsten, pulka, kälke och sparkcykel har rimliga farter', () => {
  const fel = [];
  for (const q of w.BANK) {
    if (q.historisk) continue;
    for (const mening of ren(q.t).split(/(?<=[.?])\s+(?=\p{Lu})/u)) for (const [ord, tak] of TAK) {
      if (!new RegExp(`(?<!\\p{L})${ord}`, 'iu').test(mening)) continue;
      for (const m of mening.matchAll(/(\d+(?:,\d+)?) (m\/s|km\/h)(?!²)/g)) {
        const v = parseFloat(m[1].replace(',', '.')) / (m[2] === 'km/h' ? 3.6 : 1);
        if (v > tak) fel.push(`${q.id}: ${ord} ${m[0]}`);
      }
    }
  }
  assert.deepEqual(fel, []);
});
