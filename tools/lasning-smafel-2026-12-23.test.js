// Omgång 141: småfel från läsningen.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const las = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const LI = /<li><p class="facit-rubrik">([\s\S]*?)<\/p>([\s\S]*?)<\/li>/g;

test('Rubriken ger inte derivatans värde före uträkningen', () => {
  const fel = [];
  for (const q of las('uppgiftermato1')) {
    if (q.historisk) continue;
    for (const [, rubrik, steg] of (q.s || '').matchAll(LI)) {
      const m = rubrik.match(/f'\((-?\d+)\)=(-?\d*[a-z])(?!['(\w])/);
      if (m && /\\\[/.test(steg) && !steg.includes(`f'(${m[1]})`)) fel.push(`${q.id}: ${rubrik}`);
    }
  }
  assert.deepEqual(fel, []);
});

test('Kvoten heter likadant i fråga och facit', () => {
  const q = las('uppgiftermato1').find((k) => k.id === '4.440');
  assert.match(q.t, /kvoten \\\(k\\\)/);
  assert.match(q.s, /k=\\frac84=2/);
  assert.doesNotMatch(q.s, /q=/);
  assert.doesNotMatch(las('uppgiftermatf1').find((k) => k.id === '2.185').s, /q=/);
});

test('Kommentaren är mer än två tal', () => {
  const fel = [];
  for (const f of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
    for (const q of las(f)) for (const a of q.alternativ || []) {
      if (/^\d[\d ]* [a-z]+ mot \d[\d ]* [a-z]+\.$/.test((a.kommentar || '').replace(/<[^>]+>/g, ''))) fel.push(`${f} ${q.id}`);
    }
  }
  assert.deepEqual(fel, []);
});
