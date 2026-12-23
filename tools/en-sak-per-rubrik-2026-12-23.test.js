// Omgång 72: en rubrik i facit är aldrig två hela meningar.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

for (const b of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
  test(`${b}: en sak per rubrik`, () => {
    const w = {};
    new Function('window', fs.readFileSync(path.join(__dirname, '..', b + '.js'), 'utf8'))(w);
    const fel = [];
    for (const q of Object.values(w)[0]) for (const o of [q, ...(q.spelDelar || [])]) {
      for (const m of (o.s || '').matchAll(/<p class="facit-rubrik">([\s\S]*?)<\/p>/g)) {
        const utanFormler = m[1].replace(/\\\([\s\S]*?\\\)/g, 'X');
        if (/[a-zåäöA-Z0-9)²]\. [A-ZÅÄÖ]/.test(utanFormler)) fel.push(`${q.id}: ${m[1]}`);
      }
    }
    assert.deepEqual([...new Set(fel)], []);
  });
}
