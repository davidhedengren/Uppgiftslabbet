'use strict';
// Kvalitetslyftet omgång 320: en fråga utan figur börjar inte med en sak som inte har presenterats.
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const FILER = ['uppgifter.js', 'uppgifter2.js', 'uppgifterma1.js', 'uppgiftermatf1.js', 'uppgiftermato1.js', 'uppgiftermato2.js'];
const las = (fil) => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter((q) => !q.historisk);
};
const SAK = /^(?:Halveringstiden|Startaktiviteten|Aktiviteten|Polspänningen|Gasmängden är \d|Trycket är|Pråmen|Bollen|Fordonet|Kulan|Lådan|Klossen|Bilen|Tåget|Cykeln|Båten|Planetens?|Pendelns?|Bilföraren|Föraren|Batteriets?|Kameran|Lampan|Klassen|Föreningen|Företaget|Butiken|Kaffets?|Vattentanken|Tanken|Himlakroppen) (?:har|är|kör|glider|rullar|massa|radie|period|laddning|temperatur|vill|säljer|minskar|mäts|ger|trycker|registrerar|bromsar)(?!\p{L})/u;

for (const fil of FILER) {
  test(`${fil}: saken presenteras först`, () => {
    const fel = [];
    for (const q of las(fil)) {
      if (/<svg|<img|<table/.test(q.t)) continue;
      const text = q.t.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
      if (SAK.test(text)) fel.push(`${q.id}: ${text.slice(0, 80)}`);
    }
    assert.deepEqual(fel, []);
  });
}

test('delfrågan använder samma ord som kortet', () => {
  const fy1 = las('uppgifter.js').find((q) => q.id === '2.12');
  assert.doesNotMatch(fy1.t + fy1.ledtrad, /pix(?:el|lar)/);
  const ma4 = las('uppgiftermato2.js').find((q) => q.id === '1.83');
  assert.match(ma4.spelDelar[1].fraga, /medelpunktsvinkeln i grader/);
});
