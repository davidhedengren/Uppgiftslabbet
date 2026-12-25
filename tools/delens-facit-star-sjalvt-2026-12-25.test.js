'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter(q => !q.historisk); };
const rensa = x => String(x || '').replace(/<svg[\s\S]*?<\/svg>/g, '[F]').replace(/<[^>]*>/g, ' ').replace(/\{,\}/g, ',').replace(/\^\{\\prime\}/g, "'").replace(/&/g, '');

test("en del som räknar ut f'(a) visar också f'(x)", () => {
  for (const f of ['uppgiftermato1', 'uppgiftermato2']) for (const q of bank(f)) {
    if (q.spel === false) continue;
    for (const d of (q.spelDelar || []).slice(1)) {
      const t = rensa(d.t || (q.spelIntro || '') + d.fraga), s = rensa(d.s);
      if (t.includes('[F]')) continue;
      for (const m of s.matchAll(/([A-Za-z]')\((-?[\d,]+)\)/g)) {
        const def = new RegExp(`${m[1]}\\([a-zA-Z]\\) ?=|${m[1]} ?=`);
        assert.ok(def.test(s) || def.test(t) || t.includes(m[0]), `${f} ${q.id}${d.etikett}: ${m[0]}`);
      }
    }
  }
});

test('delens facit visar var de tidigare resultaten kommer ifrån', () => {
  const krav = [
    ['uppgiftermato1', '2.797', 'b', /e\^\{-4k\}=\\frac12/], ['uppgiftermato1', '2.786', 'c', /\\frac\{3900\}\{6000\}/],
    ['uppgiftermato2', '1.58', 'c', /2\\cdot\\frac\{5\}\{13\}/], ['uppgifterma1', '3.127', 'b', /10\\cdot12\\cdot1\\,350/],
    ['uppgifterma1', '3.88', 'c', /1\{,\}028\^3/], ['uppgifterma1', '7.11', 'b', /\\dfrac\{160\\,000\}/], ['uppgifterma1', '5.136', 'b', /0\{,\}90\^3/],
  ];
  for (const [f, id, e, re] of krav) {
    const q = bank(f).find(q => q.id === id);
    assert.match(q.spelDelar.find(d => d.etikett === e).s, re, id);
    assert.match(q.s, re, id);
  }
});
