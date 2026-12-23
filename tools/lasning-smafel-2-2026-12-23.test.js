// Omgång 150: villkoret på nämnaren förklaras, och tal klistras inte ihop med en integralgräns.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const bank = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter((q) => !q.historisk); };
test('Steget under ”Nämnaren kräver” upprepar inte rubriken', () => {
  const fel = [];
  for (const q of bank('uppgifterma1')) if (/Nämnar(en|na) kräver [^<]*<\/p><div class="facit-matte">\\\[x\\ne/.test(q.s || '')) fel.push(q.id);
  assert.deepEqual(fel, []);
});
test('Inget fyrsiffrigt tal står direkt efter en ensiffrig integralgräns', () => {
  const fel = [];
  for (const f of ['uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) for (const q of bank(f)) if (/\^\d{5}(?!\d)/.test(q.s || '')) fel.push(`${f} ${q.id}`);
  assert.deepEqual(fel, []);
});
test('Stora tal i Ma1 grupperas på samma sätt i alla formler, utan hårt blanksteg i LaTeX', () => {
  const fel = [];
  for (const q of bank('uppgifterma1')) if (/\d\\ \d{3}/.test(JSON.stringify([q.t, q.s, q.spelDelar || null]).replace(/\\\\/g, '\\'))) fel.push(q.id);
  assert.deepEqual(fel, []);
});
