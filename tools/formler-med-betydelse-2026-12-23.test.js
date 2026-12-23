'use strict';
// Omgång 107: en formel presenteras med det den beskriver.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const las = (fil) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w); return Object.values(w)[0]; };
const BANKER = ['uppgifterma1', 'uppgiftermato1', 'uppgiftermato2', 'uppgiftermatf1'];

test('ingen fråga börjar med att en formel eller funktion "är given"', () => {
  for (const b of BANKER) for (const q of las(b)) {
    for (const s of [q.t, q.spelIntro, ...(q.spelDelar || []).map((d) => d.t)]) assert.doesNotMatch(String(s || ''), /(Formeln|Funktionen|Uttrycket|Ekvationen) \\\([^<]{0,60}?\\\) är given\./, b + ' ' + q.id);
  }
});
test('s = vt och v i radianer är matematik i löptexten', () => {
  for (const b of BANKER) for (const q of las(b)) assert.doesNotMatch(JSON.stringify([q.t, q.s, q.ledtrad]), /s = vt|med v i radianer/, b + ' ' + q.id);
});
