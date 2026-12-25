// Kvalitetslyftet omgång 241: ett delkort hänvisar aldrig till en annan deluppgift.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const bank = fil => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter(q => !q.historisk);
};
const HANVISNING = /(?<!\p{L})(?:från|enligt|ur|i|som i|se) (?:deluppgift |del |uppgift )?[a-f]\)(?![\p{L}\\=(])|deluppgift(?:en|erna)?(?!\p{L})|förra (?:delen|frågan)/iu;

test('delkorten hänvisar inte till andra delar', () => {
  const fel = [];
  for (const fil of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
    for (const q of bank(fil)) for (const d of q.spelDelar || []) for (const f of ['t', 'fraga', 'ledtrad', 's', 'kgInstruktion']) {
      const m = (d[f] || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]*>/g, ' ').match(HANVISNING);
      if (m) fel.push(`${fil} ${q.id}${d.etikett} ${f}: ${m[0]}`);
    }
  }
  assert.deepEqual(fel, []);
});

test('Fy2 3.39: ledarna ligger på var sin sida om punkten', () => {
  assert.match(bank('uppgifter2').find(q => q.id === '3.39').s, /ledarna ligger på var sin sida om punkten/);
});
