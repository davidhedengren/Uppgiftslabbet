/* Kvalitetslyftet omgång 266: ledtråden frågar "hur många gånger så stor" när faktorn inte är ett heltal. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const FILER = {fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1'};
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return new Map(Object.values(w).find(Array.isArray).map(q => [q.id, q])); };

test('Ledtrådarna i listan är omskrivna', () => {
  const rader = fs.readFileSync(__filename.replace('.test.js', '.txt'), 'utf8').trim().split(/\r?\n/).map(r => r.split(' | ')), B = {};
  assert.ok(rader.length > 100);
  for (const [kort, gammalt, nytt] of rader) {
    const [kurs, id] = kort.split(' ');
    const q = (B[kurs] ||= bank(FILER[kurs])).get(id);
    const led = [q, ...(q.spelDelar || [])].map(f => f.ledtrad || '');
    assert.ok(led.some(l => l.includes(nytt)), `${kort}: ${nytt}`);
    assert.ok(!led.some(l => l.includes(gammalt)), `${kort}: ${gammalt}`);
    assert.doesNotMatch(nytt, /gånger (större|fler|längre|högre|tyngre)/, kort);
  }
});
