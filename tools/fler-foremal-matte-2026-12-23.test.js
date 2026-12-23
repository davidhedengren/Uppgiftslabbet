/* Kvalitetslyftet omgång 134: matematikens kort om "ett föremål" får en konkret sak. Se tools/fler-foremal-matte-2026-12-23.py. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const FIL = { ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2' };
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };

test('Listans kort säger inte "föremål" någonstans', () => {
  const fel = [];
  let k, B;
  for (const rad of fs.readFileSync(path.join(__dirname, 'fler-foremal-matte-2026-12-23.txt'), 'utf8').split(/\r?\n/)) {
    if (rad.startsWith('# ')) { k = rad.slice(2).trim(); B = bank(FIL[k]); }
    else if (rad.trim()) {
      const id = rad.split(' | ')[0], q = B.find(q => q.id === id);
      const text = [q.t, q.s, q.ledtrad, q.spelIntro, ...(q.alternativ || []).flatMap(a => [a.txt, a.kommentar]), ...(q.spelDelar || []).flatMap(d => [d.t, d.fraga, d.s, d.ledtrad])].join(' ');
      if (/föremål/i.test(text)) fel.push(`${k} ${id}`);
    }
  }
  assert.deepEqual([...new Set(fel)], []);
});
