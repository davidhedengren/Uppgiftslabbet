// Kvalitetslyftet omgång 228: facitrubriker börjar med stor bokstav (utom v-t-grafen och ”a)”), och meningar börjar inte med en enhet.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

for (const fil of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
  test(`${fil}: stor bokstav först`, () => {
    const w = {};
    new Function('window', fs.readFileSync(path.join(__dirname, '..', `${fil}.js`), 'utf8'))(w);
    const fel = [];
    for (const q of Object.values(w).find(Array.isArray)) {
      if (q.historisk) continue;
      const s = String(q.s || '');
      for (const m of s.matchAll(/<p class="facit-rubrik">(\p{Ll}[^<]{0,50})/gu)) if (!/^(?:[a-z]-[a-z]-|[a-e]\) )/.test(m[1])) fel.push(`${q.id}: ${m[1]}`);
      for (const m of s.matchAll(/(?:<p>|[.!?] )((?:km|kWh|kg|cm|lg|pq-formeln|de Broglie)[ -][^<]{0,40})/g)) if (!/^kg-/.test(m[1])) fel.push(`${q.id}: ${m[1]}`);
    }
    assert.deepEqual(fel, []);
  });
}

test('Gram, köttbit och parallelltrapets har rätt genus', () => {
  const ma1 = fs.readFileSync(path.join(__dirname, '..', 'uppgifterma1.js'), 'utf8');
  assert.doesNotMatch(ma1, /En gram|Ett kött väger|ett parallelltrapets/);
});
