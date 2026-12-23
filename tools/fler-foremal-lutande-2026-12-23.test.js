// Omgång 142: fler föremål än lådor och klossar i lutande plan och Newtons andra lag.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const w = {};
new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgifter.js'), 'utf8'))(w);
const text = (s) => (s || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();

test('Högst en fjärdedel av korten börjar med en låda eller en kloss', () => {
  for (const omr of ['lutande_plan', 'newton2']) {
    const kort = w.BANK.filter((q) => q.omr === omr && !q.historisk);
    const lador = kort.filter((q) => /^En (låda|kloss)\b/.test(text(q.t)));
    assert.ok(lador.length * 4 <= kort.length, `${omr}: ${lador.length} av ${kort.length}`);
  }
});

test('Samma föremål i fråga, facit och ledtråd', () => {
  const ids = [...new Set(fs.readFileSync(path.join(__dirname, 'fler-foremal-lutande-2026-12-23.txt'), 'utf8').split('\n').map((r) => r.split(' | ')[0]).filter((x) => /^\d/.test(x)))];
  assert.equal(ids.length, 37);
  for (const id of ids) {
    const q = w.BANK.find((k) => k.id === id);
    const hel = ['t', 's', 'ledtrad', 'spelIntro', 'spelDelar', 'alternativ'].map((f) => text(JSON.stringify(q[f] || ''))).join(' ');
    assert.doesNotMatch(hel, /(?<!\p{L})(låda|lådan|lådans|kloss|klossen|klossens)(?!\p{L})/iu, id);
  }
});
