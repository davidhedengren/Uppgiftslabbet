// Omgång 322: svarsraderna i Fy2 svarar på frågan med en naturlig mening.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('node:fs');
const path = require('node:path');

const w = {};
new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgifter2.js'), 'utf8'))(w);
const bank = Object.values(w).find(Array.isArray).filter(q => !q.historisk);
const svar = s => [...String(s || '').matchAll(/<p class="facit-svar"><strong>Svar:<\/strong> ([\s\S]*?)<\/p>/g)].map(m => m[1]);
const alla = bank.flatMap(q => [q.s, ...(q.spelDelar || []).map(d => d.s)].flatMap(svar).map(s => [q.id, s]));

test('svaren har inga avklippta formuleringar', () => {
  const fel = alla.filter(([, s]) => /^Den (?:rörelseenergin|farten|kraften|spänningen|strömmen) |utan enhet|massekvivalent|^(?:Jorden|Laboratoriet|Romulanerna) mäter (?:cirka )?[\d,]+ (?!år yngre)(?:h|m|min)\.|vanliga egenlängd/.test(s));
  assert.deepEqual(fel.filter(([id]) => id !== '6.10'), []);
});

test('gammafaktorn anges med namn när frågan bara gäller den', () => {
  const fel = alla.filter(([, s]) => /^\\\(\\gamma[^)]*\\\)\.?$/.test(s));
  assert.deepEqual(fel.filter(([id]) => id !== '6.56'), []);
});

test('svaret säger vad storheten är, inte vad den måste vara, när frågan gäller värdet', () => {
  for (const id of ['3.367', '6.13']) assert.ok(!/måste|behöver/.test(svar(bank.find(q => q.id === id).s)[0]), id);
});
