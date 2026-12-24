// Kvalitetslyftet omgång 235: fysikfrågorna frågar direkt efter tid, sträcka och höjd, och krafter uträttar arbete.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const bank = fil => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter(q => !q.historisk);
};
const BANKER = { fy1: bank('uppgifter.js'), fy2: bank('uppgifter2.js') };
const texter = q => [q.t, q.s, q.ledtrad, q.spelIntro, ...(q.spelDelar || []).flatMap(d => [d.t, d.fraga, d.s, d.ledtrad]),
  ...(q.alternativ || []).flatMap(a => [a.txt, a.kommentar])].filter(x => typeof x === 'string');

const NYA = {
  fy1: {
    '3.30': 'Hur lång tid tar det innan stenen når vattenytan?', '3.47': 'Hur långt över utkastpunkten når bollen?',
    '3.66': 'Hur länge accelererar löparen?', '3.68': 'Hur länge ökar hissens fart?', '3.74': 'Hur länge accelererar motorcykeln?',
    '3.88': 'Hur många millisekunder har pilen kontakt med strängen?', '3.149': 'Hur lång tid tar det innan planet lyfter?',
    '3.170': 'Hur högt över marken möts bollarna?', '3.210': 'När vänder vagnen?', '4.169': 'Hur högt har lasten lyfts efter 3,0 s?',
    '7.50': 'Hur mycket energi måste kylskåpet föra bort?',
  },
  fy2: { '4.49': 'Hur länge är elektronerna mellan plattorna?' },
};

test('de omskrivna frågorna står i kortet och i delkorten', () => {
  for (const [kurs, kort] of Object.entries(NYA)) for (const [id, fras] of Object.entries(kort)) {
    const q = BANKER[kurs].find(x => x.id === id);
    assert.ok(q.t.includes(fras), `${kurs} ${id}`);
    if ((q.spelDelar || []).length) assert.ok(q.spelDelar.some(d => (d.t || d.fraga).includes(fras)), `${kurs} ${id} delkort`);
  }
});

test('inga stela tidsfrågor och inga krafter som "gör" arbete', () => {
  const stel = /accelerationsfasens tid|Bestäm kontakttiden|Bestäm tiden (?:till|för|tills|när) |Hur stort arbete gör |(?:Musklerna|Tyngdkraften) gör arbete/;
  const fel = [];
  for (const [kurs, b] of Object.entries(BANKER)) for (const q of b) for (const s of texter(q)) {
    const m = s.match(stel);
    if (m) fel.push(`${kurs} ${q.id}: ${m[0]}`);
  }
  assert.deepEqual(fel, []);
});
