// Omgång 164: en delfråga börjar inte med en uppräkning av värden som "v0 = 0, a = 3,5 m/s². Bestäm v."
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const bank = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter((q) => !q.historisk); };
test('Delfrågorna är hela meningar', () => {
  const fel = [];
  for (const f of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) for (const q of bank(f)) {
    const t = (q.t || '').replace(/<svg[\s\S]*?<\/svg>/g, '');
    const delar = [...t.matchAll(/(?:<li>|[a-h]\)(?:<\/strong>)?\s*)([^<]*)/g)].map((m) => m[1].trim());
    if (delar.some((x) => /^\\\([^)]*=/.test(x) && /[.:,;]\s*(Bestäm|Beräkna|Vad|Vilke|Hur)/.test(x))) fel.push(`${f} ${q.id}`);
  }
  assert.deepEqual(fel, []);
});
