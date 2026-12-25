/* Kvalitetslyftet omgång 283: bråk i löpande text är stora nog att läsa, och rättSvar följer alternativets text.
   Se stora-brak-i-text-2026-12-25.py. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path'), {spawnSync} = require('node:child_process');
const FILER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter(q => !q.historisk); };

test('inga små bråk på grundnivå i frågor, alternativ, ledtrådar och svarsrader', () => {
  const r = spawnSync('python', ['-X', 'utf8', path.join(__dirname, 'stora-brak-i-text-2026-12-25.py')], {encoding: 'utf8', timeout: 110000});
  assert.equal(r.status, 0, r.stderr);
  assert.deepEqual(r.stdout.trim().split(/\r?\n/).filter(x => !/inga ändringar/.test(x)), []);
});

test('ett rättSvar som är alternativets text skiljer sig inte bara i bråkets storlek', () => {
  const ren = x => x.replace(/\\[dt]?frac/g, '\\frac'), fel = [];
  for (const f of FILER) for (const q of bank(f)) {
    const alt = [q, ...(q.spelDelar || [])].flatMap(d => (d.alternativ || []).filter(a => a.ratt).map(a => a.txt));
    for (const r of [q, ...(q.spelDelar || [])].flatMap(d => [d.rättSvar].flat()).filter(x => typeof x === 'string'))
      if (!alt.includes(r) && alt.some(a => ren(a) === ren(r))) fel.push(`${f} ${q.id}: ${r}`);
  }
  assert.deepEqual(fel, []);
});
