// Kvalitetslyftet omgång 251: specifik värmekapacitet har samma enhet, J/(kg·K), i hela Fysik 1 och Fysik 2.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

for (const fil of ['uppgifter', 'uppgifter2']) {
  test(`${fil}: J/(kg·K) och aldrig J/(kg·°C)`, () => {
    const w = {};
    new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w);
    const fel = Object.values(w).find(Array.isArray).filter(q => !q.historisk)
      .filter(q => /J\/\(kg(?:·|\\\\cdot) ?(?:°|\\\\?degree|\^\\\\circ)/.test(JSON.stringify(q))).map(q => q.id);
    assert.deepEqual(fel, []);
  });
}
