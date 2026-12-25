/* Kvalitetslyftet omgång 271: samma antal siffror där mellanresultatet räknas fram som där det används. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const bank = (f) => { const window = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f), 'utf8'))(window); return Object.values(window).find(Array.isArray); };
test('Mellanresultaten i 14 facit står med de siffror som används i nästa steg', () => {
  const krav = {
    'uppgifter.js': {'3.79': ['2{,}787', 2], '5.29': ['132{,}57', 2], '5.156': ['1{,}535', 2], '5.639': ['13{,}89', 2], '8.138': ['0{,}01636', 3], '9.32': ['0{,}52818', 2]},
    'uppgifter2.js': {'1.63': ['2{,}585', 3], '1.98': ['942{,}5', 2], '1.140': ['2{,}359', 2], '2.40': ['1{,}0009995', 2], '5.20': ['2{,}5445', 2], '6.9': ['907{,}1', 2]},
    'uppgifterma1.js': {'3.436': ['2{,}885', 2], '3.437': ['3{,}684', 2]},
  };
  for (const [f, kort] of Object.entries(krav)) {
    const B = bank(f);
    for (const [id, [tal, antal]] of Object.entries(kort)) {
      const n = B.find((q) => q.id === id).s.split(tal).length - 1;
      assert.ok(n >= antal, `${f} ${id}: ${tal} står ${n} gånger`);
    }
  }
});
