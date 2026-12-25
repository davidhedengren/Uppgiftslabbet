/* Kvalitetslyftet omgång 294: vardagliga fordon och cyklister i matematikens rörelsemodeller accelererar rimligt. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter(q => !q.historisk); };
// störst rimlig acceleration i m/s² (inte broms, som får vara större)
const MAX = [[/(?<!\p{L})(?:tåg|tåget|spårvagn|spårvagnen)(?!\p{L})/iu, 1.5], [/(?<!\p{L})(?:hiss|hissen|buss|bussen|cykel|cykeln|cyklist|cyklisten|moped|mopeden)(?!\p{L})/iu, 2.5], [/(?<!\p{L})En bil(?!\p{L})/u, 5]];

test('sträckformler s(t)=at²+… med fordon har rimlig acceleration', () => {
  const fel = [];
  for (const f of ['uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) for (const q of bank(f)) {
    const t = q.t.replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ');
    const m = t.match(/s\(t\)=([^\\]*?(?:\{,\}[^\\]*?)*?)\\\)/);
    if (!m || !/meter/.test(t) || /t\^3|e\^/.test(m[1])) continue;
    const k = m[1].replace(/\{,\}/g, '.').match(/(-?[\d.]*)t\^2/);
    if (!k) continue;
    const a = 2 * (k[1] === '' ? 1 : k[1] === '-' ? -1 : +k[1]);
    for (const [re, max] of MAX) if (re.test(t) && a > max) fel.push(`${f} ${q.id} a=${a}`);
  }
  assert.deepEqual(fel, []);
});

test('de omskrivna korten har kvar sina formler och svar', () => {
  const B = new Map(bank('uppgiftermato1').map(q => [q.id, q]));
  assert.match(B.get('1.1552').t, /motorcykel[\s\S]*s\(t\)=1\{,\}4t\^2/); assert.equal(B.get('1.1552').rättSvar, 14);
  assert.match(B.get('2.1646').t, /skidåkare[\s\S]*s\(t\)=2t\^2\+t/); assert.equal(B.get('2.1646').rättSvar, 9);
  assert.match(B.get('3.566').t, /berg- och dalbana/); assert.equal(B.get('3.566').rättSvar, 3);
});
