/* Kvalitetslyftet omgång 123: andra sammanhang än hagar, och rätt enhet vid svarsrutan.
   Se tools/nya-sammanhang-hagar-2026-12-23.py. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const ROT = path.join(__dirname, '..');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(ROT, f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const FILER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const ma3 = bank('uppgiftermato1'), Q = id => ma3.find(q => q.id === id);

test('Högst en Ma3c-uppgift frågar efter största arean med 40 m stängsel mot en vägg', () => {
  const lika = ma3.filter(q => /hage/.test(q.t) && /40 m (?:stängsel|staket)/.test(q.t) && q.rättSvar === 200).map(q => q.id);
  assert.ok(lika.length <= 1, lika.join(' '));
});

test('De nya talen ger svaren', () => {
  const storst = (f, b) => { let m = -1; for (let x = 0; x <= b; x += 0.01) m = Math.max(m, f(x)); return Math.round(m * 100) / 100; };
  assert.equal(Q('3.1065').rättSvar, storst(x => x * (72 - 2 * x), 36));
  assert.equal(Q('3.1265').rättSvar, storst(x => x * (36 - 2 * x), 18));
  assert.equal(Q('3.1458').rättSvar, storst(x => x * (56 - 2 * x), 28));
  assert.equal(Q('2.1915').rättSvar, -storst(x => 100 - (x ? 2 * x + 392 / x : 1e9), 50) + 100);
});

test('En area har en areaenhet vid svarsrutan', () => {
  assert.equal(Q('3.1065').svarEnhet, 'm²');
});

test('Ord och frågor är hela', () => {
  const fel = [];
  for (const f of FILER) for (const q of bank(f)) {
    if (/hagans/.test(JSON.stringify(q))) fel.push(f + ' ' + q.id + ' hagans');
    if (/<p>(?:Konstanten|Funktionen) \\\((?:(?!\\\)).)*\\\)(?:, \\\((?:(?!\\\)).)*\\\))?\.<\/p>/.test(q.t || '')) fel.push(f + ' ' + q.id + ' ofullständig mening');
  }
  assert.deepEqual(fel, []);
});

test('Skriptet är inkört', () => {
  const py = fs.readFileSync(path.join(__dirname, 'nya-sammanhang-hagar-2026-12-23.py'), 'utf8');
  assert.match(py, /uteservering/);
  for (const [id, ord] of [['3.343', 'fönster'], ['3.345', 'uteservering'], ['3.885', 'isbana'], ['3.385', 'parkering'], ['3.1065', 'badplats'], ['3.1265', 'museum'], ['3.1458', 'konsert'], ['3.1514', 'loppis'], ['3.1521', 'mässa'], ['2.1915', 'fasad']])
    assert.ok(Q(id).t.includes(ord), id);
});
