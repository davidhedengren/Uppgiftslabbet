const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const path = require('path');
function bank(fil) {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'))(w);
  const b = Object.values(w)[0];
  return new Map((b.uppgifter || b).map(q => [q.id, q]));
}
const ID = ['4.218', '4.237', '4.519', '4.559', '4.564', '4.570', '4.573', '4.671', '4.672', '4.687', '4.700', '4.711', '4.715', '4.724',
  '5.110', '5.120', '5.123', '5.132', '5.171', '5.56', '5.99', '6.767', '6.768', '6.773'];

test('Fy1-facit räknar ut värdena i stället för att bara påstå dem', () => {
  const b = bank('uppgifter.js');
  for (const id of ID) {
    const q = b.get(id);
    assert.match(q.s, /\\\[[\s\S]*=[\s\S]*\\\]/, id);
    for (const d of q.spelDelar || []) if (d.s) assert.match(d.s, /Svar:/, id + ' ' + d.etikett);
  }
  assert.doesNotMatch(JSON.stringify(b.get('4.519').spelDelar), /I b och c/);
});
