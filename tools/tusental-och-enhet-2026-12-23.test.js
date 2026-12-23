'use strict';
// Omgång 101: svaret säger om det gäller kronor eller tusentals kronor, och facit använder frågans ord.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const las = (fil) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w); return Object.values(w)[0]; };
const B = { ma1: las('uppgifterma1'), matf1: las('uppgiftermatf1'), mato1: las('uppgiftermato1'), mato2: las('uppgiftermato2'), fy2: las('uppgifter2') };
const ren = (s) => String(s || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ');

test('svar i tusental eller miljoner har enheten vid rutan eller i frågan', () => {
  const fel = [];
  for (const kurs of ['ma1', 'matf1', 'mato1', 'mato2']) for (const q of B[kurs]) {
    if (q.historisk || typeof q.rättSvar !== 'number') continue;
    const svar = ren(q.s).split('Svar:').pop();
    if (!/tusen|miljon|miljard/i.test(svar) || q.svarEnhet) continue;
    if (!/hur många (tusen|miljoner|miljarder)|i tusental\?/i.test(ren(q.t).replace(/\s+/g, ' ')) && !/tusen|miljon/i.test(q.kgInstruktion || '')) fel.push(`${kurs} ${q.id}`);
  }
  assert.deepEqual(fel, []);
});

test('frågan och facit säger båda horisontell eller båda vågrät i Ma1', () => {
  const fel = B.ma1.filter((q) => q.id !== '2.831' && /horisontell/i.test(ren(q.t)) && !/vågrät/i.test(ren(q.t)) && /vågrät/i.test(ren(q.s))).map((q) => q.id);
  assert.deepEqual(fel, []);
});

test('Fy2 3.491 säger pappret hela vägen', () => assert.doesNotMatch(ren(B.fy2.find((q) => q.id === '3.491').s), /bilden/));

test('enheterna är de som facit svarar med', () => {
  const enhet = (kurs, id) => B[kurs].find((q) => q.id === id).svarEnhet;
  assert.equal(enhet('mato1', '3.378'), 'tkr');
  assert.equal(enhet('mato1', '3.1509'), 'tkr');
  assert.equal(enhet('matf1', '2.698'), 'Mkr');
  assert.equal(enhet('mato1', '4.293'), 'cm²');
});
