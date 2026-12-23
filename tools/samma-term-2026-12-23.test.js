'use strict';
// Omgång 98: varje kurs använder ett ord för samma sak i frågor, ledtrådar, kommentarer och facit.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const rot = path.join(__dirname, '..');
const las = (fil) => { const w = {}; new Function('window', fs.readFileSync(path.join(rot, fil), 'utf8'))(w); return Object.values(w)[0]; };
const banker = { fy1: las('uppgifter.js'), fy2: las('uppgifter2.js'), ma1: las('uppgifterma1.js'), matf1: las('uppgiftermatf1.js'), mato1: las('uppgiftermato1.js'), mato2: las('uppgiftermato2.js') };
const strangar = (v, ut = []) => { if (typeof v === 'string') ut.push(v); else if (v && typeof v === 'object') for (const [k, x] of Object.entries(v)) if (!/^(familj|typ$)/.test(k)) strangar(x, ut); return ut; }; // familj och typ visas aldrig för eleven
const HASTIGHET = /(?<!för)ändrings(takt|hastighet)|förändringstakt|förförändring/i;
const UTE = {
  fy1: [/nettokraft/i, /huvudström/i, /begynnelsefart/i, /flytkraft/i],
  fy2: [/nettokraft/i, /kinetisk/i, /utbredningshastighet/i],
  ma1: [HASTIGHET],
  matf1: [HASTIGHET, /startvillkor/i],
  mato1: [HASTIGHET, /vågrät|lodrät/i, /\bm(ax|in)punkt/i, /horisontelltt|vertikaltt/i],
  mato2: [HASTIGHET, /(vertikal|horisontell|linjär)a? asymptot/i, /realaxeln|den den/i, /\bm(ax|in)punkt/i, /jämviktslinje/i, /generella lösning/i],
};

for (const [kurs, regler] of Object.entries(UTE)) test(`${kurs}: samma term genom hela kursen`, () => {
  const fel = [];
  for (const q of banker[kurs]) for (const s of strangar(q)) {
    const text = s.replace(/<img[^>]*>/g, '');
    for (const re of regler) { const m = text.match(re); if (m) fel.push(`${q.id}: ${text.slice(Math.max(0, m.index - 20), m.index + 40)}`); }
  }
  assert.deepEqual(fel, []);
});

test('flervalskortens rättSvar är fortfarande ett av alternativen', () => {
  const fel = [];
  for (const id of ['1.405', '1.406', '1.408', '2.467', '4.420']) {
    const q = banker.mato2.find((x) => x.id === id);
    if (q.alternativ && !q.alternativ.some((a) => a.ratt)) fel.push(id);
  }
  assert.deepEqual(fel, []);
});
