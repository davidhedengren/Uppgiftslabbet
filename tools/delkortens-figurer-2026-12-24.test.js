/* Kvalitetslyftet omgång 263: delkorten visar samma figur som hela kortet. Se delkortens-figurer-2026-12-24.py.
   Den som ändrar en figur måste alltså ändra den både på kortet och i delarna. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const ROT = path.join(__dirname, '..');
const FILER = {fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2'};
// Delar med egen figur: delen har andra värden än hela kortet eller en figur som bara hör till den delen.
const EGEN = new Set(['fy1 3.73', 'fy1 3.93', 'fy1 4.51', 'fy1 4.245', 'fy1 4.251', 'fy1 8.84', 'matf1 4.52', 'mato1 2.242', 'mato2 2.125']);
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(ROT, f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const figurer = s => [...String(s || '').matchAll(/<svg[\s\S]*?<\/svg>/g)].map(m => m[0]);

test('Delens figur är densamma som hela kortets', () => {
  const fel = [];
  for (const [k, f] of Object.entries(FILER)) for (const q of bank(f)) {
    const kortets = new Set(figurer(q.t));
    if (q.historisk || !kortets.size || EGEN.has(`${k} ${q.id}`)) continue;
    for (const text of [q.spelIntro, ...(q.spelDelar || []).flatMap(d => [d.t, d.spelIntro, d.fraga])]) if (figurer(text).some(s => !kortets.has(s))) fel.push(`${k} ${q.id}`);
  }
  assert.deepEqual([...new Set(fel)], []);
});
