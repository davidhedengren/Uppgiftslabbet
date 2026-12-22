/* Kvalitetslyftet omgång 39: formler skrivs likadant överallt. Se tools/formler-lika-2026-12-22.py. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const ROT = path.join(__dirname, '..');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(ROT, f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter(u => !u.historisk); };
const FILER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const texter = u => [u.t, u.s, u.ledtrad, u.spelIntro, ...(u.spelDelar || []).flatMap(d => [d.t, d.fraga, d.s, d.ledtrad]), ...(u.alternativ || []).flatMap(a => [a.txt, a.kommentar])].filter(x => typeof x === 'string').join('\n').replace(/<svg[\s\S]*?<\/svg>/g, '');
const formler = u => [...texter(u).matchAll(/\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]/g)].map(m => m[1] ?? m[2]);
const sok = (f, rx) => bank(f).flatMap(u => formler(u).filter(m => rx.test(m)).map(m => `${f} ${u.id}: ${m.slice(0, 80)}`));

test('Integraler har ett litet mellanrum före dx', () => {
  assert.deepEqual(FILER.flatMap(f => sok(f, /\\int[\s\S]*[)\]}]\s*d[xt](?![A-Za-z{])/)), []);
});
test('Textindex skrivs med \\text, inte \\rm', () => {
  assert.deepEqual(FILER.flatMap(f => sok(f, /\\rm\b/)), []);
});
test('Decimaltal i formler har decimalkomma utan mellanrum', () => {
  assert.deepEqual(FILER.flatMap(f => sok(f, /\\(?:sin|cos|tan)(?:\^\{-1\})?\(-?\d+,\d/)), []);
});
test('Pendeln: trådens kraft heter F_s i 5.128', () => {
  assert.doesNotMatch(bank('uppgifter').find(u => u.id === '5.128').s, /S = mg/);
});
test('Rätt svar är fortfarande ett av alternativen', () => {
  const fel = [];
  for (const f of FILER) for (const u of bank(f)) if (Array.isArray(u.alternativ) && typeof u.rättSvar === 'string' && /\\\(/.test(u.rättSvar) && !u.alternativ.some(a => a.txt === u.rättSvar)) fel.push(f + ' ' + u.id);
  assert.deepEqual(fel, []);
});
