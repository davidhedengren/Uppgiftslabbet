/* Kvalitetslyftet omgång 278: instruktionen avrundar inte åt eleven, och en rad i ett fysikfacit har alltid ett vänsterled.
   Se overslag-och-losa-likhetstecken-2026-12-25.py. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter(q => !q.historisk); };

test('överslagen i Ma1: instruktionen anger noggrannhet men inte de avrundade talen', () => {
  for (const q of bank('uppgifterma1')) assert.doesNotMatch(q.kgInstruktion || '', /^Avrunda till \d[^.]* och \d/, q.id);
  const facit = {'7.430': 20 * 100, '7.431': 4 * 5, '7.432': 300 / 30, '7.433': 200 * 40, '7.434': 0.5 * 200, '7.435': 6000 / 10};
  const B = new Map(bank('uppgifterma1').map(q => [q.id, q]));
  for (const [id, v] of Object.entries(facit)) {
    assert.equal(B.get(id).rättSvar, v, id);
    assert.match(B.get(id).kgInstruktion, /tiotal|hundratal|hela meter/, id);
  }
});

test('ingen rad i fysikens facit börjar med ett löst likhetstecken', () => {
  const fel = [];
  for (const f of ['uppgifter', 'uppgifter2']) for (const q of bank(f)) for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s || '')])
    if (/\\\[\s*(?:=|\\approx)/.test(s || '')) fel.push(`${f} ${q.id}`);
  assert.deepEqual([...new Set(fel)], []);
});

test('decimaltal i funktionsargument har klamrat komma, och talen i SGD och MGM hålls isär', () => {
  const fel = [];
  for (const f of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) for (const q of bank(f)) {
    const s = JSON.stringify([q.t, q.s, q.spelIntro, q.ledtrad, q.spelDelar, q.alternativ]).replace(/<svg.*?<\/svg>/g, '').replace(/\\\\/g, '\\');
    if (/(?<![A-Za-z])[a-z]'?\(-?\d+,\d+\)=/.test(s) || /\\\((?:[^\\]|\\[^)])*?(?<![A-Za-z{])[fs]'?\(\d+,\d+\)/.test(s)) fel.push(`${f} ${q.id} f`);
    if (/\\text\{(?:SGD|MGM)\}\(\d+, ?\d/.test(s)) fel.push(`${f} ${q.id} SGD`);
  }
  assert.deepEqual(fel, []);
});
