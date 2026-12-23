'use strict';
/* Omgång 122: ledtrådar frågar efter något eleven kan tänka sig, inte efter vilken storhet som "är okänd i formeln". */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const BANKER = { fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2' };
const bank = kurs => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', BANKER[kurs] + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
test('skriptet är inkört', () => {
  let kort;
  for (const rad of fs.readFileSync(path.join(__dirname, 'ledtradar-som-ger-en-bild-2026-12-23.txt'), 'utf8').split(/\r?\n/)) {
    if (rad.startsWith('# ')) { kort = new Map(bank(rad.slice(2).trim()).map(q => [q.id, q])); continue; }
    const m = rad.match(/^(\d+\.\d+)([a-z]?) (.+)$/);
    if (!m) continue;
    const q = kort.get(m[1]), mal = m[2] ? q.spelDelar.find(d => d.etikett.replace(')', '') === m[2]) : q;
    assert.equal(mal.ledtrad, `<p>${m[3]}</p>`, m[1] + m[2]);
  }
});
for (const kurs of ['fy1', 'fy2']) {
  test(`${kurs}: ingen ledtråd består bara av "vilken storhet i formeln"`, () => {
    for (const q of bank(kurs)) for (const l of [q.ledtrad, ...(q.spelDelar || []).map(d => d.ledtrad)]) {
      assert.doesNotMatch(l || '', /^<p>Vilken (?:storhet|lag) (?:ska stå i|(?:behöver du|ska) lösas? ut|är okänd|saknas i (?!varje)|kopplar ihop)[^?]*\?<\/p>$/, q.id);
    }
  });
}
