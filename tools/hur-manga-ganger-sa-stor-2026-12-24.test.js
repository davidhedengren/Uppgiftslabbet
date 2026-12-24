// Kvalitetslyftet omgång 221: ”hur många gånger så stor … som” när faktorn inte är ett heltal, och svar som säger vad som jämförs.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const FILER = { fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2' };
const kort = Object.entries(FILER).flatMap(([kurs, fil]) => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', `${fil}.js`), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter((q) => !q.historisk).map((q) => [kurs, q]);
});
const ren = (s) => String(s || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ');
const JAMFOR = /hur många gånger (?:större|längre|högre|mer|tyngre)/i;
const hitta = (kurs, id) => kort.find(([k, q]) => k === kurs && q.id === id)[1];

test('frågor med en faktor som inte är ett heltal frågar efter ”så stor”', () => {
  const fel = [];
  for (const [kurs, q] of kort) {
    if (typeof q.rättSvar === 'number' && q.rättSvar < 20 && !Number.isInteger(q.rättSvar) && JAMFOR.test(ren(q.t))) fel.push(`${kurs} ${q.id}`);
  }
  assert.deepEqual(fel, []);
});

test('svaret på en jämförelse är mer än bara ”4 gånger”', () => {
  const fel = [];
  for (const [kurs, q] of kort) {
    if (!/hur många gånger så/i.test(ren(q.t))) continue;
    for (const m of String(q.s || '').matchAll(/<p class="facit-svar">([\s\S]*?)<\/p>/g)) {
      if (/^\s*Svar:\s*(?:Cirka )?[\d ,.·⁰¹²³⁴-⁹\u00a0]+ gånger\.?\s*$/.test(ren(m[1]))) fel.push(`${kurs} ${q.id}: ${ren(m[1])}`);
    }
  }
  assert.deepEqual(fel, []);
});

test('koordinater i figurerna har mellanslag', () => {
  const fel = kort.flatMap(([kurs, q]) => [...`${q.t}${q.s || ''}`.matchAll(/<text\b[^>]*>([^<]*)/g)]
    .filter((m) => /\([-−]?\d+,[-−]?\d+\)/.test(m[1])).map((m) => `${kurs} ${q.id}: ${m[1]}`));
  assert.deepEqual(fel, []);
});

test('Ma3c 4.307 visar bara områdets verkliga hörn', () => {
  const t = hitta('mato1', '4.307').t;
  assert.equal([...t.matchAll(/<circle /g)].length, 3);
  assert.doesNotMatch(t, /\(10, /);
});
