// Omgång 171–172: frågan börjar med funktionen, inte med "För a > 0 ges …". Koordinater har kommatecken.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const las = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const BANKER = ['uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
test('Ingen fråga börjar "För a > 0 ges …"', () => {
  const fel = [];
  for (const b of BANKER) for (const q of las(b)) {
    if (q.historisk) continue;
    for (const t of [q.t, q.spelIntro, ...(q.spelDelar || []).map((d) => d.t)]) if (/^(<p>)?För (varje )?\\\([^)]*\\\) ges/.test(t || '')) fel.push(`${b} ${q.id}`);
  }
  assert.deepEqual(fel, []);
});
test('Bråk i koordinater följs av kommatecken, inte decimalkomma', () => {
  const fel = [];
  for (const b of BANKER) for (const q of las(b)) if (/\\left\(-?\\d?frac(?:\s*\d\s*\d|\{[^{}]*\}\{[^{}]*\})\{,\}/.test((q.t || '') + (q.s || ''))) fel.push(`${b} ${q.id}`);
  assert.deepEqual(fel, []);
});
