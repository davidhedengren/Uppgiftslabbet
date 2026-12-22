/* Kvalitetslyftet omgång 38: figurernas beskrivningar är svenska meningar, inte kodord. Se tools/etiketter-och-smafel-2026-12-22.py. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const ROT = path.join(__dirname, '..');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(ROT, f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter(u => !u.historisk); };
const FILER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];

test('Kraftfigurerna i 4.400–4.424 beskrivs med hela meningar', () => {
  const fel = [];
  for (const u of bank('uppgifter')) if (/^4\.4(0\d|1\d|2[0-4])$/.test(u.id)) for (const m of (u.t + u.s).matchAll(/aria-label="([^"]*)"/g)) if (!/\s/.test(m[1])) fel.push(u.id + ' ' + m[1]);
  assert.deepEqual(fel, []);
});
test('Personen i hissen står på en våg', () => {
  for (const id of ['4.406', '4.412']) { const u = bank('uppgifter').find(x => x.id === id); assert.match(u.t, /våg på golvet i en hiss/); assert.doesNotMatch(u.t, /cy="125" r="20"/); }
});
test('Negativa tal skrivs med minustecken i Ma1:s tallinjefrågor', () => {
  assert.deepEqual(bank('uppgifterma1').filter(u => /<strong>-\d/.test(u.t)).map(u => u.id), []);
});
test('Vanliga stavfel finns inte i bankerna', () => {
  const rx = /(?<![\p{L}])(faktoren|ampermeter|hangande|nedanstående|ovanstående|samtliga|vart och en|ett flertal)(?![\p{L}])/iu;
  assert.deepEqual(FILER.flatMap(f => bank(f).filter(u => rx.test(JSON.stringify([u.t, u.s, u.ledtrad]).replace(/<[^>]+>/g, ' '))).map(u => f + ' ' + u.id + ' ' + JSON.stringify([u.t, u.s, u.ledtrad]).match(rx)[0])), []);
});
