// Ledtrådar som bara var en formel är ersatta med en fråga (tools/ledtradar-2026-12-22.py).
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), path = require('path');
const FIL = { fy1: 'uppgifter.js', fy2: 'uppgifter2.js', ma1: 'uppgifterma1.js', matf1: 'uppgiftermatf1.js', mato1: 'uppgiftermato1.js', mato2: 'uppgiftermato2.js' };
const las = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const bank = Object.fromEntries(Object.entries(FIL).map(([k, f]) => [k, las(f)]));
const utanFormler = h => String(h).replace(/<[^>]+>/g, ' ').replace(/\\\([\s\S]*?\\\)/g, '');

test('ingen ledtråd är bara en formel', () => {
  for (const [k, b] of Object.entries(bank)) for (const q of b) for (const d of [q, ...(q.spelDelar || [])]) {
    if (d.ledtrad) assert.match(utanFormler(d.ledtrad), /[a-zåäö]{3,}/i, `${k} ${q.id} ${d.etikett || ''}`);
  }
});

test('de nya ledtrådarna ställer en fråga och har svenska decimaler', () => {
  let n = 0;
  for (const k of Object.keys(FIL)) {
    const fil = path.join(__dirname, `ledtradar-${k}-2026-12-22.txt`);
    for (const del of fs.readFileSync(fil, 'utf8').replace(/\r/g, '').split('## ').slice(1)) {
      const [id, ...rader] = del.trim().split('\n'), q = bank[k].find(q => q.id === id.trim());
      assert.ok(q, id);
      for (const rad of rader.filter(Boolean)) {
        const [, m, text] = rad.match(/^\?([a-h]?) (.+)$/);
        const d = m ? q.spelDelar.find(d => d.etikett === m) : q;
        assert.match(text, /\?/, `${k} ${id}${m}`);
        assert.doesNotMatch(text, /\d\.\d/, `${k} ${id}${m}`);
        assert.ok(d.ledtrad, `${k} ${id}${m}`);
        n++;
      }
    }
  }
  assert.equal(n, 453);
});
