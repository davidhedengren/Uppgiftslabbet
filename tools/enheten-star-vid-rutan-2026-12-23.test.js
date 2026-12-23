'use strict';
// Omgång 114: när enheten visas vid svarsrutan säger instruktionen inte också "Svara i meter."
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const las = (fil) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w); return Object.values(w)[0].filter((q) => !q.historisk); };
const NAMN = { m: 'meter|m', cm: 'centimeter|cm', km: 'kilometer|km', g: 'gram|g', kg: 'kilogram|kg', l: 'liter|l', h: 'timmar|h', min: 'minuter|min', '%': 'procent', '°': 'grader', rad: 'radianer', kr: 'kronor|kr', J: 'joule|J', 'm/s': 'm/s', 'm²': 'm²' };

for (const b of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) test(b + ': enheten sägs en gång', () => {
  for (const q of las(b)) {
    for (const o of [q, ...(q.spelDelar || [])]) assert.doesNotMatch(o.kgInstruktion || '', /räknas (?:positiv|negativ)\b/, `${b} ${q.id}`);
    const e = [q.svarEnhet].flat(3);
    if (!e.length || e.some((x) => x !== e[0]) || !NAMN[e[0]]) continue;
    for (const o of [q, ...(q.spelDelar || [])]) assert.doesNotMatch(o.kgInstruktion || '', new RegExp(`Svara i (?:hela )?(?:${NAMN[e[0]]})(?: med [^.]*)?\\.`), `${b} ${q.id}`);
  }
});
