/* Kvalitetslyftet omgång 213: figurens beskrivning berättar vad figuren visar, och tre figurer är inte längre
   ritade precis i det läge som eleven ska räkna fram. Se figurbeskrivningar-2- och figurer-utan-svaret-2026-12-24.py. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const ROT = path.join(__dirname, '..');
const FILER = {fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2'};
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(ROT, f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const B = Object.fromEntries(Object.entries(FILER).map(([k, f]) => [k, new Map(bank(f).map(q => [q.id, q]))]));
const texter = x => typeof x === 'string' ? [x] : x && typeof x === 'object' ? Object.values(x).flatMap(texter) : [];
const figurer = q => texter(q).flatMap(t => [...t.matchAll(/<svg[\s\S]*?<\/svg>/g)].map(m => m[0]));
const etikett = s => (s.slice(0, s.indexOf('>')).match(/ aria-label="([^"]*)"/) || [])[1];

test('Beskrivningarna i textfilen står i bankerna', () => {
  for (const rad of fs.readFileSync(path.join(__dirname, 'figurbeskrivningar-2-2026-12-24.txt'), 'utf8').trim().split(/\r?\n/)) {
    const i = rad.indexOf(' | '), [kurs, id] = rad.slice(0, i).split(' ');
    assert.ok(figurer(B[kurs].get(id)).some(s => etikett(s) === rad.slice(i + 3)), `${kurs} ${id}`);
  }
});

test('Ingen figur i en fråga beskrivs bara med figurens sort', () => {
  const fel = [];
  for (const k in B) for (const q of B[k].values()) {
    if (q.historisk) continue;
    for (const s of figurer(q.t)) if (/^(Graf|Grafen|Graf till f|Enhetscirkel|Koordinatsystem|tallinje|Tallinje|Diagram|Punktdiagram|Cirkelsektor|Rätvinklig triangel|Triangel|Rektangel|Tabell)\.?$/i.test(etikett(s) || '')) fel.push(`${k} ${q.id}: ${etikett(s)}`);
  }
  assert.deepEqual(fel, []);
});

test('Figurerna till 3.558, 3.728 och Ma4 2.138 visar inte svaret', () => {
  const a = figurer(B.mato1.get('3.558').t)[0];
  assert.match(a, /<rect x="160\.9" y="52\.4" width="98\.2" height="137\.4"/); // bredd 2, höjd 8 som i frågan
  assert.match(figurer(B.mato1.get('3.728').t)[0], /M 195\.3 172\.6 L 268\.9 172\.6 L 268\.9 114\.6 Z/); // a = 1,5
  assert.match(figurer(B.mato2.get('2.138').t)[0], /M 108\.4 250\.0 108\.4 180\.0 289\.6 180\.0/); // x = 2,4
  assert.match(B.fy1.get('3.226').t, /Två bilar/);
  assert.match(B.fy1.get('3.140').t, /raketslädes acceleration/);
});
