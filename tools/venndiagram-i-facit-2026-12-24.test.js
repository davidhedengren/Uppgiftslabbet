// Kvalitetslyftet omgång 220: varje deluppgift om venndiagram har sin egen figur i facit, och facitfigurerna är beskrivna.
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
const figurer = (s) => String(s || '').match(/<svg[\s\S]*?<\/svg>/g) || [];
const hitta = (kurs, id) => kort.find(([k, q]) => k === kurs && q.id === id)[1];

// Räknar vilka områden som är fyllda genom att följa ritordningen.
function fyllda(svg) {
  const cirklar = {};
  for (const m of svg.matchAll(/<clipPath id="\w+([ABC])"[^>]*><circle cx="(\d+)" cy="(\d+)" r="(\d+)"/g)) cirklar[m[1]] = m.slice(2).map(Number);
  const inne = (p, [x, y, r]) => (p[0] - x) ** 2 + (p[1] - y) ** 2 < r * r;
  const ritat = svg.slice(svg.indexOf('</defs>'), svg.indexOf('fill="none"'));
  const lager = [...ritat.matchAll(/((?:<g clip-path="url\(#\w+[ABC]\)">)*)<(rect|circle) ([^>]*) fill="(white|#E7B07A)"\/>/g)].map((m) => ({
    klipp: [...m[1].matchAll(/([ABC])\)"/g)].map((x) => x[1]),
    c: m[2] === 'circle' ? m[3].match(/\d+/g).map(Number) : null,
    pa: m[4] !== 'white',
  }));
  const ut = new Set();
  for (let x = 20; x < 400; x += 3) {
    for (let y = 20; y < 240; y += 3) {
      const var_ = Object.keys(cirklar).filter((n) => inne([x, y], cirklar[n])).join('') || 'U';
      let pa = false;
      for (const l of lager) if ((!l.c || inne([x, y], l.c)) && l.klipp.every((n) => inne([x, y], cirklar[n]))) pa = l.pa;
      if (pa) ut.add(var_);
    }
  }
  return [...ut].sort().join(' ');
}

const OMRADEN = {
  1.05: ['AB ABC', 'A AB ABC AC BC C', 'A AC'],
  1.07: ['A AB ABC AC B BC', 'AB ABC AC', 'AB ABC B BC C U', 'B BC C'],
  1.14: ['A', 'U'],
  1.115: ['AB', 'A AB B', 'U'],
  1.161: ['AB', 'A', 'U'],
  1.166: ['AB AC BC', 'A AB ABC AC B BC C'],
};

test('rätt område är markerat i varje deluppgift', () => {
  for (const [id, svar] of Object.entries(OMRADEN)) {
    const q = hitta('matf1', id);
    assert.deepEqual(figurer(q.s).map(fyllda), svar, id);
    (q.spelDelar || []).forEach((d, i) => assert.deepEqual(figurer(d.s).map(fyllda), [svar[i]], `${id} del ${i + 1}`));
  }
});

test('samma facitfigur upprepas bara där delarna bygger på samma figur', () => {
  const upprepade = kort.filter(([, q]) => {
    const f = figurer(q.s).map((s) => s.replace(/id="[^"]*"|url\([^)]*\)/g, ''));
    return new Set(f).size < f.length;
  }).map(([kurs, q]) => `${kurs} ${q.id}`);
  assert.deepEqual(upprepade.sort(), ['fy1 3.17', 'fy1 3.747', 'fy1 4.912', 'fy1 5.641']);
});

test('facitfigurerna har en beskrivning som säger vad de visar', () => {
  const tunna = kort.flatMap(([kurs, q]) => figurer(q.s).map((s) => (s.match(/aria-label="([^"]*)"/) || [])[1] || '')
    .filter((a) => /^Facit|punktmodell$|Rutnät för avläsning|i lösningen$|^Venn-/.test(a)).map((a) => `${kurs} ${q.id}: ${a}`));
  assert.deepEqual(tunna, []);
});

test('asymptoter och maximipunkt är inritade i Ma4', () => {
  assert.match(figurer(hitta('mato2', '2.14').s)[0], /\(2, ln 2 − 1\)/);
  for (const id of ['2.265', '2.268']) assert.match(figurer(hitta('mato2', id).s)[0], />x = 1</);
});
