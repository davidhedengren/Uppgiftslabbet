// Felrapporter 2026-12-08 18:17. Logg: agent/FELRAPPORTER_2026-12-08_1817.md
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const vm = require('vm');

function bank(fil, namn) {
  const c = {window: {}};
  vm.runInNewContext(fs.readFileSync(fil, 'utf8'), c);
  return c.window[namn];
}
const ma2 = bank('uppgifterma2.js', 'BANKMA2');
const ma3 = bank('uppgiftermato1.js', 'BANKMATO1');
const hitta = (b, id) => b.find((u) => u.id === id);

test('Ma2 2.569: uttrycket godtas med och utan A= och cm², facit svarar med uttrycket', () => {
  const q = hitta(ma2, '2.569');
  assert.strictEqual(q.svarstyp, 'uttryck');
  assert.strictEqual(q.rättSvar, 'x*(x+3)');
  assert.strictEqual(q.svarFormat, 'uttryck');
  assert.strictEqual(q.svarEnhet, 'cm²');
  assert.match(q.t, /Teckna ett uttryck för rektangelns area\./);
  assert.match(q.s, /Arean är \\\(x\(x\+3\)\\\) cm², (?:alltså|det vill säga) \\\(x\^2\+3x\\\) cm²/);
  assert.doesNotMatch(q.s, /facit-svar[^]*A=/);
});

test('Ma2 1.1133: frågan säger att formeln gäller volymen som finns kvar', () => {
  const q = hitta(ma2, '1.1133');
  assert.strictEqual(q.rättSvar, 'V=2500-40t');
  assert.strictEqual(q.svarFormat, 'uttryck');
  assert.match(q.t, /Skriv en formel för volymen \\\(V\\\) liter vatten som finns kvar i tanken efter \\\(t\\\) minuter\./);
  assert.match(q.s, /Linjär funktion: \\\(V=kt\+m\\\)/);
  assert.doesNotMatch(q.s, /Startvärdet är m och/);
});

test('Ma3 3.116: figur, namngivna sidor och etiketter som säger vilken sida som är vilken', () => {
  const q = hitta(ma3, '3.116');
  assert.deepStrictEqual([...q.rättSvar], [13, 26]);
  assert.strictEqual(q.svarsstruktur, 'ordnad');
  assert.deepStrictEqual([...q.svarEtiketter], ['x (sidorna ut från väggen)', 'y (sidan parallell med väggen)']);
  assert.match(q.t, /<svg[^]*vägg[^]*<\/svg>/);
  assert.match(q.t, /längden \\\(x\\\) av sidorna som går ut från väggen och längden \\\(y\\\) av sidan som är parallell med väggen/);
  for (const r of [/Stängselvillkoret: \\\(2x\+y=52\\\)/, /Arean: \\\(A=x\\cdot y\\\)/, /A'\(x\)=0/, /A''\(x\)=-4/]) {
    assert.match(q.s, r);
  }
  // Kontroll av svaret: x = 13 ger största arean med 2x + y = 52.
  const A = (x) => x * (52 - 2 * x);
  assert.ok(A(13) > A(12.9) && A(13) > A(13.1));
  assert.strictEqual(52 - 2 * 13, 26);
});

test('Ma3 4.189: figuren har mörk färg, tjockare linjer och större text; svaren i valfri ordning', () => {
  const q = hitta(ma3, '4.189');
  assert.doesNotMatch(q.t, /currentColor/);
  assert.match(q.t, /stroke="#172b3a"/);
  const bredder = [...q.t.matchAll(/stroke-width="([\d.]+)"/g)].map((m) => +m[1]);
  assert.ok(Math.min(...bredder) >= 2, String(bredder));
  const storlek = [...q.t.matchAll(/font-size="(\d+)"/g)].map((m) => +m[1]);
  assert.ok(Math.min(...storlek) >= 15, String(storlek));
  assert.deepStrictEqual([...q.rättSvar], [45, 225]);
  assert.strictEqual(q.svarsstruktur, 'mängd');
});
