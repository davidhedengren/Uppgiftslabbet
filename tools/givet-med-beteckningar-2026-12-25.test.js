/* Kvalitetslyftet omgång 286: "Givet och sökt" anger storheter med beteckning. Se givet-med-beteckningar-2026-12-25.py. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return new Map(Object.values(w).find(Array.isArray).map(q => [q.id, q])); };
const B = {fy1: bank('uppgifter'), fy2: bank('uppgifter2')};
const steg = s => [...s.matchAll(/<p class="facit-rubrik">Givet och sökt<\/p><p>([\s\S]*?)<\/p>/g)].map(m => m[1]);

const lista = [];
let kurs;
for (const rad of fs.readFileSync(path.join(__dirname, 'givet-med-beteckningar-2026-12-25.txt'), 'utf8').split(/\r?\n/)) {
  if (rad.startsWith('## ')) kurs = rad.slice(3);
  else if (/^\d+\.\d+ \| /.test(rad)) lista.push([kurs, ...rad.split(' | ')]);
}

test('steget anger storheter och vad som söks', () => {
  assert.ok(lista.length > 65);
  for (const [k, id] of lista) {
    const alla = steg(B[k].get(id).s);
    assert.ok(alla.length, id);
    for (const t of alla) {
      assert.match(t, /Sökt: /, id);
      assert.doesNotMatch(t, /Vi söker/, id);
      assert.doesNotMatch(t.replace(/\\text\{[^}]*\}/g, ''), /_\{[a-zåäö]{2,}\}/, `${id}: ordindex ska vara rakt`);
    }
  }
});

test('talen i steget finns i frågan eller instruktionen', () => {
  const tal = h => new Set((h.replace(/<svg[\s\S]*?<\/svg>/g, m => m.replace(/<(?!\/?t)[^>]*>/g, ' ')).replace(/\{,\}/g, ',').replace(/(\d)(?:\\,|[\s\u00a0\u202f])(?=\d{3})/g, '$1').match(/\d+(?:,\d+)?/g) || []));
  // egna omräkningar: enhetsbyten, procent som decimaltal och index
  const EGNA = {'5.425': ['10'], '2.144': ['0,72'], '2.289': ['0,80'], '2.151': ['0,60'], '6.295': ['0,0120', '1', '10000'], '5.796': ['0,040', '0,10'], '3.350': ['4500', '10', '6'], '3.121': ['10', '6'], '3.564': ['10', '6']};
  for (const [k, id] of lista) {
    const q = B[k].get(id), finns = tal(q.t + ' ' + (q.kgInstruktion || ''));
    for (const t of steg(q.s)) for (const x of tal(t.replace(/_(?:\d|\{[^}]*\})/g, '').replace(/cm\^3|m\^[23]|cm\^2/g, '')))
      assert.ok(finns.has(x) || (EGNA[id] || []).includes(x) || x === '0' && /stå|stann|vila/.test(q.t), `${id}: ${x} finns inte i frågan`);
  }
});

test('4.1200 kallar mobilen samma sak i fråga och facit', () => assert.doesNotMatch(B.fy1.get('4.1200').s, /[Tt]elefon/));
