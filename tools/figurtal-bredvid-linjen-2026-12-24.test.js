// Kvalitetslyftet omgång 261: siffror som en graf gick igenom ligger bredvid linjen eller har en vit kant.
const test = require('node:test');
const assert = require('node:assert/strict');
const crypto = require('node:crypto');
const fs = require('node:fs');
const path = require('node:path');

const FIL = { fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2' };
const nyckel = svg => crypto.createHash('md5').update(svg.replace(/ aria-label="[^"]*"/g, '').replaceAll(' role="img"', '')).digest('hex').slice(0, 10);
const rader = fs.readFileSync(__filename.replace('.test.js', '.txt'), 'utf8').trim().split(/\r?\n/)
  .map(r => r.match(/^(\S+) (\S+) (\w{10}) (\d+) (\S+) (\S+) \| (.*)$/).slice(1));

test('figurerna i listan har de nya lägena', () => {
  assert.ok(rader.length > 500);
  for (const [kurs, fil] of Object.entries(FIL)) {
    const window = {};
    new Function('window', fs.readFileSync(path.join(__dirname, '..', `${fil}.js`), 'utf8'))(window);
    const kort = new Map(Object.values(window).find(Array.isArray).map(q => [q.id, JSON.stringify(q).replaceAll('\\"', '"')]));
    for (const [k, id, gammal, , x, y, text] of rader) {
      if (k !== kurs) continue;
      const figurer = kort.get(id).match(/<svg[\s\S]*?<\/svg>/g);
      assert.ok(!figurer.some(svg => nyckel(svg) === gammal), `${kurs} ${id}: gammal figur`);
      const etiketter = figurer.flatMap(svg => [...svg.matchAll(/<text\b([^>]*)>([\s\S]*?)<\/text>/g)]).filter(m => m[2].replace(/<[^>]*>/g, '').trim().startsWith(text));
      assert.ok(etiketter.some(m => (x === 'vit' ? m[1].includes('paint-order') : m[1].includes(` x="${x}"`) && m[1].includes(` y="${y}"`))), `${kurs} ${id}: ${text}`);
    }
  }
});
