/* Kvalitetslyftet omgång 299: liter skrivs ut i facit; bara µl och ml förkortas. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter(q => !q.historisk); };

test('enheten liter förkortas inte till l i facit och ledtrådar', () => {
  for (const f of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'])
    for (const q of bank(f)) for (const o of [q, ...(q.spelDelar || [])]) for (const s of [o.s, o.ledtrad])
      assert.doesNotMatch(s || '', /(?<!\\mu)\\(?:mathrm|text)(?: l(?![a-zA-Z])|\{(?:kWh\/)?l(?:\/[a-zåäö]+)?\})/, `${f} ${q.id}`);
});
