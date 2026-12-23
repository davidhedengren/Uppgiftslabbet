/* Kvalitetslyftet omgång 133: Ma3c-kort med samma skelett får var sitt sammanhang. Se tools/rektanglar-med-sammanhang-2026-12-23.py. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '../uppgiftermato1.js'), 'utf8'))(w);
const alla = w.BANKMATO1.filter(q => !q.historisk);
const skelett = s => (s || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ').replace(/\\\([\s\S]*?\\\)/g, '§').replace(/[\d \u00a0,]*\d/g, '#').replace(/\s+/g, ' ').trim();

test('Högst två kort har samma text om en leksaksbil, ett flöde eller en rektangel med given omkrets', () => {
  const G = {};
  for (const q of alla) if (/leksaksbil|flöde|^(?:<p>)?En rektangel har omkretsen/.test(q.t)) (G[skelett(q.t)] ??= []).push(q.id);
  assert.deepEqual(Object.values(G).filter(x => x.length > 2), []);
});

test('Svaren är oförändrade', () => {
  const svar = { '3.341': 49, '2.689': 12, '3.897': 36, '3.918': 144, '3.935': 196, '3.342': 32, '3.904': 4, '3.1024': 8, '3.1037': 6, '3.1014': 10, '3.1100': 14 };
  for (const [id, v] of Object.entries(svar)) assert.equal(alla.find(q => q.id === id).rättSvar, v, id);
});
