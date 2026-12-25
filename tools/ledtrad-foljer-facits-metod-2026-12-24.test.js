// Kvalitetslyftet omgång 257: ledtråden leder till samma metod som facit.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const bank = fil => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter(q => !q.historisk);
};
const ren = x => (x || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]*>/g, ' ');

test('ledtråden frågar efter två tal med viss produkt och summa bara när facit räknar så', () => {
  const fel = [];
  for (const fil of ['uppgiftermato1', 'uppgiftermato2']) for (const q of bank(fil)) for (const x of [q, ...(q.spelDelar || [])]) {
    if (!/två tal har (?:rätt )?(?:produkt|summa)/.test(ren(x.ledtrad))) continue;
    if (/pq-formel|Första termen i kvoten|med hjälp av dess nollställen/i.test(ren(x.s))) fel.push(`${fil} ${q.id}${x === q ? '' : x.etikett}`);
  }
  assert.deepEqual(fel, []);
});

test('ledtråden nämner inte pq-formeln när facit kvadratkompletterar', () => {
  const fel = [];
  for (const q of bank('uppgiftermato1')) for (const x of [q, ...(q.spelDelar || [])]) {
    if (/pq-formel/i.test(ren(x.ledtrad)) && /kvadratkompl/i.test(ren(x.s)) && !/pq-formel/i.test(ren(x.s))) fel.push(q.id);
  }
  assert.deepEqual(fel, []);
});

test('Ma1: ingen mening börjar "En g/cm³"', () => {
  assert.deepEqual(bank('uppgifterma1').filter(q => /En g\/cm³/.test(ren(q.s))).map(q => q.id), []);
});
