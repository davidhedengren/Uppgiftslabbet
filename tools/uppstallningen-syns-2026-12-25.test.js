'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
// Steget "Lös ut F" ska visa uträkningen, inte bara F ≈ 137 N.
for (const f of ['uppgifter', 'uppgifter2']) test(`${f}: steg som löser ut eller lägger ihop visar uträkningen`, () => {
  const fel = [];
  for (const q of bank(f)) for (const s of [q.s || '', ...(q.spelDelar || []).map(d => d.s || '')])
    for (const [, rubrik, resten] of s.matchAll(/<li><p class="facit-rubrik">((?:Lös ut|Lägg ihop)[\s\S]*?)<\/p>([\s\S]*?)<\/li>/g)) {
      const formler = [...resten.matchAll(/\\\[([\s\S]*?)\\\]/g)].map(m => m[1]);
      if (formler.length && formler.every(x => /^[A-Za-z]+(?:_\{?[^\s=]*\}?)?\\approx[\d{},\\]+(?:\\cdot10\^\{?-?\d+\}?)?\\ \\mathrm\s?(?:\{[^=]*\}|\w)$/.test(x))) fel.push(`${q.id}: ${rubrik} ${formler}`);
    }
  assert.deepEqual([...new Set(fel)], []);
});
test('Fy1 9.95 skriver ut strålslagen', () => {
  const q = bank('uppgifter').find(q => q.id === '9.95');
  for (const t of [q.t, ...q.spelDelar.map(d => d.t)]) assert.doesNotMatch(t, /(?:gamma|alfa)(?!stråln)/);
});
test('Ma1 0.1282 och 0.1283: ledtrådarna ger inte bråkformen', () => {
  for (const id of ['0.1282', '0.1283']) for (const d of bank('uppgifterma1').find(q => q.id === id).spelDelar) {
    assert.match(d.ledtrad, /\?<\/p>$/);
    assert.doesNotMatch(d.ledtrad, /dfrac/);
  }
});
