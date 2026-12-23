// Omgång 136: SGD och MGM skrivs ut, och punkter i facit finns i frågan eller införs med ord.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const las = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const ren = (s) => (s || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\\(?:mathrm|text)\s*\{([^}]*)\}/g, '$1');

test('Matf1: SGD och MGM förklaras i kortet', () => {
  const fel = [];
  for (const q of las('uppgiftermatf1')) {
    const j = ren(q.t) + ' ' + ren(q.s);
    if (/SGD/.test(ren(q.s)) && !/störst[ae] gemensamma delare/i.test(j)) fel.push(q.id + ' SGD');
    if (/MGM/.test(ren(q.s)) && !/minsta gemensamma multip/i.test(j)) fel.push(q.id + ' MGM');
  }
  assert.deepEqual(fel, []);
});

test('Ma3c: sträckornas ändpunkter är namngivna', () => {
  const fel = [];
  for (const q of las('uppgiftermato1')) {
    const s = ren(q.s);
    const kand = new Set((ren(q.t) + (q.t.match(/<text[\s\S]*?<\/text>|aria-label="[^"]*"/g) || []).join(' ')).match(/[A-Z]/g) || []);
    for (const m of s.matchAll(/(?<![\p{L}\\{])([A-HJ-Z]{2})(?!\p{L})/gu)) {
      if (/^(VL|HL)$/.test(m[1]) || q.id === '4.633') continue; // vänster/höger led; 4.633 har punkterna i facitfiguren
      for (const c of m[1]) if (!kand.has(c) && !new RegExp(`\\\\\\(${c}\\\\\\)|\\\\\\(${c}=`).test(s)) fel.push(`${q.id} ${m[1]}`);
    }
  }
  assert.deepEqual([...new Set(fel)], []);
});

test('Matf1 2.685 har egna tal', () => {
  const Q = Object.fromEntries(las('uppgiftermatf1').map((q) => [q.id, q]));
  assert.equal(Q['2.685'].rättSvar, 141);
  for (const d of [4, 5, 7]) assert.equal(141 % d, 1);
});
