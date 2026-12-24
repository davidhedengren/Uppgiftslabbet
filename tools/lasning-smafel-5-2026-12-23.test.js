// Omgång 167: småfel efter genomläsning. Frågor om ett värde på en konstant besvaras med namnet.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const bank = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter((q) => !q.historisk); };
test('”Vilket värde har/måste k ha?” besvaras inte med ett ensamt tal', () => {
  const fel = [];
  for (const f of ['uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) for (const q of bank(f)) {
    if (q.alternativ || (q.spelDelar || []).length) continue;
    const m = (q.s || '').match(/Svar:<\/strong>\s*([\s\S]*?)<\/p>/); if (!m) continue;
    const t = (q.t || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ');
    if (/^(?:\\\()?[-−]?[\d{},]+(?:\\\))?\.?$/.test(m[1].trim()) && /Vilket värde (?:måste|ska|har) \\\([a-z]\\\)|Bestäm värdet på \\\([a-z]\\\)\.?\s*$/.test(t)) fel.push(`${f} ${q.id}`);
  }
  assert.deepEqual(fel, []);
});
test('Talet i är matematik i ledtråden till Ma4 4.646', () => {
  assert.ok(bank('uppgiftermato2').find((q) => q.id === '4.646').ledtrad.includes('Vad händer med \\(i\\) när'));
});
