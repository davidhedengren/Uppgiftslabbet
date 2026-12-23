const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const path = require('path');
const rot = path.join(__dirname, '..');

function bank(fil) {
  const w = {};
  new Function('window', fs.readFileSync(path.join(rot, fil), 'utf8'))(w);
  const b = Object.values(w)[0];
  return new Map((b.uppgifter || b).map(q => [q.id, q]));
}
const FIL = { mato2: 'uppgiftermato2.js', matf1: 'uppgiftermatf1.js', mato1: 'uppgiftermato1.js' };
const ren = s => String(s || '').replace(/<[^>]+>/g, '').trim();

test('varje del har fått sin egen ledtråd', () => {
  let antal = 0;
  for (const fil of fs.readdirSync(__dirname).filter(f => /^delledtradar-.*\.txt$/.test(f))) {
    const b = bank(FIL[fil.split('-')[1]]);
    let q;
    for (const rad of fs.readFileSync(path.join(__dirname, fil), 'utf8').split(/\r?\n/)) {
      if (rad.startsWith('## ')) { q = b.get(rad.slice(3).trim()); assert.ok(q, rad); continue; }
      const m = rad.match(/^(\S+): (.+)$/);
      if (!m) continue;
      for (const e of m[1].split(',')) {
        const d = q.spelDelar.find(d => String(d.etikett).replace(/[)*]/g, '').trim() === e);
        assert.ok(d, q.id + ' ' + e);
        assert.ok(ren(d.ledtrad).length > 10, q.id + ' ' + e);
        antal++;
      }
      assert.match(m[2], /\?/, q.id + ' ' + m[1] + ': ledtråden ska vara en fråga');
      assert.doesNotMatch(m[2], /uppgift [a-d]\b|\bi [a-d]\)|"/, q.id + ' ' + m[1]);
    }
  }
  assert.ok(antal > 1300, String(antal));
});

test('ledtråden ger inte svaret', () => {
  for (const fil of Object.values(FIL)) for (const q of bank(fil).values()) for (const d of q.spelDelar || []) {
    const svar = ren(String(d.s || '').split('Svar:')[1]).replace(/[.\s]|\\[()]/g, '');
    if (svar.length < 6 || q.id === '1.142') continue;
    assert.ok(!ren(d.ledtrad).replace(/\s/g, '').includes(svar), fil + ' ' + q.id + ' ' + d.etikett);
  }
});
