// Kvalitetslyftet omgång 229: ”Med hur stor kraft …?” med prepositionen först, och delfrågor med verb.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const las = (fil) => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', `${fil}.js`), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter((q) => !q.historisk);
};

for (const fil of ['uppgifter', 'uppgifter2']) {
  test(`${fil}: frågan om kraft börjar med ”Med hur stor kraft”`, () => {
    const fel = [];
    for (const q of las(fil)) {
      for (const x of [q, ...(q.spelDelar || [])]) {
        for (const t of [x.t, x.fraga, x.ledtrad]) {
          if (/Hur stor (?:medel)?kraft [^?<>]{2,120} med\?|Vilken (?:fart|frekvens) (?:lämnar|lyfts|spelar|svänger)[^?<>]* med\?/.test(t || '')) fel.push(q.id + (x.etikett || ''));
        }
      }
    }
    assert.deepEqual(fel, []);
  });
}

test('Korta delfrågor har ett verb', () => {
  const fel = [];
  for (const fil of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
    for (const q of las(fil)) {
      for (const x of [q, ...(q.spelDelar || [])]) {
        const t = String(x.t || '').replace(/<[^>]+>/g, ' ');
        if (/(?:[.!?] |^\s*|\) ?)(?:Hur många \p{L}+|Vilket atomnummer|Vilket masstal|Vilket problem finns|Vilken felkälla finns)\?/u.test(t)) fel.push(`${fil} ${q.id}${x.etikett || ''}`);
      }
    }
  }
  assert.deepEqual(fel, []);
});

test('Ma4 1.492 frågar efter årets kortaste dag', () => {
  assert.match(las('uppgiftermato2').find((q) => q.id === '1.492').t, /Vid vilket dagnummer är dagen kortast enligt modellen\?/);
});
