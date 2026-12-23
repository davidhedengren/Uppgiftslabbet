// Omgång 151: en fråga som börjar "Hur många" besvaras aldrig med bara ett tal på svarsraden.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const bank = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter((q) => !q.historisk && !q.alternativ && !q.spelDelar); };
const UNDANTAG = { uppgiftermatf1: ['1.491'], uppgiftermato1: ['1.501', '2.656', '2.663'] };
test('Svaret på en antalsfråga säger vad som räknas', () => {
  const fel = [];
  for (const f of ['uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) for (const q of bank(f)) {
    if ((UNDANTAG[f] || []).includes(q.id)) continue;
    const t = (q.t || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ');
    if (!/Hur många (?!gånger|procent)[^?]*\?/i.test(t)) continue;
    const m = (q.s || '').match(/<strong>Svar:<\/strong>([\s\S]*?)<\/p>/);
    if (m && /^(\\\()?-?[\d{},\\/. \u00a0]+(\\\))?\.?$/.test(m[1].trim())) fel.push(`${f} ${q.id}`);
  }
  assert.deepEqual(fel, []);
});
