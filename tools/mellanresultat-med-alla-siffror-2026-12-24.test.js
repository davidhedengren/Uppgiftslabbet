// Kvalitetslyftet omgång 226: visar ett steg ≈15,5 räknar nästa steg inte plötsligt med 15,47.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const FIL = { fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2' };
// 4.535 och 3.338 avrundar i texten, 8.461 räknar med tabellvärden, 4.684 ger 1,620 i delfrågan, 9.46, 0.727 och 7.784 jämför avrundningar.
const UNDANTAG = new Set(['fy1 4.535', 'fy1 4.684', 'fy1 8.461', 'fy1 9.46', 'ma1 0.727', 'ma1 7.784', 'matf1 3.338']);
const rensa = (h) => String(h || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\{,\}/g, ',').replace(/\\,|\\ |[\u00a0\u202f]/g, ' ')
  .replace(/\\[a-zA-Z]+/g, ' ').replace(/10\^\{?-?\d+\}?/g, ' ');
const tal = (h) => [...rensa(h).matchAll(/(?<![\w,₀-₉])(\d{1,3}(?: \d{3})+|\d+)(,\d+)?(?![₀-₉])/g)].map((m) => m[1].replace(/ /g, '') + (m[2] || ''));
const siffror = (x) => x.replace(',', '').replace(/^0+/, '');
const varde = (x) => +x.replace(',', '.');

for (const [kurs, fil] of Object.entries(FIL)) {
  test(`${kurs}: stegen visar de siffror som används`, () => {
    const w = {};
    new Function('window', fs.readFileSync(path.join(__dirname, '..', `${fil}.js`), 'utf8'))(w);
    const fel = [];
    for (const q of Object.values(w).find(Array.isArray)) {
      if (q.historisk || UNDANTAG.has(`${kurs} ${q.id}`)) continue;
      const sedda = new Set(tal(q.t).map(siffror));
      const resultat = [];
      for (const m of String(q.s || '').matchAll(/\\\[([\s\S]*?)\\\]|<p[^>]*>([\s\S]*?)<\/p>/g)) {
        if (m[1] === undefined) { for (const x of tal(m[2])) sedda.add(siffror(x)); continue; }
        for (const rad of m[1].split(/\\\\/)) {
          const led = rad.split(/=|\\approx/);
          led.forEach((del, i) => {
            const T = tal(del);
            for (const y of T) {
              const a = siffror(y);
              if (sedda.has(a) || a.length < 3 || i === led.length - 1) continue;
              const h = resultat.find((x) => {
                const b = siffror(x);
                return b.length >= 2 && a.length > b.length && a.length - b.length <= 3
                  && String(Math.round(+`${a.slice(0, b.length)}.${a.slice(b.length)}`)) === b && Math.abs(varde(y) / varde(x) - 1) < 0.03;
              });
              if (h) fel.push(`${q.id}: ${h} visas, ${y} används`);
            }
            T.forEach((y) => sedda.add(siffror(y)));
            if (i > 0 && i === led.length - 1 && /approx/.test(rad)) resultat.push(...T);
          });
        }
      }
    }
    assert.deepEqual(fel, []);
  });
}
