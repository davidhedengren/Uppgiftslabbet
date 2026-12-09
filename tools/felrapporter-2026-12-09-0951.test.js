// Felrapporter 2026-12-09 09:51. Logg: agent/FELRAPPORTER_2026-12-09_0951.md
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const vm = require('vm');

const c = {window: {}};
vm.runInNewContext(fs.readFileSync('uppgifterma2.js', 'utf8'), c);
const ma2 = c.window.BANKMA2;
const hitta = (id) => ma2.find((u) => u.id === id);

for (const [id, x, mot, svar] of [['3.473', 'F', 'C', 78], ['3.474', 'E', 'B', 34]]) {
  test(`Ma2 ${id}: hörnen har namn och texten säger vilka som motsvarar varandra`, () => {
    const q = hitta(id);
    assert.match(q.t, /Hörnet \\\(A\\\) motsvarar \\\(D\\\), \\\(B\\\) motsvarar \\\(E\\\) och \\\(C\\\) motsvarar \\\(F\\\)/);
    const etiketter = [...q.t.matchAll(/font-style="italic"[^>]*>([A-F])<\/text>/g)].map((m) => m[1]).sort().join('');
    assert.strictEqual(etiketter, 'ABCDEF');
    assert.match(q.s, new RegExp(`sitter i hörnet \\\\\\(${x}\\\\\\), som motsvarar \\\\\\(${mot}\\\\\\)`));
    assert.match(q.s, /facit-rubrik/);
    assert.strictEqual(q.rättSvar, svar);
    assert.strictEqual(q.svarEnhet, '°');
  });
}
