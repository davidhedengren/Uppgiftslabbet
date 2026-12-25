/* Kvalitetslyftet omgång 266: rubriken om helheten a+b står bara där facit räknar med helheten. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
test('Förhållanden löses del för del', () => {
  const window = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgifterma1.js'), 'utf8'))(window);
  for (const q of Object.values(window).find(Array.isArray)) for (const steg of (q.s || '').split('<li>').slice(1)) {
    if (/helheten består av/.test(steg)) assert.match(steg.split('</p>').slice(1).join('</p>'), /\+/, q.id);
  }
});
