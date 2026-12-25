/* Kvalitetslyftet omgång 297: beräkningssteg i fysiken upprepar inte vad frågan söker. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter(q => !q.historisk); };

test('ingen "Vi söker …" i fysikens facit', () => {
  for (const f of ['uppgifter', 'uppgifter2']) {
    const kvar = bank(f).filter(q => [q.s, ...(q.spelDelar || []).map(d => d.s)].some(s => /Vi söker/.test(s || ''))).map(q => q.id);
    assert.deepEqual(kvar, f === 'uppgifter' ? ['2.13'] : []); // 2.13 förklarar vilken bredd som menas
  }
});

test('inga tomma stycken eller steg utan innehåll', () => {
  for (const f of ['uppgifter', 'uppgifter2']) for (const q of bank(f)) for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s)])
    assert.doesNotMatch(s || '', /<p>\s*<\/p>|<p class="facit-rubrik">(?:(?!<\/p>).)*<\/p>\s*<\/li>\s*<li>\s*<\/li>/, `${f} ${q.id}`);
});
