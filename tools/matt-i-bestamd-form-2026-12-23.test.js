'use strict';
/* Omgång 119: mått står i bestämd form före värdet ("arean 4", "radien 5"), och frågor och facit säger inte
   "det efterfrågade värdet" eller "lösa ut med avseende på". */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const BANKER = { fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2' };
const FALT = new Set(['t', 's', 'ledtrad', 'fraga', 'spelIntro', 'txt', 'kommentar']);
const UNDANTAG = { ma1: ['0.1027', '6.409', '6.410'], fy1: ['2.46', '8.935'], fy2: ['3.615', '3.633'], mato1: ['3.437'], mato2: ['1.482', '1.484', '4.577'] };
const MATT = /(?<![\p{L}\d])(?:med|har|och) (?:radie|toppradie|bas|höjd|area|volym|bredd|längd|amplitud|period|medellinje|absolutbelopp|argument|medelpunkt|summa|medelvärde|fart|effekt) (?:\\\(|\d)/u;
const texter = (o, nyckel, ut) => {
  if (typeof o === 'string') { if (FALT.has(nyckel)) ut.push(o.replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ')); }
  else if (Array.isArray(o)) o.forEach(x => texter(x, nyckel, ut));
  else if (o && typeof o === 'object') for (const k in o) texter(o[k], k, ut);
  return ut;
};
for (const kurs of Object.keys(BANKER)) {
  const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', BANKER[kurs] + '.js'), 'utf8'))(w);
  const bank = Object.values(w).find(Array.isArray);
  test(`${kurs}: mått i bestämd form och inga stela omskrivningar`, () => {
    for (const q of bank) for (const h of texter(q, '', [])) {
      if (!(UNDANTAG[kurs] || []).includes(q.id)) assert.doesNotMatch(h, MATT, q.id);
      assert.doesNotMatch(h, /efterfrågade? (?!på|är)|[Ff]rågan efterfrågar|arbete efterfrågas|lösas? ut med avseende på/, q.id);
    }
  });
}
