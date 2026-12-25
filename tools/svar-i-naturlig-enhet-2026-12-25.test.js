/* Kvalitetslyftet omgång 296: fysiksvar ges i en naturlig enhet, inte i två enheter. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter(q => !q.historisk); };
const B = {fy1: new Map(bank('uppgifter').map(q => [q.id, q])), fy2: new Map(bank('uppgifter2').map(q => [q.id, q]))};
const ORD = {min: 'minuter'};
const svar = s => [...s.matchAll(/<p class="facit-svar"><strong>Svar:<\/strong> ([\s\S]*?)<\/p>/g)].map(m => m[1].replace(/\u00a0/g, ' '));
const RADER = fs.readFileSync(path.join(__dirname, 'svar-i-naturlig-enhet-2026-12-25.txt'), 'utf8').split(/\r?\n/).filter(r => r && !r.startsWith('#')).flatMap(r => {
  const [kurs, enhet, ...kort] = r.split(' ');
  return kort.map(x => { const m = x.match(/^([\d.]+)([a-z]?)/); return {kurs, enhet, id: m[1], nr: m[2] ? m[2].charCodeAt(0) - 97 : null}; });
});

test('svarsenhet, rätt svar, sista beräkningen och svarsraden stämmer överens', () => {
  assert.ok(RADER.length >= 125);
  for (const {kurs, enhet, id, nr} of RADER) {
    const q = B[kurs].get(id), i = nr ?? 0, namn = `${kurs} ${id} ${nr ?? ''}`;
    assert.equal(nr === null ? q.svarEnhet : q.svarEnhet[nr], enhet, namn);
    const r = nr === null ? q.rättSvar : q.rättSvar[nr];
    const del = nr !== null && q.spelDelar?.[nr]?.s;
    if (del) assert.deepEqual(svar(del).at(-1), svar(q.s)[i], namn);
    const rad = svar(q.s)[i], m = rad.match(new RegExp(`(\\d[\\d ,]*) ${(ORD[enhet] || enhet).replace('/', '\\/')}(?![\\p{L}/])`, 'u'));
    assert.ok(m, `${namn}: ${rad}`);
    assert.ok(!/alltså \d/.test(rad), namn);
    const v = +m[1].replace(/ /g, '').replace(',', '.');
    assert.ok(Math.abs(Math.abs(r) - v) <= 0.06 * Math.abs(r), `${namn}: ${r} ${v}`);
  }
});

test('inga fler svarsrader anger samma storhet i grundenhet och prefixenhet', () => {
  const E = '(?:m³|dm³|liter|km|cm|mm|m|kg|g|N|kN|J|kJ|MJ|Pa|kPa|MPa|W|kW|A|mA|V|mV|Ω|s|ms|h)', fel = [];
  const kvar = new Set(['fy1 2.224', 'fy1 3.93', 'fy1 6.6', 'fy1 7.32', 'fy1 7.45', 'fy1 7.50', 'fy1 8.152', 'fy1 4.1059', 'fy1 5.95', 'fy1 5.529', 'fy2 2.27', 'fy2 3.32', 'fy2 6.33', 'fy2 6.38', 'fy2 6.53']);
  for (const k of ['fy1', 'fy2']) for (const q of B[k].values()) for (const rad of svar(q.s))
    if (new RegExp(`\\d[^,.]* ${E}, alltså (?:cirka )?\\d[\\d ,·⁰-⁹⁻¹²³]*\\s?${E}(?![\\p{L}/]| åt)`, 'u').test(rad) && !kvar.has(`${k} ${q.id}`)) fel.push(`${k} ${q.id}: ${rad}`);
  assert.deepEqual(fel, []);
});
