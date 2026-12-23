/* Kvalitetslyftet omgång 125: frågor ställs direkt ("Hur snabbt ökar volymen?", inte "Bestäm hur snabbt volymen ökar").
   Se tools/fragor-raka-2026-12-23.py. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const ROT = path.join(__dirname, '..');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(ROT, f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const FILER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const fragor = q => [q.t, ...(q.spelDelar || []).flatMap(d => [d.t, d.fraga])].filter(Boolean);

test('Frågan ställs direkt, inte som "Bestäm hur snabbt …"', () => {
  const fel = [];
  for (const f of FILER) for (const q of bank(f)) {
    if (q.historisk) continue;
    const m = fragor(q).join(' ').match(/(?:Bestäm|Beräkna) hur (?:snabbt|mycket|långt|länge|lång tid|hög)[^.<]*\.(?!\s*[a-zåäö])/);
    if (m) fel.push(`${f} ${q.id}: ${m[0]}`);
  }
  assert.deepEqual(fel, []);
});

test('Givna mellanresultat i fysik har högst fyra värdesiffror när de räknats fram ur två- och tresiffriga data', () => {
  const Q = new Map(bank('uppgifter').map(q => [q.id, fragor(q).join(' ')]));
  for (const [id, tal] of [['4.53', '39,108'], ['5.95', '3667,2'], ['5.114', '1914,9'], ['5.224', '1,4457'], ['6.17', '12,737']]) {
    assert.ok(!Q.get(id).replace(/[ \u00a0]/g, '').includes(tal), id);
  }
});
