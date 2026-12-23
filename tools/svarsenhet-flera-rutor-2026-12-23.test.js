'use strict';
// Omgång 96: enheten står i svarEnhet, en gång per svarsruta, och inte i etiketten.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const rot = path.join(__dirname, '..');
const las = (fil) => { const w = {}; new Function('window', fs.readFileSync(path.join(rot, fil), 'utf8'))(w); return Object.values(w)[0]; };
const banker = { ma1: las('uppgifterma1.js'), matf1: las('uppgiftermatf1.js'), mato1: las('uppgiftermato1.js'), mato2: las('uppgiftermato2.js') };
const ENHET = /\((kr|%|m|cm|dm|mm|km|°|°C|kg|g|liter|L|m²|cm²|m³|cm³|s|min|h|år|m\/s|W|kg\/år|liter\/min|m³\/h)\)$/;

test('numeriska svarsrutor har enheten i svarEnhet i stället för i etiketten', () => {
  const fel = [];
  for (const [kurs, bank] of Object.entries(banker)) for (const q of bank) {
    if (!Array.isArray(q.svarEtiketter) || !Array.isArray(q.rättSvar)) continue;
    if (q.svarsstruktur === 'mängd' && !q.svarEnhet) continue; // lösningsmängder får skrivas i en ruta
    q.svarEtiketter.forEach((e, i) => {
      const par = Array.isArray(e) ? e.map((x, j) => [x, q.rättSvar[i][j]]) : [[e, q.rättSvar[i]]];
      const format = [].concat(q.svarFormat || [])[i];
      if (format === 'uttryck') return;
      for (const [text, svar] of par) if (typeof svar === 'number' && ENHET.test(text)) fel.push(`${kurs} ${q.id}: ${text}`);
    });
  }
  assert.deepEqual(fel, []);
});

test('svarEnhet har samma form som rättSvar när den är en lista', () => {
  const fel = [];
  for (const [kurs, bank] of Object.entries(banker)) for (const q of bank) {
    if (!Array.isArray(q.svarEnhet) || !Array.isArray(q.rättSvar)) continue;
    if (q.svarEnhet.length !== q.rättSvar.length) fel.push(`${kurs} ${q.id}: ${q.svarEnhet.length} enheter, ${q.rättSvar.length} svar`);
    q.svarEnhet.forEach((e, i) => {
      if (Array.isArray(e) && (!Array.isArray(q.rättSvar[i]) || e.length !== q.rättSvar[i].length)) fel.push(`${kurs} ${q.id}[${i}]`);
    });
  }
  assert.deepEqual(fel, []);
});

test('stickprov: enheten sitter på rätt ruta', () => {
  const enhet = (kurs, id) => banker[kurs].find((q) => q.id === id).svarEnhet;
  assert.deepEqual(enhet('mato1', '3.349'), ['s', 'm']);
  assert.deepEqual(enhet('mato1', '3.371'), ['m', 's']);
  assert.deepEqual(enhet('mato1', '4.69'), ['kg', 'kg', 'kr']);
  assert.deepEqual(enhet('mato1', '3.441'), ['h', 'W']);
  assert.deepEqual(enhet('ma1', '7.29'), [['cm', 'cm'], ['kg', 'kg'], ['ml', 'ml']]);
  assert.deepEqual(enhet('ma1', '3.30'), [[null, '%'], '%']);
  assert.deepEqual(enhet('matf1', '2.218'), ['cm', null]);
  assert.deepEqual(enhet('mato2', '1.02'), [['m', 'm'], 'min']);
});
