const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const src = fs.readFileSync('uppgifter.js', 'utf8');
const bank = JSON.parse(src.slice(src.indexOf('['), src.lastIndexOf(']') + 1));
const kort = new Map(bank.map(u => [u.id, u]));

test('Fy1 har inga summatecken i uppgifter, facit, delkort eller ledtrådar', () => {
  const fynd = [];
  const gå = (o, id) => {
    if (typeof o === 'string') { if (/\\sum|Σ|&Sigma;/.test(o)) fynd.push(id); }
    else if (o && typeof o === 'object') for (const v of Object.values(o)) gå(v, id);
  };
  for (const u of bank) gå(u, u.id);
  assert.deepEqual([...new Set(fynd)], []);
});

test('Jämvikt skrivs F_upp = F_ned, F_höger = F_vänster och M_moturs = M_medurs', () => {
  assert.match(kort.get('4.317').s, /Lodrät jämvikt: \\\(F_\{\\text\{upp\}\}=F_\{\\text\{ned\}\}\\\)/);
  assert.match(kort.get('4.315').s, /Vågrät jämvikt: \\\(F_\{\\text\{höger\}\}=F_\{\\text\{vänster\}\}\\\)/);
  assert.match(kort.get('4.595').s, /F_\{\\text\{uppför\}\}=F_\{\\text\{nedför\}\}/);
  assert.match(kort.get('4.6').s, /M_\{\\text\{moturs\}\}=M_\{\\text\{medurs\}\}/);
  assert.match(kort.get('4.453').s, /Svar:<\/strong> 0 N\./);
});
