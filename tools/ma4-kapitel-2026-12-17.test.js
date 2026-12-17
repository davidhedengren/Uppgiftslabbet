'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const ctx = vm.createContext({window: {}});
for (const fil of ['strukturmato2.js', 'uppgiftermato2.js']) {
  vm.runInContext(fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'), ctx);
}
const {BANKMATO2: bank, OMRMATO2: omr} = ctx.window;

test('Alla Ma4-uppgifter har ett område i det angivna kapitlet', () => {
  assert.ok(bank.length > 0);
  const saknas = bank.filter(q => !Object.hasOwn(omr[q.kap] ?? {}, q.omr));
  assert.deepEqual(Array.from(saknas, q => [q.id, q.kap, q.omr]), []);
});

test('Kvot- och produktregeln ligger i Derivata med bevarade id:n och delkort', () => {
  for (const [id, område, antal] of [['2.586', 'kvotregeln', 3], ['2.587', 'produktregeln', 4]]) {
    const q = bank.find(q => q.id === id);
    assert.ok(q, id);
    assert.equal(q.kap, 3);
    assert.equal(q.omr, område);
    assert.equal(q.spelDelning, 'deluppgifter');
    assert.equal(q.spelDelar.length, antal);
    for (const del of q.spelDelar) {
      const innehåll = del.s.slice('<div class="facit-v2 facit-stegvis">'.length, -'</div>'.length);
      assert.ok(q.s.includes(innehåll), id + del.etikett);
      assert.match(del.s, /class="facit-svar"/);
      assert.match(del.s, område === 'kvotregeln' ? /Kvotregeln/ : /Produktregeln/);
      assert.equal((del.s.match(/<li>/g) ?? []).length, (del.s.match(/class="facit-rubrik"/g) ?? []).length);
    }
    for (const kort of [q, ...q.spelDelar]) {
      assert.equal(kort.miniräknare ?? q.miniräknare, true);
      assert.equal(kort.geogebra ?? q.geogebra, false);
    }
  }
});
