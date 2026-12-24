// Kvalitetslyftet omgång 218: figuren använder samma siffror och enheter som texten, har jämna skalor och avslöjar inte lösningen.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const FILER = { fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2' };
const SVG = /<svg[\s\S]*?<\/svg>/g;
const MATT = /(\d+(?:,\d+)?)[ \u00a0]?(m\/s²|m\/s|km\/h|kg|cm|mm|dm|km|m|N|V|A|Ω|°C|kPa|s|W|J|liter|g|min|h)(?![\wåäö²³/])/g;
const kort = Object.entries(FILER).flatMap(([kurs, fil]) => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', `${fil}.js`), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter((q) => !q.historisk).map((q) => [kurs, q]);
});
const hitta = (kurs, id) => kort.find(([k, q]) => k === kurs && q.id === id)[1];
const texter = (svg) => [...svg.matchAll(/<text\b[^>]*>([^<]*)/g)].map((m) => m[1].trim());
const varde = (s) => Number(s.replace(/−/g, '-').replace(',', '.'));

test('ett mått har lika många siffror i figuren som i texten', () => {
  const fel = [];
  for (const [kurs, q] of kort) {
    const figurer = q.t.match(SVG);
    if (!figurer) continue;
    const ren = q.t.replace(SVG, ' ').replace(/<[^>]+>/g, ' ').replace(/\{,\}/g, ',').replace(/\\,|\\ |&nbsp;/g, ' ')
      .replace(/\\(?:mathrm|text)\s*\{([^{}]*)\}/g, '$1').replace(/\\[()]/g, '');
    const iText = [...ren.matchAll(MATT)];
    for (const t of figurer.flatMap(texter)) {
      for (const m of t.matchAll(MATT)) {
        const samma = iText.filter((x) => x[2] === m[2] && varde(x[1]) === varde(m[1]));
        if (samma.length && !samma.some((x) => x[1] === m[1])) fel.push(`${kurs} ${q.id}: ${m[0]} i figuren, ${samma[0][0]} i texten`);
      }
    }
  }
  assert.deepEqual(fel, []);
});

test('figurerna skriver liter, inte l eller L', () => {
  const fel = kort.flatMap(([kurs, q]) => `${q.t}${q.s || ''}`.match(SVG)?.flatMap(texter)
    .filter((t) => /\d l(?:\/min)?$|\((?:l|L)(?:\/min)?\)/.test(t)).map((t) => `${kurs} ${q.id}: ${t}`) || []);
  assert.deepEqual(fel, []);
});

test('tangentfigurerna i Matf1 har jämna tal på y-axeln', () => {
  for (const id of ['3.26', '3.116', '3.280', '3.281', '3.328', '3.329']) {
    const y = [...hitta('matf1', id).t.matchAll(/<text x="48" y="[\d.]+" text-anchor="end">([^<]+)</g)].map((m) => varde(m[1]));
    assert.ok(y.length >= 3, id);
    y.slice(1).forEach((v, i) => assert.ok(Math.abs(v - y[i] - (y[1] - y[0])) < 1e-9, id));
    y.forEach((v) => assert.ok(Math.abs(v / (y[1] - y[0]) - Math.round(v / (y[1] - y[0]))) < 1e-9, `${id}: ${v}`));
  }
});

test('asymptoterna är inritade i facit till Ma4 2.264 och 2.267', () => {
  for (const id of ['2.264', '2.267']) assert.ok(hitta('mato2', id).s.match(SVG).some((s) => s.includes('stroke-dasharray')), id);
});

test('båten i Matf1 3.100 rör sig mot kajen', () => {
  const q = hitta('matf1', '3.100');
  for (const s of `${q.t}${q.s}`.match(SVG)) {
    const pil = s.match(/<line x1="(\d+)" y1="177" x2="(\d+)"/);
    assert.ok(Number(pil[2]) > Number(pil[1]));
  }
});

test('frågefigurerna i Matf1 säger inte lösningens idé', () => {
  const alla = kort.filter(([k]) => k === 'matf1').flatMap(([, q]) => (q.t.match(SVG) || []).flatMap(texter)).join('\n');
  assert.doesNotMatch(alla, /Värsta fallet|Två val per element|alltså med 15|möjliga rester|konstant volym|spelar roll i vilken bil/);
});
