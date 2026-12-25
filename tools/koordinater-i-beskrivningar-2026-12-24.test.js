// Kvalitetslyftet omgång 219: figurbeskrivningarna går att läsa upp – koordinater, minustecken och potenser är skrivna som i vanlig text.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const beskrivningar = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'].flatMap((fil) => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', `${fil}.js`), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter((q) => !q.historisk)
    .flatMap((q) => [...JSON.stringify(q).matchAll(/aria-label=\\"(.*?)\\"/g)].map((m) => [`${fil} ${q.id}`, JSON.parse(`"${m[1]}"`)]));
});
const med = (rx) => beskrivningar.filter(([, t]) => rx.test(t)).map(([id, t]) => `${id}: ${t}`);

test('koordinater skrivs (0, 8), inte (0,8)', () => assert.deepEqual(med(/\([-−]?\d+,[-−]?\d+\)/), []));
test('minustecken är inte bindestreck', () => assert.deepEqual(med(/(?<![\p{L}\d−–)-])-\d/u), []));
test('ingen kod för potenser eller LaTeX', () => assert.deepEqual(med(/\^|\\/), []));
test('beskrivningen i Ma4 2.641 säger inte hur många lösningar det finns', () => {
  const t = beskrivningar.filter(([id]) => id === 'uppgiftermato2 2.641').map(([, x]) => x);
  assert.ok(t.length && t.every((x) => !/två gånger/.test(x)));
});
