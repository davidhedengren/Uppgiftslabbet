// Omgång 147–148: Ma1:s ledtrådar skriver inte ut hela uppställningen, och korten om täthetsfunktioner säger vad f är.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const bank = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter((q) => !q.historisk); };

test('Ledtråden frågar inte efter kvadratsumman eller efter färdiga trigonometriska uträkningar', () => {
  const RE = /Vad är \\\(\d+\^2\s*[+-]\s*\d+\^2\\\)|Vad (är|ska) \\\(\\(sin|cos|tan)[\d{},]+\^\\circ\\\)( gånger| multipliceras|\?)/;
  const fel = [];
  for (const q of bank('uppgifterma1')) for (const l of [q.ledtrad, ...(q.spelDelar || []).map((d) => d.ledtrad)]) if (RE.test(l || '')) fel.push(`${q.id}: ${l}`);
  assert.deepEqual(fel, []);
});
test('Den som ska bestämma en täthetsfunktion får veta att det är en', () => {
  const m = bank('uppgiftermato2');
  for (const id of ['3.446', '3.447', '3.448', '3.451', '3.452', '3.457']) assert.match(m.find((q) => q.id === id).t, /täthetsfunktion|likformigt fördelad/, id);
});
