// Kvalitetslyftet omgång 233: är svaret en procentsats ska frågan säga det.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const bank = f => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', f), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter(q => !q.historisk);
};
const MA1 = bank('uppgifterma1.js');
const ren = s => String(s || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' ').trim();

test('frågor om ökning och minskning per år nämner procent när svaret är en procentsats', () => {
  const fel = [];
  for (const q of MA1) {
    if (q.alternativ || q.svarEnhet !== '%' || (q.spelDelar || []).length) continue;
    const fraga = ren(q.t).split(/(?<=[.?!])\s+/).filter(m => m.endsWith('?')).pop() || '';
    if (/ökning|minskning|förändring(?!sfaktor)/i.test(fraga) && !/procent/.test(fraga)) fel.push(`${q.id}: ${fraga}`);
  }
  assert.deepEqual(fel, []);
});

test('formler i kalkylblad ger svaret "i decimalform"', () => {
  for (const q of MA1) assert.doesNotMatch(ren(q.t), /(?:förändringen|skriven) som decimal\b/, q.id);
});
