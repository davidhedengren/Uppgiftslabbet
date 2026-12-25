'use strict';
// Omgång 110: raden under rubriken upprepar inte rubrikens formel, och en ekvation bryts inte efter en implikationspil.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const las = (fil) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w); return Object.values(w)[0].filter((q) => !q.historisk); };
const BANKER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const ren = (x) => x.replace(/\\left|\\right|\\,|\\;|\\ |\\qquad|\\quad|\s|\\displaystyle|\\begin\{aligned\}|\\end\{aligned\}|&/g, '').replace(/\\[dt]?frac/g, '\\frac').replace(/\\prime/g, "'").replace(/\\lt/g, '<').replace(/\\gt/g, '>').replace(/[{}.^]/g, '');

test('en ensam formelrad upprepar inte formeln i rubriken', () => {
  for (const b of BANKER) for (const q of las(b)) for (const li of String(q.s || '').split('<li>').slice(1)) {
    const h = (li.match(/<p class="facit-rubrik">([\s\S]*?)<\/p>/) || [])[1];
    const rader = [...li.matchAll(/\\\[([\s\S]*?)\\\]/g)].flatMap((m) => m[1].split('\\\\')).map(ren).filter(Boolean);
    if (!h || rader.length !== 1) continue;
    const formler = [...h.matchAll(/\\\(([\s\S]*?)\\\)/g)].map((m) => m[1]).filter((f) => /=|<|\\l[te]/.test(f));
    if (formler.length === 1) assert.notEqual(ren(formler[0]), rader[0], b + ' ' + q.id + ': ' + h);
  }
});
test('raden efter en implikationspil börjar inte med ett ensamt likhetstecken', () => {
  for (const b of BANKER) for (const q of las(b)) for (const m of String(q.s || '').matchAll(/\\\[([\s\S]*?)\\\]/g)) {
    assert.doesNotMatch(m[1], /\\(?:Rightarrow|Leftrightarrow)(?:(?!\\\\)[^=])*\\\\\s*&?\s*=/, b + ' ' + q.id);
  }
});
test('stycket under rubriken räknar inte upp samma punkter igen', () => {
  for (const q of las('uppgifterma1')) assert.doesNotMatch(String(q.s || ''), /<p>Två av punkterna är/, q.id);
});
