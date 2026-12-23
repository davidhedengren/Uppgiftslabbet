// Omgång 139: en svarsrad i fysiken är inte bara ett tal, och µ-enheter i formler är raka.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const las = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const KVAR = new Set(['2.230', '2.231']); // avrundningsövningar

test('Svarsraden säger vad talet är', () => {
  const fel = [];
  for (const f of ['uppgifter', 'uppgifter2']) {
    for (const q of las(f)) {
      if (q.historisk || q.alternativ || KVAR.has(q.id)) continue;
      const delar = (q.spelDelar || []).length ? q.spelDelar.map((d) => [q.id + d.etikett, d.s]) : [[q.id, q.s]];
      for (const [id, s] of delar) {
        for (const m of (s || '').matchAll(/<strong>Svar:<\/strong>([\s\S]*?)<\/p>/g)) {
          if (/^\s*(\\\()?[−-]?\d[\d\s{},\\]*(\\\))?\.?\s*$/.test(m[1])) fel.push(`${f} ${id}: ${m[1].trim()}`);
        }
      }
    }
  }
  assert.deepEqual(fel, []);
});

test('µT, µF, µN och µm är raka i formler', () => {
  const fel = las('uppgifter2').filter((q) => /~\\mu [A-Zm](?![A-Za-z])/.test(JSON.stringify(q).replace(/\\\\/g, '\\'))).map((q) => q.id);
  assert.deepEqual(fel, []);
});
