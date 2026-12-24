// Omgång 165: ett steg i facit börjar inte med ett löst ungefärstecken.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const bank = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter((q) => !q.historisk); };
test('Första formelraden i ett steg börjar inte med ungefär lika med', () => {
  const fel = [];
  for (const f of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) for (const q of bank(f)) {
    if (/<li><p class="facit-rubrik">(?:(?!<\/p>)[\s\S])*<\/p>(?:<p>(?:(?!<\/p>)[\s\S])*<\/p>)?<div class="facit-matte">\\\[\s*\\approx/.test(q.s || '')) fel.push(`${f} ${q.id}`);
  }
  assert.deepEqual(fel, []);
});
