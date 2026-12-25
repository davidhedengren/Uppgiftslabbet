// Kvalitetslyftet omgång 242: det rätta alternativet är inte det enda utan motivering.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const bank = fil => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter(q => !q.historisk);
};
const MOTIV = /(?<!\p{L})eftersom(?!\p{L})/iu;
// Granskade: det rätta svaret motiveras på annat sätt ("enligt …", "men …", "genom ordet …") eller förkastar elevens slutsats.
const GRANSKADE = new Set(['uppgifter 8.23c', 'uppgifterma1 5.197', 'uppgifterma1 5.215']);

test('om alla felaktiga alternativ har en motivering har det rätta också en', () => {
  const fel = [];
  for (const fil of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
    for (const q of bank(fil)) for (const [id, alt] of [[q.id, q.alternativ], ...(q.spelDelar || []).map(d => [q.id + d.etikett, d.alternativ])]) {
      if (!alt || alt.length < 3 || GRANSKADE.has(`${fil} ${id}`)) continue;
      const ratt = alt.filter(a => a.ratt), felaktiga = alt.filter(a => !a.ratt);
      if (ratt.length && ratt.every(a => !MOTIV.test(a.txt)) && felaktiga.every(a => MOTIV.test(a.txt))) fel.push(`${fil} ${id}`);
    }
  }
  assert.deepEqual(fel, []);
});

test('rättSvar är samma text som det rätta alternativet i de ändrade korten', () => {
  const alla = { uppgifter: bank('uppgifter'), uppgiftermato1: bank('uppgiftermato1') };
  for (const [fil, id, del] of [['uppgifter', '8.54', 'd'], ['uppgiftermato1', '1.1434'], ['uppgiftermato1', '3.1287'], ['uppgifter', '4.1151']]) {
    const q = alla[fil].find(x => x.id === id);
    const o = del ? q.spelDelar.find(d => d.etikett[0] === del) : q;
    assert.equal(o['rättSvar'], o.alternativ.find(a => a.ratt).txt, `${fil} ${id}`);
  }
});
