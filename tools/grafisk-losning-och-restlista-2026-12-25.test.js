/* Kvalitetslyftet omgång 279: grafisk lösning med vanliga ord, talen i två Fy2-diagram och beskrivning på fem figurer.
   Se grafisk-losning-och-restlista-2026-12-25.py. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return new Map(Object.values(w).find(Array.isArray).map(q => [q.id, q])); };
const FY1 = bank('uppgifter'), FY2 = bank('uppgifter2');
const svg = q => q.t.match(/<svg[\s\S]*?<\/svg>/)[0];

test('facit till de grafiska lösningarna säger vad som ritas och vad som läses av', () => {
  for (const id of ['2.301', '2.303', '2.315']) {
    const s = FY1.get(id).s;
    assert.match(s, /Rita grafen till vänsterledet och den vågräta linjen/, id);
    assert.doesNotMatch(s, /tillåtna intervallet för farten|[Tt]idsfunktion/, id);
  }
});

test('delfrågan räknar vidare med det värde som den anger', () => {
  assert.match(FY1.get('2.299').s.replace(/\\[ ,]|\s/g, ''), /11934/);
});

test('axeltalen i Fy2 2.18 och 2.28 ligger bredvid kurvan', () => {
  for (const [id, tal] of [['2.18', [['1,2', '163.5'], ['2,4', '274']]], ['2.28', [['0,2', '99.5'], ['0,6', '233']]]])
    for (const [t, x] of tal) assert.ok([...svg(FY2.get(id)).matchAll(/<text([^>]*)>([^<]*)</g)].some(m => m[2] === t && m[1].includes(` x="${x}"`)), `${id} ${t}`);
});

test('polfigurerna i Fy2 har en beskrivning', () => {
  for (const [id, ord] of [['3.221', /märkt N/], ['3.222', /märkt S/], ['3.223', /N närmast/], ['3.224', /N närmast/], ['3.229', /N till vänster/]])
    assert.match((svg(FY2.get(id)).match(/^<svg[^>]* aria-label="([^"]*)"/) || [])[1] || '', ord, id);
});
