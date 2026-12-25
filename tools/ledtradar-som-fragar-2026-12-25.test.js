'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter(q => !q.historisk); };

test('ledtråden till en ekvation i Ma1 börjar inte med det färdiga första steget', () => {
  for (const q of bank('uppgifterma1')) if (['linjara_ekvationer', 'ekv_flera_variabeltermer', 'ekv_brak', 'brakrakning'].includes(q.omr))
    for (const o of [q, ...(q.spelDelar || [])]) assert.doesNotMatch(o.ledtrad || '', /Ta bort (?:\\\([^)]*\\\)|\d+)(?: från båda leden)?(?: först)?\.|Multiplicera täljarna \d/, q.id + (o.etikett || ''));
});

test('delens facit räknar med samma siffror som delen ger', () => {
  const tal = x => new Set([...String(x || '').replace(/<svg[\s\S]*?<\/svg>|<[^>]*>/g, ' ').replace(/\{,\}/g, ',').matchAll(/(?<![\d,])\d+,\d+(?![\d,])/g)].map(m => m[0]));
  const undantag = new Set(['fy1 9.71c', 'fy2 1.78a']); // talen är andra storheter
  for (const [k, f] of [['fy1', 'uppgifter'], ['fy2', 'uppgifter2'], ['ma1', 'uppgifterma1']]) for (const q of bank(f)) for (const d of q.spelDelar || []) {
    const id = `${k} ${q.id}${d.etikett}`;
    if (undantag.has(id)) continue;
    const givna = tal(d.t || (q.spelIntro || '') + ' ' + (d.fraga || '')), anvanda = tal(d.s);
    for (const a of givna) {
      if (anvanda.has(a) || a.replace(/^0,0*|,/g, '').length < 3) continue;
      const dec = a.split(',')[1].length;
      for (const u of anvanda) {
        const n = u.split(',')[1].length;
        assert.ok(givna.has(u) || n >= dec || u !== Number(a.replace(',', '.')).toFixed(n).replace('.', ','), `${id}: ${a} blir ${u}`);
      }
    }
  }
});
