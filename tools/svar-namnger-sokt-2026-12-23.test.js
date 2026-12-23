// Omgång 152: en fråga om ett x-värde, en konstant eller en lutning besvaras inte med bara ett tal på svarsraden.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const bank = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter((q) => !q.historisk && !q.alternativ && !q.spelDelar); };
const FRAGA = /(Bestäm (det \\\([a-z]\\\)-värde|lutningen|(tangentens|sekantens) lutning|\\\([a-z]\\\) så att)|Vid vilket \\\([a-z]\\\)-värde|Vilken lutning|För vilket värde på \\\([a-z]\\\))/;
test('Svarsraden namnger det sökta', () => {
  const fel = [];
  for (const f of ['uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) for (const q of bank(f)) {
    const t = (q.t || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ');
    const m = (q.s || '').match(/<strong>Svar:<\/strong>([\s\S]*?)<\/p>/);
    if (FRAGA.test(t) && m && /^(\\\()?-?[\d{},\\/. \u00a0]+(\\\))?\.?$/.test(m[1].trim())) fel.push(`${f} ${q.id}`);
  }
  assert.deepEqual(fel, []);
});
