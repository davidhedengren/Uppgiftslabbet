// Kvalitetslyftet omgång 223: uträkningen står på egen rad i facit, inte inne i en mening.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const FILER = { fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2' };
const kort = Object.entries(FILER).flatMap(([kurs, fil]) => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', `${fil}.js`), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter((q) => !q.historisk).map((q) => [kurs, q]);
});
const steg = (s) => [...String(s || '').matchAll(/<li><p class="facit-rubrik">((?:(?!<\/p>).)*)<\/p>((?:(?!<\/li>)[\s\S])*)<\/li>/g)].map((m) => [m[1], m[2]]);

test('stegen i listan har en uppställd beräkning och förklaringen slutar med punkt eller kolon', () => {
  let kurs;
  for (const rad of fs.readFileSync(path.join(__dirname, 'utrakningen-pa-egen-rad-2026-12-24.txt'), 'utf8').split(/\r?\n/)) {
    if (rad.startsWith('# ')) kurs = rad.slice(2);
    else if (rad) {
      const [id, rubrik] = rad.split(' | ');
      const q = kort.find(([k, x]) => k === kurs && x.id === id)[1];
      const traff = steg(q.s).filter(([r]) => r.startsWith(rubrik));
      assert.ok(traff.length, `${kurs} ${id}: ${rubrik}`);
      for (const [, kropp] of traff) {
        assert.match(kropp, /<div class="facit-matte">\\\[/, `${kurs} ${id}`);
        for (const p of kropp.matchAll(/<p>([\s\S]*?)<\/p>/g)) assert.match(p[1], /[.:]$/, `${kurs} ${id}: ${p[1]}`);
      }
    }
  }
});

test('”Insättning ger” följs av en uträkning', () => {
  const fel = [];
  for (const [kurs, q] of kort) {
    for (const [, kropp] of steg(q.s)) {
      if (/Insättning ger (?!\\\(\\[dt]?frac\{?0)/.test(kropp) && !/facit-matte|=/.test(kropp)) fel.push(`${kurs} ${q.id}`);
    }
  }
  assert.deepEqual(fel, []);
});
