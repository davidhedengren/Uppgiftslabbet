// Omgång 137: ingen mattefråga inleds med en "mening" som bara är en formel.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const las = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };

test('Frågan börjar med en hel mening', () => {
  const fel = [];
  for (const f of ['uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
    for (const q of las(f)) {
      if (q.historisk) continue;
      for (const [namn, t] of [['', q.t], ...(q.spelDelar || []).map((d) => [d.etikett, d.t])]) {
        const forsta = (t || '').replace(/^\s*<p>/, '');
        if (/^(?:\\\((?:(?!\\\)).)*\\\)(?:\s*(?:,|och)\s*)?)+\.(?:\s|<)/.test(forsta)) fel.push(`${f} ${q.id} ${namn}`);
      }
    }
  }
  assert.deepEqual(fel, []);
});
