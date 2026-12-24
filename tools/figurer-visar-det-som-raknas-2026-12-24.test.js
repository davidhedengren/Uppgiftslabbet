// Kvalitetslyftet omgång 222: facitfigurer upprepar inte frågans figur, vektorer har pil och vinkelbågar börjar vid en linje.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const FILER = { fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2' };
const kort = Object.entries(FILER).flatMap(([kurs, fil]) => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', `${fil}.js`), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter((q) => !q.historisk).map((q) => [kurs, q]);
});
const svgar = (s) => String(s || '').match(/<svg[\s\S]*?<\/svg>/g) || [];
const bild = (s) => s.replace(/^<svg[^>]*>/, '');
const hitta = (kurs, id) => kort.find(([k, q]) => k === kurs && q.id === id)[1];

test('facitfiguren är inte frågans figur en gång till', () => {
  const fel = kort.filter(([, q]) => {
    const fraga = new Set(svgar(q.t).map(bild));
    return svgar(q.s).some((s) => fraga.has(bild(s)));
  }).map(([kurs, q]) => `${kurs} ${q.id}`);
  assert.deepEqual(fel, ['matf1 3.48']);
});

test('gatlyktans ljusstråle går precis över personens huvud (Matf1 3.68)', () => {
  for (const s of [...svgar(hitta('matf1', '3.68').t), ...svgar(hitta('matf1', '3.68').s)]) {
    assert.match(s, /<line x1="90" y1="55" x2="304\.3" y2="185"/);
    assert.match(s, /<circle cx="240" cy="153" r="7"/);
  }
});

test('vektorer i Ma1 har pil över bokstaven i figuren', () => {
  const fel = [];
  for (const [kurs, q] of kort) {
    if (kurs !== 'ma1' || !/\\vec/.test(q.t)) continue;
    for (const s of svgar(q.t)) {
      const bokstaver = [...s.matchAll(/<text[^>]*>[abcduvw](?: = \([^<]*)?<\/text>/g)].length;
      const pilar = (s.match(/m-3 -3 l3 3 l-3 3/g) || []).length;
      if (pilar < bokstaver) fel.push(q.id);
    }
  }
  assert.deepEqual(fel, []);
});

test('formler i figurerna har mellanslag runt likhetstecknet', () => {
  const fel = kort.flatMap(([kurs, q]) => svgar(`${q.t}${q.s || ''}`).flatMap((s) => [...s.matchAll(/<text\b[^>]*>([^<]*)</g)]
    .filter((m) => /\S=|=\S/.test(m[1]) && !m[1].startsWith('=')).map((m) => `${kurs} ${q.id}: ${m[1]}`)));
  assert.deepEqual(fel, []);
});

test('vinkeln räknas från en ritad linje', () => {
  for (const [kurs, id] of [['fy1', '4.68'], ['fy2', '1.39'], ['fy2', '1.61']]) assert.match(svgar(hitta(kurs, id).t)[0], /stroke-dasharray="5 4"/, id);
});
