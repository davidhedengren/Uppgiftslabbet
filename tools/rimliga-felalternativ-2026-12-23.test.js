'use strict';
// Omgång 99: felalternativen ska vara rimliga missuppfattningar, inte ord som avslöjar att de är fel.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const rot = path.join(__dirname, '..');
const las = (fil) => { const w = {}; new Function('window', fs.readFileSync(path.join(rot, fil), 'utf8'))(w); return Object.values(w)[0]; };
const banker = { fy1: las('uppgifter.js'), fy2: las('uppgifter2.js'), ma1: las('uppgifterma1.js') };
const fragor = (q) => [q, ...(q.spelDelar || [])].filter((d) => Array.isArray(d.alternativ));
const ORIMLIGT = /alltid (exakt )?noll|alltid exakt (?!en )|har ingen massa|saknar all massa|batteriets massa|laddningens massa|kulans massa|gäller (aldrig|inte) för djur|ur ingenting|är alltid (fel|för stort)|(tal|modeller) får aldrig|måste alltid (modelleras|anges)|är förbjudna/i;

// Ma1 3.210 frågar när roten ur a² är a; där är "alltid noll" en möjlig tanke.
test('inga felalternativ som ingen skulle välja', () => {
  const fel = [];
  for (const [kurs, bank] of Object.entries(banker)) for (const q of bank) for (const d of fragor(q)) for (const a of d.alternativ) if (!a.ratt && `${kurs} ${q.id}` !== 'ma1 3.210' && ORIMLIGT.test(a.txt)) fel.push(`${kurs} ${q.id}: ${a.txt}`);
  assert.deepEqual(fel, []);
});

test('alternativen är olika, har egna kommentarer och rättSvar finns bland dem', () => {
  const kort = { fy1: ['8.2', '8.46', '8.47', '8.54', '8.211', '8.212', '8.221', '8.324', '9.33', '9.260'], fy2: ['5.304', '5.310', '5.313', '6.347'], ma1: ['5.61', '5.184', '5.525', '6.56', '7.501', '0.744'] };
  for (const [kurs, ids] of Object.entries(kort)) for (const id of ids) {
    const q = banker[kurs].find((x) => x.id === id);
    for (const d of fragor(q)) {
      const txt = d.alternativ.map((a) => a.txt);
      assert.equal(new Set(txt).size, txt.length, `${kurs} ${id}`);
      assert.equal(new Set(d.alternativ.map((a) => a.kommentar)).size, txt.length, `${kurs} ${id} kommentarer`);
      if (typeof d.rättSvar === 'string') assert.ok(d.alternativ.some((a) => a.ratt && a.txt === d.rättSvar), `${kurs} ${id} rättSvar`);
    }
  }
});

test('Fy2 6.347: viloenergin finns när föremålet ligger stilla', () => {
  const q = banker.fy2.find((x) => x.id === '6.347');
  assert.match(q.alternativ.find((a) => a.ratt).txt, /ligger stilla/);
  assert.ok(!q.alternativ.some((a) => /värms/.test(a.txt)));
  assert.match(q.s, /<strong>Svar:<\/strong> Föremålet har energin \\\(mc\^2\\\)/);
});

test('delarna med egna tal räknar rätt', () => {
  const k = (id) => banker.ma1.find((x) => x.id === id);
  assert.equal(k('0.1270').spelDelar[0].rättSvar, '9/20'); assert.ok(Math.abs(1 / 4 + 1 / 5 - 9 / 20) < 1e-12);
  assert.equal(k('0.1275').spelDelar[0].rättSvar, '5/7'); assert.ok(Math.abs(1 - 2 / 7 - 5 / 7) < 1e-12);
  assert.equal(k('1.1883').rättSvar[1], 'K/3-a');
  for (const id of ['0.1270', '0.1275', '1.1883']) for (const d of k(id).spelDelar) assert.ok(k(id).s.includes(d.s.match(/<p class="facit-svar">[\s\S]*?<\/p>/)[0]), id + d.etikett);
});
