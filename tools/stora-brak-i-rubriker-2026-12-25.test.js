/* Kvalitetslyftet omgång 282: bråk i facitrubriker är stora nog att läsa. Se stora-brak-i-rubriker-2026-12-25.py. */
const {test} = require('node:test'), assert = require('node:assert/strict'), path = require('node:path'), {spawnSync} = require('node:child_process');
const fs = require('node:fs');

test('inga små bråk på grundnivå i facitrubrikerna', () => {
  const r = spawnSync('python', ['-X', 'utf8', path.join(__dirname, 'stora-brak-i-rubriker-2026-12-25.py')], {encoding: 'utf8', timeout: 110000});
  assert.equal(r.status, 0, r.stderr);
  assert.deepEqual(r.stdout.trim().split(/\r?\n/).filter(x => !/inga ändringar/.test(x)), []);
});

test('bråk i exponenter behåller sin storlek', () => {
  for (const f of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
    const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w);
    for (const q of Object.values(w).find(Array.isArray)) for (const m of (q.s || '').matchAll(/facit-rubrik">([\s\S]*?)<\/p>/g)) assert.doesNotMatch(m[1], /[\^_]\{?[-−]?\\dfrac/, `${f} ${q.id}`);
  }
});
