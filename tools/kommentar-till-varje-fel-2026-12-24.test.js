// Kvalitetslyftet omgång 246: samma kommentar står inte vid olika fel i prefix-, tiopotens- och jämförelsekorten.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const bank = fil => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter(q => !q.historisk);
};
const MA1 = ['0.96', '0.412', '0.554', '0.653', '0.655', '0.656', '0.657', '0.658', '0.659', '0.661', '0.662', '0.673', '0.674', '0.675', '0.676',
  '0.677', '0.678', '0.679', '0.680', '0.681', '0.682', '0.964', '0.1020', '2.718', '3.258', '4.787', '5.15', '5.227', '5.238', '5.270', '5.494',
  '5.495', '6.70', '6.407', '7.185', '7.500'];

test('kommentarerna i de listade korten är olika', () => {
  const fel = [];
  for (const [fil, ids] of [['uppgifterma1', MA1], ['uppgifter', ['4.820', '7.136', '9.208']]]) {
    const B = new Map(bank(fil).map(q => [q.id, q]));
    for (const id of ids) {
      const k = B.get(id).alternativ.map(a => a.kommentar);
      if (new Set(k).size !== k.length) fel.push(`${fil} ${id}`);
    }
  }
  assert.deepEqual(fel, []);
});

test('tiopotenskorten: "Talet blir … gånger för stort/litet" stämmer med räkningen', () => {
  const n = s => Number(s.replace(/\{,\}/g, '.').replace(/\\,/g, ''));
  const varde = s => { const m = s.match(/([\d{},\\]+)\\cdot10\^\{?(-?\d+)\}?/); return n(m[1]) * 10 ** Number(m[2]); };
  let antal = 0;
  for (const q of bank('uppgifterma1')) for (const a of q.alternativ || []) {
    const m = (a.kommentar || '').match(/^Talet blir ([\d\s]+) gånger för (stort|litet)\. Talfaktorn/);
    if (!m) continue;
    const kvot = varde(a.txt) / varde(q.alternativ.find(x => x.ratt).txt);
    const g = Number(m[1].replace(/\s/g, ''));
    assert.ok(Math.abs((m[2] === 'stort' ? kvot : 1 / kvot) / g - 1) < 1e-9, `${q.id} ${a.txt}`);
    antal++;
  }
  assert.equal(antal, 24);
});
