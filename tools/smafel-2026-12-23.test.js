const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const path = require('path');
const las = f => fs.readFileSync(path.join(__dirname, '..', f), 'utf8');
function bank(fil) {
  const w = {};
  new Function('window', las(fil))(w);
  const b = Object.values(w)[0];
  return new Map((b.uppgifter || b).map(q => [q.id, q]));
}

test('en integrals gränser hamnar inte i integrandens bråk', () => {
  for (const f of ['uppgifter.js', 'uppgifter2.js', 'uppgifterma1.js', 'uppgiftermatf1.js', 'uppgiftermato1.js', 'uppgiftermato2.js'])
    assert.doesNotMatch(las(f), /\\\\(?:int|sum|lim)_\\\\d?frac/, f);
  const q = bank('uppgiftermato2.js').get('3.226');
  assert.ok(q.t.includes('\\int_1^e\\dfrac{5}{x}\\,dx'));
  assert.equal(q.rättSvar[2], 5);
  assert.match(q.spelDelar[2].s, /<\/strong> 5</);
  assert.ok(q.spelDelar[2].fraga.includes('\\int_1^e\\dfrac{5}{x}\\,dx'));
});

test('ledtråden i Ma4 1.122 frågar efter rätt höjd på enhetscirkeln', () => {
  assert.doesNotMatch(bank('uppgiftermato2.js').get('1.122').ledtrad, /−1/);
});

test('sannolikheterna i Ma1 5.463 är matematik', () => {
  const q = bank('uppgifterma1.js').get('5.463');
  assert.doesNotMatch(JSON.stringify(q), /P\(inte A\)/);
  assert.equal(q.alternativ.filter(a => a.ratt).length, 1);
});

test('koordinater har inte decimalkomma', () => {
  for (const f of ['uppgifterma1.js', 'uppgiftermatf1.js', 'uppgiftermato1.js', 'uppgiftermato2.js'])
    assert.doesNotMatch(las(f), /\\\\\(\(-?\d+\{,\}-?\d+\)\\\\\)/, f);
});
