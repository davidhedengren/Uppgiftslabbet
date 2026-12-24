// Kvalitetslyftet omgång 217: texten i figurerna ska gå att läsa när figuren är 343 px bred, som i mobilen.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const FILER = { fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2' };
const BREDD = 343;
// Tre figurer har inte plats för större text utan att den hamnar på en linje.
const UNDANTAG = new Set(['fy2 1.62', 'mato1 1.32', 'mato2 2.106']);

for (const [kurs, fil] of Object.entries(FILER)) {
  test(`texten i figurerna i ${kurs} blir minst 8,2 px på mobil`, () => {
    const w = {};
    new Function('window', fs.readFileSync(path.join(__dirname, '..', `${fil}.js`), 'utf8'))(w);
    const fel = [];
    for (const q of Object.values(w).find(Array.isArray)) {
      if (q.historisk || UNDANTAG.has(`${kurs} ${q.id}`)) continue;
      for (const [svg] of `${q.t || ''}${q.s || ''}`.matchAll(/<svg[\s\S]*?<\/svg>/g)) {
        const huvud = svg.slice(0, svg.indexOf('>'));
        const ruta = huvud.match(/viewBox="([^"]+)"/)?.[1].trim().split(/[\s,]+/).map(Number);
        // Skalade grupper och figurer med egen storleksregel mäts i webbläsaren, inte här.
        if (!ruta || /scale\(|matrix\(/.test(svg)) continue;
        const egen = Number(huvud.match(/\swidth="([\d.]+)"/)?.[1] || huvud.match(/max-width:\s*([\d.]+)px/)?.[1] || BREDD);
        const skala = Math.min(BREDD, egen) / ruta[2];
        for (const m of svg.matchAll(/<text\b[^>]*\sfont-size="([\d.]+)"[^>]*>([^<]*)/g)) {
          if (m[2].trim() && Number(m[1]) * skala < 8.2) fel.push(`${q.id}: ”${m[2].trim()}” ${(m[1] * skala).toFixed(1)} px`);
        }
      }
    }
    assert.deepEqual(fel, []);
  });
}
