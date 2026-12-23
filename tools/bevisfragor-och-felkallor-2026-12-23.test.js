'use strict';
// Omgång 100: bevisfrågorna i Matf1 ställer olika frågor, och felalternativen hör till ämnet.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const rot = path.join(__dirname, '..');
const las = (fil) => { const w = {}; new Function('window', fs.readFileSync(path.join(rot, fil), 'utf8'))(w); return Object.values(w)[0]; };
const matf1 = las('uppgiftermatf1.js'), ma1 = las('uppgifterma1.js'), fy1 = las('uppgifter.js');
const kort = (bank, id) => bank.find((q) => q.id === id);
const ratt = (q) => q.alternativ.filter((a) => a.ratt).map((a) => a.txt);

test('inga felalternativ från andra områden i bevisfrågorna', () => {
  const fel = [];
  for (const q of matf1) if (/bevis|ladprincip/.test(q.omr)) for (const a of q.alternativ || []) if (!a.ratt && /deriver|partiell integration|kvadratrötter|restklass|^Anta att .*primtal|är primtal direkt|rita en graf/i.test(a.txt) && !['2.302'].includes(q.id)) fel.push(`${q.id}: ${a.txt}`);
  for (const q of ma1) if (/^5\./.test(q.id)) for (const a of q.alternativ || []) if (!a.ratt && /färg(en)?( |$)(?!i)|månfas|gatans|postnummer|bokstäver i|potensfel|skalfel/i.test(a.txt) && q.id !== '5.448') fel.push(`${q.id}: ${a.txt}`);
  assert.deepEqual(fel, []);
});

test('de sex korten har egna frågor med ett rätt svar', () => {
  const svar = { '2.541': /\\\(n\\\) är jämnt och visa/, '2.569': /3a.*3b/, '2.573': /finns ett största heltal/, '2.574': /5k\+2/, '2.575': /delbart med 3/, '2.576': /n=10/ };
  for (const [id, re] of Object.entries(svar)) { const q = kort(matf1, id); assert.equal(ratt(q).length, 1, id); assert.match(ratt(q)[0], re, id); assert.equal(new Set(q.alternativ.map((a) => a.kommentar)).size, 4, id); }
  assert.match(kort(matf1, '2.547').t, /\?<\/p>$/);
});

test('matematiken i de nya frågorna stämmer', () => {
  const prim = (n) => { for (let d = 2; d * d <= n; d++) if (n % d === 0) return false; return n > 1; };
  for (const n of [1, 4, 9]) assert.ok(prim(n * n + n + 11), String(n));
  assert.ok(!prim(121));
  for (let n = -30; n <= 30; n++) {
    assert.equal(Math.abs(n * (n + 1) * (n + 2)) % 3, 0);
    if (Math.abs(3 * n + 2) % 2 === 1) assert.equal(Math.abs(n) % 2, 1);
    assert.equal((((5 * n + 2) % 5) + 5) % 5, 2);
  }
});

test('Fy1 9.216 frågar fortfarande efter antalet neutroner', () => assert.deepEqual(ratt(kort(fy1, '9.216')), ['antal neutroner.']));
