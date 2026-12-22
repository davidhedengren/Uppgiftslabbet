/* Kvalitetslyftet omgång 36: facit följer mallen (steglista, rubrik på varje steg, "Svar:" sist) och skriver personens namn
   i stället för "eleven" när frågan har ett. Se tools/facit-naturligt-2026-12-22.py. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const ROT = path.join(__dirname, '..');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(ROT, f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter(u => !u.historisk); };
const FILER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const ren = h => String(h || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ');

test('Alla facit har steglista', () => {
  assert.deepEqual(FILER.flatMap(f => bank(f).filter(u => !/<ol class="facit-steglista"/.test(u.s)).map(u => `${f} ${u.id}`)), []);
});
test('Svarsraden skrivs "Svar:" i alla facit', () => {
  assert.deepEqual(FILER.flatMap(f => bank(f).filter(u => /<strong>Svar<\/strong>/.test(u.s)).map(u => `${f} ${u.id}`)), []);
});
test('Ingen rubrik säger bara "Resonemang och beräkning"', () => {
  assert.deepEqual(FILER.flatMap(f => bank(f).filter(u => /Resonemang och beräkning/.test(u.s)).map(u => `${f} ${u.id}`)), []);
});
test('Facit skriver "eleven" bara när frågan gör det', () => {
  assert.deepEqual(FILER.flatMap(f => bank(f).filter(u => /\b[Ee]levens?\b/.test(ren(u.s)) && !/elev/i.test(ren(u.t))).map(u => `${f} ${u.id}`)), []);
});
test('Deluppgifternas facit står ordagrant i kortets facit', () => {
  const fel = [];
  for (const id of ['1.29', '1.33', '1.34', '1.122', '1.703']) { const u = bank('uppgiftermatf1').find(x => x.id === id); for (const d of u.spelDelar) if (!u.s.includes(d.s)) fel.push(id + d.etikett); }
  assert.deepEqual(fel, []);
});
