// Kvalitetslyftet omgång 252: formler i flervalsalternativ och kommentarer skrivs som matematik.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const utanMatte = x => (x || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]/g, ' ').replace(/<[^>]*>/g, '');
// Formler utan mellanslag eller tal: mg som storhet, inte 20 mg.
const FORMEL = /(?<![\p{L}\d/·])(?:(?<!\d[\d ,]*)mg|mgh|mv|Blv|qvB|U\/I|F\/m|[tvx] ?= ?[\dc])(?![\p{L}\d/·])/u;

for (const fil of ['uppgifter', 'uppgifter2', 'uppgiftermato1', 'uppgiftermato2', 'uppgiftermatf1']) {
  test(`${fil}: alternativ och kommentarer har formler som matematik`, () => {
    const w = {};
    new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w);
    const fel = [];
    for (const q of Object.values(w).find(Array.isArray)) {
      if (q.historisk) continue;
      for (const x of [q, ...(q.spelDelar || [])]) for (const a of x.alternativ || []) {
        for (const falt of ['txt', 'kommentar']) if (FORMEL.test(utanMatte(a[falt]))) fel.push(`${q.id}${x.etikett || ''}: ${a[falt]}`);
      }
    }
    assert.deepEqual(fel, []);
  });
}
