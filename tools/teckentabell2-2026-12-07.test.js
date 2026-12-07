// Teckentabeller omgång 2 (2026-12-07), många med hela tabellen. Logg: agent/TECKENTABELL2_2026-12-07.md
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const vm = require('vm');

const c = {window: {}};
vm.runInNewContext(fs.readFileSync('uppgiftermato1.js', 'utf8'), c);
const bank = Object.values(c.window).find((v) => Array.isArray(v) && v.length > 100);
const nya = bank.filter((q) => q.tillagd === 'teckentabell 2 2026-12-07');
const MINUS = '−';

test('32 kort 3.1348–3.1379, varav minst 15 med hela tabellen', () => {
  assert.strictEqual(nya.length, 32);
  assert.deepStrictEqual(nya.map((q) => q.id).join(), Array.from({length: 32}, (_, i) => '3.' + (1348 + i)).join());
  const hela = nya.filter((q) => q.teckentabell.xFyll && q.teckentabell.rader.every((r) => !r.given));
  assert.ok(hela.length >= 15, hela.length);
  const niv = [1, 2, 3].map((n) => nya.filter((q) => q.traningsniva === n).length);
  assert.strictEqual(JSON.stringify(niv), JSON.stringify([8, 14, 10]));
  assert.ok(nya.filter((q) => q.omr === 'derivatan_och_grafen').length === 9);
});

test('tabellerna hänger ihop: längd, ordning, tecken och förlopp', () => {
  for (const q of nya) {
    const T = q.teckentabell, n = T.x.length;
    assert.strictEqual(q.svarstyp, 'teckentabell', q.id);
    for (let i = 1; i < n; i++) assert.ok(T.xVarde[i - 1] < T.xVarde[i], q.id);
    const tk = T.rader.find((r) => r.typ === 'tecken'), fl = T.rader.find((r) => r.typ === 'forlopp');
    for (const r of T.rader) assert.strictEqual(r.ratt.length, 2 * n + 1, q.id);
    for (let k = 0; k < 2 * n + 1; k++) {
      if (k % 2) assert.strictEqual(tk.ratt[k], '0', q.id);
      else assert.ok(['+', MINUS].includes(tk.ratt[k]), q.id);
      if (!fl) continue;
      if (k % 2 === 0) assert.strictEqual(fl.ratt[k], tk.ratt[k] === '+' ? '↗' : '↘', q.id);
      else {
        const v = tk.ratt[k - 1], h = tk.ratt[k + 1];
        assert.strictEqual(fl.ratt[k], v === h ? 'terrass' : v === '+' ? 'max' : 'min', q.id);
      }
    }
  }
});

test('stickprov: rätt tecken och extrempunkter', () => {
  const id = (x) => nya.find((q) => q.id === x).teckentabell;
  assert.strictEqual(id('3.1372').rader[1].ratt.join(' '), '↗ max ↘ min ↗');
  assert.strictEqual(JSON.stringify(id('3.1372').xVarde.map((v) => +v.toFixed(6))), JSON.stringify([0, 0.666667]));
  assert.strictEqual(id('3.1374').rader[1].ratt.join(' '), '↗ max ↘ terrass ↘ min ↗');
  assert.strictEqual(id('3.1379').rader[1].ratt.join(' '), '↘ terrass ↘ min ↗');
  assert.strictEqual(id('3.1362').rader[1].ratt.join(' '), '↘ min ↗ max ↘');
  assert.ok(id('3.1353').rader[0].given);
  for (const x of ['3.1368', '3.1369', '3.1377']) assert.strictEqual(id(x).xFyll, false, x);
});

test('regler: ingen accent i stället för prim, figurer har etikett, facit med svarsrad', () => {
  for (const q of nya) {
    for (const f of ['t', 's', 'ledtrad']) assert.ok(!String(q[f]).includes("\\'"), q.id + f);
    assert.match(q.s, /facit-svar/, q.id);
    assert.ok(!/\b(ungefär|alltså|vågrät|lodrät)\b/i.test(q.t + q.ledtrad), q.id);
    if (q.t.includes('<svg')) assert.match(q.t, /aria-label="/, q.id);
  }
});
