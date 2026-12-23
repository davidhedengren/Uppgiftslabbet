// Omgång 162: frågor inleds med hela meningar.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const bank = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter((q) => !q.historisk); };
test('Ingen fråga börjar med "För f(x)=...:" eller "När ...:"', () => {
  const fel = [];
  for (const f of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) for (const q of bank(f)) {
    for (const t of [q.t, q.spelIntro]) if (/<p>\s*(För|När) (?![^<]*(gäller|påstås| har |beräknas))[^<]*:\s*<\/p>/.test(t || '')) fel.push(`${f} ${q.id}`);
  }
  assert.deepEqual([...new Set(fel)], []);
});
test('Alla primitiva funktioner i Ma3c besvaras med F(x)=', () => {
  const b = bank('uppgiftermato1');
  for (const id of ['3.305', '3.307', '3.308', '3.309']) assert.match(b.find((q) => q.id === id).s, /Svar:<\/strong> \\\(F\(x\)=/, id);
});
