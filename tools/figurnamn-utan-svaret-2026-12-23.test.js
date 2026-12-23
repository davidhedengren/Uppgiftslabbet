// Omgång 140: figurens beskrivning säger vad som är ritat, inte det eleven söker.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const BANKER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const las = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const namn = (html) => [...(html || '').matchAll(/<svg[^>]*aria-label="([^"]*)"/g)].map((m) => m[1]);

test('Skärningspunkter som söks står inte i figurens beskrivning', () => {
  // I dessa är skärningen given i uppgiften.
  const given = new Set(['uppgiftermato2 4.582', 'uppgiftermato2 4.743']);
  const fel = [];
  for (const f of BANKER) for (const q of las(f)) {
    if (q.historisk || given.has(`${f} ${q.id}`)) continue;
    for (const t of [q.t, ...(q.spelDelar || []).map((d) => d.t)]) for (const n of namn(t)) {
      if (/skär varandra (vid|nära|där|i punkten|i punkterna|i \(|i x|i origo och (i|där) x)/.test(n) || /skär parabeln vid|går om B mellan/.test(n)) fel.push(`${f} ${q.id}: ${n}`);
    }
  }
  assert.deepEqual([...new Set(fel)], []);
});

test('Lyftöglan har en brottgräns, inte en maxlast, och svaret står inte i figuren', () => {
  const q = las('uppgifterma1').find((k) => k.id === '7.32');
  for (const t of [q.t, ...q.spelDelar.map((d) => d.t)]) {
    assert.match(t, /brottgräns 2\u00a0500 N/);
    assert.doesNotMatch(t, /maxlast|1625/);
  }
});
