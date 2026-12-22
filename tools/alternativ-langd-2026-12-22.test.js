// Rätt alternativ ska inte avslöjas av längden (kvalitetslyftet omgång 31).
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const rot = path.join(__dirname, '..');
const KURSER = { fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2' };
const bank = kurs => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(rot, KURSER[kurs] + '.js'), 'utf8'))(w);
  return Object.values(w).find(Array.isArray);
};
const text = h => String(h ?? '').replace(/<[^>]+>/g, ' ')
  .replace(/\\(?:text|mathrm|operatorname|dfrac|frac|cdot|prime|circ)|[\\{}^()]/g, '').replace(/\s+/g, ' ').trim();
const kort = kurs => bank(kurs).filter(q => !q.historisk).flatMap(q => [q, ...(q.spelDelar || [])]
  .filter(d => Array.isArray(d.alternativ) && typeof d.alternativ[0] === 'object')
  .map(d => ({ id: q.id + (d === q ? '' : d.etikett), d })));

test('ett långt rätt alternativ är inte mycket längre än de andra', () => {
  const fel = [];
  for (const kurs of Object.keys(KURSER)) for (const { id, d } of kort(kurs)) {
    if (d.alternativ.length < 3 || d.alternativ.filter(a => a.ratt).length !== 1) continue;
    const ratt = text(d.alternativ.find(a => a.ratt).txt).length;
    const andra = Math.max(...d.alternativ.filter(a => !a.ratt).map(a => text(a.txt).length));
    if (ratt > 1.35 * andra && ratt - andra > 23) fel.push(`${kurs} ${id}: ${ratt} mot ${andra}`);
  }
  assert.deepEqual(fel, []);
});

test('alternativen i ett kort är olika och rättSvar pekar på det rätta', () => {
  const fel = [];
  for (const kurs of Object.keys(KURSER)) for (const { id, d } of kort(kurs)) {
    const t = d.alternativ.map(a => a.txt);
    if (new Set(t).size !== t.length) fel.push(`${kurs} ${id}: lika alternativ`);
    if (typeof d.rättSvar === 'string' && d.alternativ.filter(a => a.ratt).length === 1
      && t.includes(d.rättSvar) && d.rättSvar !== d.alternativ.find(a => a.ratt).txt) fel.push(`${kurs} ${id}: rättSvar`);
  }
  assert.deepEqual(fel, []);
});

test('motiveringen finns kvar i kommentaren', () => {
  const k = (kurs, id) => bank(kurs).find(q => q.id === id).alternativ.find(a => a.ratt);
  assert.match(k('fy2', '3.542').kommentar, /vågräta komposanten/);
  assert.match(k('ma1', '5.90').kommentar, /-värdet ligger under den valda signifikansnivån/);
  assert.match(k('mato1', '2.1427').kommentar, /Potensregeln/);
  assert.match(k('mato2', '4.683').kommentar, /-3\\pm2i/);
});
