/* Kvalitetslyftet omgång 298: rutor för olika storheter har namn och bestämd ordning. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter(q => !q.historisk); };
const OLIKA = /amplitud, period|största och minsta värde|definitionsmängd och värdemängd/i;

test('delkort som frågar efter flera storheter har namngivna rutor i ordning', () => {
  for (const f of ['uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) for (const q of bank(f)) (q.spelDelar || []).forEach((d, i) => {
    const r = d.rättSvar ?? (Array.isArray(q.rättSvar) ? q.rättSvar[i] : null);
    if (!Array.isArray(r) || r.length < 2 || r.every(x => x === null) || !OLIKA.test((q.spelIntro || '') + (d.t || d.fraga || ''))) return;
    assert.equal(d.svarEtiketter?.length, r.length, `${f} ${q.id} ${d.etikett}`);
    assert.equal(d.svarsstruktur, 'ordnad', `${f} ${q.id} ${d.etikett}`);
  });
});

test('ett kort med fler svar än delfrågor har namn på rutorna', () => {
  for (const f of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) for (const q of bank(f)) {
    if (q.spelDelar || q.spel === false || !Array.isArray(q.rättSvar) || q.svarsstruktur === 'mängd') continue;
    const delar = new Set((q.t.match(/(?<![\p{L}\\(])[a-f]\)(?= )/gu) || [])).size;
    if (delar > 1 && q.rättSvar.length > delar) assert.equal(q.svarEtiketter?.length, q.rättSvar.length, `${f} ${q.id}`);
  }
});
