// Omgång 180: ingen fråga i matematikbankerna låter en temperatur i grader Celsius ändras med ett visst antal procent.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
test('Procentuell ändring av en temperatur i grader Celsius förekommer inte', () => {
  for (const f of ['uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
    const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w);
    for (const q of Object.values(w).find(Array.isArray)) {
      if (q.historisk) continue;
      const t = (q.t || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ');
      assert.ok(!(/temperatur/i.test(t) && /°C/.test(t) && /\d % (?:högre|lägre)|många procent/.test(t)), `${f} ${q.id}`);
    }
  }
});
