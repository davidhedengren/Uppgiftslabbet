'use strict';
// Kvalitetslyftet omgång 312: facit i Ma3c säger vad f är när frågan bara ger kurvan y = …
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const w = {};
new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'))(w);
const BANK = Object.values(w).find(Array.isArray).filter((q) => !q.historisk);
const ANV = /(?<![A-Za-z\\])f(?:'|\^\{\\prime\})?\((?!(?:a|b|a[+-]h)\))/;

test('f definieras i samma steg som den används', () => {
  let antal = 0;
  for (const q of BANK) {
    if ((q.spelDelar || []).length || !/(kurvan|parabeln|grafen till)\s*(\\\(|\\\[|<)/.test(q.t)) continue;
    const fraga = q.t.replace(/<svg[\s\S]*?<\/svg>/g, ' ');
    if (/(?<![A-Za-z\\])f('|\^\{\\prime\})?(\(|\\\))/.test(fraga) || !/y\s*=/.test(fraga)) continue;
    if (/y'|y\^\{\\prime\}/.test(q.s) || !ANV.test(q.s)) continue;
    const def = q.s.search(/(Låt|Här är) \\\(f\(x\)=/);
    if (def < 0) continue;
    antal++;
    const forsta = q.s.search(ANV);
    const mellan = q.s.slice(Math.min(def, forsta), Math.max(def, forsta));
    assert.ok(!mellan.includes('</li>'), q.id);
  }
  assert.ok(antal >= 40, String(antal));
});

test('definitionen är samma uttryck som i frågan', () => {
  for (const q of BANK) {
    const m = q.s && q.s.match(/(?:Låt|Här är) \\\(f\(x\)=(.*?)\\\)\./);
    if (!m || /f\(x\)/.test(q.t) || !/y\s*=/.test(q.t)) continue;
    assert.ok(q.t.includes(m[1]), `${q.id}: ${m[1]}`);
  }
});
