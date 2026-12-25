/* Kvalitetslyftet omgång 284: integraler, summor och gränsvärden i löpande text har full storlek.
   Se stora-integraler-och-gransvarden-2026-12-25.py. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path'), {spawnSync} = require('node:child_process');

test('skriptet hittar inget kvar att ändra', () => {
  const r = spawnSync('python', ['-X', 'utf8', path.join(__dirname, 'stora-integraler-och-gransvarden-2026-12-25.py')], {encoding: 'utf8', timeout: 110000});
  assert.equal(r.status, 0, r.stderr);
  assert.deepEqual(r.stdout.trim().split(/\r?\n/).filter(x => !/inga ändringar/.test(x)), []);
});

test('gränsvärden i löpande text visar x → a under lim', () => {
  const fel = [];
  for (const f of ['uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
    const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w);
    for (const q of Object.values(w).find(Array.isArray)) if (!q.historisk) for (const v of [q.t, q.s, ...(q.alternativ || []).map(a => a.txt)])
      for (const m of String(v || '').replace(/\\\[[\s\S]*?\\\]/g, '').matchAll(/\\\(([\s\S]*?)\\\)/g)) if (/\\lim_/.test(m[1]) && !/\\displaystyle/.test(m[1])) fel.push(`${f} ${q.id}: ${m[1]}`);
  }
  assert.deepEqual(fel, []);
});
