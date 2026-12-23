// Omgång 144: vanligare ord än ”siffervärde” och ”tillryggalagd”.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
test('Inga siffervärden eller tillryggalagda sträckor i elevtexterna', () => {
  const fel = [];
  for (const f of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
    const w = {};
    new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w);
    for (const q of Object.values(w).find(Array.isArray)) {
      if (q.historisk) continue;
      const falt = [q.t, q.s, q.ledtrad, q.spelIntro, ...(q.alternativ || []).flatMap((a) => [a.txt, a.kommentar]), ...(q.spelDelar || []).flatMap((d) => [d.t, d.fraga, d.s, d.ledtrad])];
      if (falt.some((x) => /siffervärde|tillryggal/i.test(x || ''))) fel.push(`${f} ${q.id}`);
    }
  }
  assert.deepEqual(fel, []);
});
