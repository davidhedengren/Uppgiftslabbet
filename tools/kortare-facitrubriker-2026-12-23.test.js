// Omgång 70: rubriken i facit har lagen eller formeln, inte hela resonemanget.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const rubriker = (fil) => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'))(w);
  return Object.values(w)[0].flatMap((q) => [...(q.s || '').matchAll(/<p class="facit-rubrik">([\s\S]*?)<\/p>/g)].map((m) => [q.id, m[1]]));
};
const utan = (lista, re) => assert.deepEqual([...new Set(lista.filter(([, r]) => re.test(r)).map(([id]) => id))], []);

test('Fy1: korta rubriker för vektoraddition, jämvikt och tippgräns', () => {
  const r = rubriker('uppgifter.js');
  utan(r, /Vektoraddition komposantvis/);
  utan(r, /Newtons första lag: konstant hastighet ger \\\(F_\{\\text\{res\}\}=0\\\):/);
  utan(r, /Tippgräns: tyngdpunkten rakt över kanten, \\\(/);
  utan(r, /, med höjdminskningen/);
});

test('Ma3c: målfunktionen beräknas i hörnen', () => {
  const r = rubriker('uppgiftermato1.js');
  utan(r, /En linjär målfunktion får sitt största och minsta värde i ett hörn: beräkna/);
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'))(w);
  utan(Object.values(w)[0].map((q) => [q.id, q.s || '']), /\bZ\(\d+;\d+\)/);
});
