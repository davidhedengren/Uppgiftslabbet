/* Kvalitetslyftet omgång 128: deriveringsfacit i rätt ordning, och inga alternativsvar från gamla tal.
   Se tools/deriveringsfacit-2026-12-23.py. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const MA3 = bank('uppgiftermato1');

test('Roten eller bråket skrivs om i ett eget steg före derivatan', () => {
  for (const id of ['2.202', '2.248', '2.301', '2.302', '2.303', '2.304']) {
    const q = MA3.find(x => x.id === id);
    assert.match(q.s, /Skriv (?:bråket|roten) som en (?:potens|koefficient)/, id);
    for (const d of q.spelDelar || []) assert.ok(q.s.includes(d.s), id + d.etikett);
    for (const li of q.s.match(/<li>[\s\S]*?<\/li>/g)) if (/\\\[f?[gh]?\(?x?\)?.*'\(x\)=/.test(li)) assert.doesNotMatch(li, /<\/div><p>(?:Roten|Bråket|Skriv|Med)/, id);
  }
});

test('Facit nämner bara en konstant term när funktionen har en', () => {
  for (const id of ['2.181', '2.187', '2.287', '2.291', '2.295', '2.296', '2.299', '2.300']) assert.doesNotMatch(MA3.find(x => x.id === id).s, /En konstant har derivatan 0/, id);
});

test('Godkända alternativsvar ligger nära det rätta svaret', () => {
  const fel = [];
  for (const f of ['uppgifter', 'uppgifter2']) for (const q of bank(f)) for (const o of [q, ...(q.spelDelar || [])]) {
    const R = [].concat(o.rättSvar), prov = (v, i) => { if (typeof v === 'number' && typeof R[i] === 'number' && Math.abs(v - R[i]) > 0.02 * Math.abs(R[i]) + 1e-9) fel.push(`${f} ${q.id}${o.etikett || ''}: ${v} mot ${R[i]}`); };
    for (const [i, L] of Object.entries(o.svarTabell || {})) for (const v of L) prov(v, i);
    if (o.rättSvar273 !== undefined) [].concat(o.rättSvar273).forEach(prov);
  }
  assert.deepEqual(fel, []);
});
