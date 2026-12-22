const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const src = fs.readFileSync('uppgifter.js', 'utf8');
const bank = new Map(JSON.parse(src.slice(src.indexOf('['), src.lastIndexOf(']') + 1)).map(u => [u.id, u]));
const UPP = 'F_{\\text{upp}}=F_{\\text{ned}}';
const HV = 'F_{\\text{höger}}=F_{\\text{vänster}}';
const UN = 'F_{\\text{uppför}}=F_{\\text{nedför}}';
const FB = 'F_{\\text{framåt}}=F_{\\text{bakåt}}';

test('Kraftjämvikt utan ekvation i rubriken skrivs som formel (användarbeslut 2026-12-21)', () => {
  for (const [id, f] of [['4.97', HV], ['4.97', UPP], ['4.236', HV], ['4.500', UPP], ['4.264', HV],
    ['4.99', UPP], ['4.261', UPP], ['4.134', HV], ['4.595', UN], ['5.888', UN], ['5.73', FB], ['5.91', FB]]) {
    assert.ok(bank.get(id).s.includes(f), id + ' ' + f);
  }
  for (const u of bank.values()) {
    const s = JSON.stringify(u);
    assert.doesNotMatch(s, /facit-rubrik\\">[^<]*(?:krafterna tar ut varandra både vågrätt och lodrätt|Jämvikt vågrätt och lodrätt)/, u.id);
    assert.doesNotMatch(s, />(?:Jämvikt|Konstant fart|Använd kraftjämvikt): \\\\\(F_\{\\\\text\{res\}\}=0\\\\\)(?:<| för boken| vågrätt)/, u.id);
  }
});
