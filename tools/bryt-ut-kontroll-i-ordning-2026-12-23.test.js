// Omgång 159: i Ma1 delas en kontrollräkning aldrig av en förklarande mening.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '../uppgifterma1.js'), 'utf8'))(w);
test('Stycket om gemensamma faktorer står efter hela uträkningen', () => {
  const fel = Object.values(w).find(Array.isArray).filter((q) => /inget mer att bryta ut\.<\/p><div class="facit-matte">/.test(JSON.stringify(q).replace(/\\"/g, '"')));
  assert.deepEqual(fel.map((q) => q.id), []);
});
test('Ingen rubrik uppmanar till ett steg som inte räknas', () => {
  const fel = Object.values(w).find(Array.isArray).filter((q) => /Bryt ut den lägsta potensen som finns/.test(q.s || ''));
  assert.deepEqual(fel.map((q) => q.id), []);
});
