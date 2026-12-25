/* Kvalitetslyftet omgång 285: frågan "För vilket x …?" får svaret x = 4, inte bara 4. Se svaret-namnger-variabeln-2026-12-25.py. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return new Map(Object.values(w).find(Array.isArray).map(q => [q.id, q])); };
const B = {ma1: bank('uppgifterma1'), mato1: bank('uppgiftermato1'), mato2: bank('uppgiftermato2')};
const svar = q => q.s.match(/<strong>Svar:<\/strong> ([\s\S]*?)<\/p>/)[1];

test('svarsraden namnger variabeln', () => {
  for (const [k, id, s] of [['ma1', '0.993', 'y=25'], ['mato1', '1.492', 'x=4'], ['mato1', '1.510', 'x=5'], ['mato1', '2.723', 'x=2'], ['mato1', '3.821', 'x=3'],
    ['mato1', '4.432', 'Z=4'], ['mato1', '4.437', 'Z=7'], ['mato1', '4.444', 'Z=10'], ['mato1', '3.1173', 'x=-2'], ['mato1', '3.1170', 'x=2'], ['mato1', '3.1178', 'x=1'], ['mato1', '1.853', 'x=1'], ['mato2', '4.658', 'a=3']]) {
    const q = B[k].get(id);
    assert.equal(svar(q), `\\(${s}\\)`, id);
    assert.equal(+s.split('=')[1], q.rättSvar, id);
  }
});

test('en fråga som slutar med "för vilket x" besvaras aldrig med ett ensamt tal', () => {
  const fel = [];
  for (const q of B.mato1.values()) {
    if (q.historisk || (q.spelDelar || []).length) continue;
    const t = q.t.replace(/<svg[\s\S]*?<\/svg>/g, '');
    if (/(?:[Ff]ör|[Vv]id) vilket (?:positivt )?\\\(x\\\)/.test(t) && /^(?:\\\()?-?[\d{},]+(?:\\\))?\.?$/.test(svar(q))) fel.push(q.id);
  }
  assert.deepEqual(fel, []);
});

test('en sökt koordinat namnges', () => assert.match(svar(B.mato1.get('1.867')), /^Punkten B har .*koordinaten 8\.$/));

test('cosinussatsen i 4.552 visar vilka sidor som multipliceras', () => assert.match(B.mato1.get('4.552').s, /-2\\cdot10\\cdot7\\cdot/));
