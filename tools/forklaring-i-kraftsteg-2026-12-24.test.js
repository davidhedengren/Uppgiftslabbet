// Kvalitetslyftet omgång 253–255: kraftstegen i Fysik 1 säger vilka krafter som är med innan siffrorna sätts in.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const w = {};
new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgifter.js'), 'utf8'))(w);
const bank = Object.values(w).find(Array.isArray).filter(q => !q.historisk);
const rader = fs.readFileSync(path.join(__dirname, 'forklaring-i-kraftsteg-2026-12-24.txt'), 'utf8')
  .split(/\r?\n/).filter(r => r.trim() && !r.startsWith('#'))
  .map(r => { const [nyckel, text] = r.split(' | '); const [id, steg] = nyckel.split(' '); return { id, steg: +steg, text }; });

test('förklaringarna står mellan rubrik och uträkning, i delkortet och i hela kortet', () => {
  const fel = [];
  for (const { id, text } of rader) {
    const [, kort, del] = id.match(/^(\d+\.\d+)([a-z]?)$/);
    const q = bank.find(x => x.id === kort);
    const finns = html => ['<div class="facit-matte">', '</li>'].some(slut => html.includes(`</p><p>${text}</p>${slut}`));
    if (!finns(q.s)) fel.push(id);
    if (del && !finns(q.spelDelar.find(d => d.etikett === del).s)) fel.push(id + ' del');
  }
  assert.deepEqual(fel, []);
});

test('steget "Hela systemet" går aldrig direkt från rubrik till siffror', () => {
  const fel = [];
  for (const q of bank) for (const x of [q, ...(q.spelDelar || [])]) {
    if (/<p class="facit-rubrik">Hela systemet(?:(?!<\/p>)[\s\S])*<\/p><div class="facit-matte">/.test(x.s || '')) fel.push(q.id + (x.etikett || ''));
  }
  assert.deepEqual(fel, []);
});

test('rubrikerna nämner det föremål som frågan handlar om', () => {
  const fel = [];
  for (const [id, ord] of [['4.63', 'vikten'], ['4.212', 'vikten'], ['4.341', 'vikten'], ['4.489', 'planet'], ['4.614', 'lådan'],
    ['4.616', 'lådan'], ['4.620', 'lådan'], ['4.807', 'hissen'], ['3.717', 'planet'], ['4.1191', 'planet'], ['4.1443', 'planet'], ['4.1451', 'planet']]) {
    const q = bank.find(x => x.id === id);
    for (const [, rubrik] of q.s.matchAll(/<p class="facit-rubrik">([\s\S]*?)<\/p>/g)) if (rubrik.includes(ord)) fel.push(`${id}: ${rubrik}`);
  }
  assert.deepEqual(fel, []);
});
