// Omgång 95: matematikkort vars svar har en enhet har också svarEnhet, och det är samma enhet som i facit.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const FIL = { ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2' };
const BANK = {};
for (const k in FIL) { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', FIL[k] + '.js'), 'utf8'))(w); BANK[k] = new Map(Object.values(w)[0].map(q => [q.id, q])); }
const py = fs.readFileSync(path.join(__dirname, 'svarsenhet-matematik-2026-12-23.py'), 'utf8').replace(/\r/g, '');
const TAB = [];
for (const [, kurs, block] of py.matchAll(/^ {4}'(ma1|matf1|mato1|mato2)': \{\n([\s\S]*?)^ {4}\},/gm))
  for (const [, enhet, ids] of block.matchAll(/^ {8}'([^']+)': ((?:'[^']*'\s*)+),/gm))
    for (const id of ids.replace(/'/g, ' ').trim().split(/\s+/)) TAB.push([kurs, enhet, id]);
const kortet = (kurs, id) => {
  const m = id.match(/^([\d.]+)([a-z]?)$/), q = BANK[kurs].get(m[1]);
  if (!m[2]) return { s: q.s, enhet: q.svarEnhet, ratt: q.rättSvar };
  const i = q.spelDelar.findIndex(d => d.etikett[0] === m[2]);
  return { s: q.spelDelar[i].s, enhet: q.svarEnhet[i], ratt: q.rättSvar[i], antal: q.svarEnhet.length, delar: q.spelDelar.length };
};
const ORD = { h: 'h|timmar|timme', min: 'min', liter: 'liter|l', '°C/h': '°C per timme', '°C/min': '°C(?: per |/)min', 'mg/dygn': 'mg per dygn', 'ton/vecka': 'ton per vecka', 'kr/tält': 'kr(?: per |\\/)tält' };

test('tabellen läses och varje kort har sin enhet', () => {
  assert.ok(TAB.length > 400, String(TAB.length));
  for (const [kurs, enhet, id] of TAB) {
    const k = kortet(kurs, id);
    assert.equal(k.enhet, enhet, `${kurs} ${id}`);
    assert.equal(typeof k.ratt, 'number', `${kurs} ${id}`);
    if (k.antal) assert.equal(k.antal, k.delar, `${kurs} ${id}`);
  }
});

test('enheten är den som står i facits svarsrad', () => {
  for (const [kurs, enhet, id] of TAB) {
    const rad = kortet(kurs, id).s.match(/Svar:<\/strong>([\s\S]*?)<\/p>/g).pop().replace(/<[^>]+>|\\mathrm|\\text|[{}~]|\\[,;)(]/g, ' ').replace(/\^\s*\\circ/g, '°').replace(/\\%/g, '%').replace(/\^\s*2/g, '²').replace(/\^\s*3/g, '³').replace(/\s+/g, ' ').replace(/° C/g, '°C');
    const rx = new RegExp(`(?<![a-zåäö])(?:${ORD[enhet] || enhet.replace(/[/]/g, '\\/')})(?![a-zåäö²³]*[²³/])`);
    assert.match(rad, rx, `${kurs} ${id} [${enhet}]`);
  }
});
