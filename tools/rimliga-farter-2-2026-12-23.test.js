// Omgång 173: elsparkcyklar och skateboardar har rimliga farter i Fy1, Fy2 och Ma3c.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const bank = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const ALLA = ['uppgifter.js', 'uppgifter2.js', 'uppgiftermato1.js'].flatMap((f) => bank(f).map((q) => ({ f, q })));
const ren = (x) => (x || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<img[^>]*>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/[\s\u00a0]+/g, ' ');
const TAK = [['elsparkcykel', 7], ['skateboard', 7], ['kundvagn', 7]];
test('Elsparkcykel, skateboard och kundvagn har rimliga farter', () => {
  const fel = [];
  for (const { f, q } of ALLA) {
    if (q.historisk || (f === 'uppgifter.js' && q.id === '3.891')) continue; // 3.891 har flera fordon i en tabell
    for (const mening of ren(q.t).split(/(?<=[.?])\s+(?=\p{Lu})/u)) for (const [ord, tak] of TAK) {
      if (!new RegExp(`(?<!\\p{L})${ord}`, 'iu').test(mening)) continue;
      for (const m of mening.matchAll(/(\d+(?:,\d+)?) (m\/s|km\/h)(?!²)/g)) {
        const v = parseFloat(m[1].replace(',', '.')) / (m[2] === 'km/h' ? 3.6 : 1);
        if (v > tak) fel.push(`${f} ${q.id}: ${ord} ${m[0]}`);
      }
    }
  }
  assert.deepEqual(fel, []);
});
test('Skateboardens massa och Williams massa följer av talen i 5.432', () => {
  const q = ALLA.find((x) => x.f === 'uppgifter.js' && x.q.id === '5.432').q;
  const [mTom, vTom, vB1, vW, vB2] = [...ren(q.t).matchAll(/(\d+(?:,\d+)?) (?:kg|m\/s)/g)].map((m) => parseFloat(m[1].replace(',', '.')));
  assert.ok(Math.abs((mTom * vTom / vB1) * vB2 / vW - q.rättSvar) < 1e-9);
});
