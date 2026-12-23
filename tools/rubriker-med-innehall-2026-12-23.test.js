// Omgång 73 och 74: facitrubriker säger vad som räknas ut och har ett kolon, inte två i rad.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const TOM = /^(Lös|Sätt in|Lägg ihop|Kvoten|Skillnad(en)?|Summera|Kombinera|Tecken|Värden|Villkor|Varför|Formeln|Värdet|Sätt ihop|Ekvationen blir|Beräkna uttrycket)$/;

for (const b of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', b + '.js'), 'utf8'))(w);
  const rubriker = [];
  for (const q of Object.values(w)[0]) for (const o of [q, ...(q.spelDelar || [])]) {
    for (const m of (o.s || '').matchAll(/<p class="facit-rubrik">([\s\S]*?)<\/p>/g)) rubriker.push([q.id, m[1].trim()]);
  }
  test(`${b}: ingen rubrik är bara ett räkneord som "Lägg ihop"`, () => {
    assert.deepEqual([...new Set(rubriker.filter(([, r]) => TOM.test(r)).map(([id, r]) => `${id}: ${r}`))], []);
  });
  test(`${b}: ingen rubrik av formen "sak: annan sak: formel"`, () => {
    const fel = rubriker.filter(([, r]) => {
      const u = r.replace(/\\\([\s\S]*?\\\)/g, 'X').replace(/\d ?: ?\d/g, '');
      // Två lagar i rad ("Hookes lag: X och jämvikt: X") är tillåtet, liksom stor bokstav efter första punkten.
      return /: (?!X)[^:]*: /.test(u) && !/: (?:[^:]*X)[^:]*(?:och|,|\() ?[^:]*: /.test(u);
    });
    assert.deepEqual([...new Set(fel.map(([id, r]) => `${id}: ${r}`))], []);
  });
  test(`${b}: Newton har stor bokstav`, () => {
    assert.deepEqual(rubriker.filter(([, r]) => /\bnewtons\b/.test(r)), []);
  });
}
