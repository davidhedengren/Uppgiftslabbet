// Omgång 169: facit räknar med formeln som den står i frågan (Ma1).
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgifterma1.js'), 'utf8'))(w);
const n = (x) => (x || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ').replace(/\\cdot|\\,|[\s\u00a0]/g, '').replace(/\{,\}/g, ',');
test('Värdetabeller och skärningspunkter: samma ordning på termerna i frågan och facit', () => {
  const fel = [];
  for (const q of w.BANKMA1) {
    // Kort som handlar om att skriva om till y = kx + m.
    if (q.historisk || ['2.833', '2.851', '2.832', '2.322', '2.125'].includes(q.id)) continue;
    const t = n(q.t), s = n(q.s);
    for (const m of t.matchAll(/y=(\d+(?:,\d+)?)([+-])(\d+(?:,\d+)?)x(?![\w^({])/g)) {
      const om = m[2] === '-' ? `-${m[3]}x+${m[1]}` : `${m[3]}x+${m[1]}`;
      if (s.includes(om) && !t.includes(om)) fel.push(`${q.id}: ${m[0]} blir ${om}`);
    }
  }
  assert.deepEqual(fel, []);
});
test('Ekvationer löses på egna rader, inte som "… Det ger …, alltså …"', () => {
  const fel = w.BANKMA1.filter((q) => !q.historisk && /<p>\\\([^<]*?=[^<]*?\\\)\. Det ger \\\(/.test(q.s || '')).map((q) => q.id);
  assert.deepEqual(fel, []);
});
