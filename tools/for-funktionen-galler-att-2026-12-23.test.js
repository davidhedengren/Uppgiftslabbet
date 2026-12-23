'use strict';
// Omgång 97: läraren vill inte att frågor börjar med "Funktionen f ges av" (felrapport 1.65, 2026-12-07).
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const rot = path.join(__dirname, '..');
const las = (fil) => { const w = {}; new Function('window', fs.readFileSync(path.join(rot, fil), 'utf8'))(w); return Object.values(w)[0]; };
const banker = { ma1: las('uppgifterma1.js'), matf1: las('uppgiftermatf1.js'), mato1: las('uppgiftermato1.js'), mato2: las('uppgiftermato2.js') };
const ren = (s) => String(s || '').replace(/<svg[\s\S]*?<\/svg>|<img[^>]*>/g, '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
const texter = (q) => [q.t, q.spelIntro, ...(q.spelDelar || []).flatMap((d) => [d.t, d.fraga])].map(ren).filter(Boolean);

test('ingen fråga skriver "Funktionen f ges av" eller "Polynomet p ges av"', () => {
  const fel = [];
  const re = /\bFunktionen( \\\(\w\\\))? ges av|\bFunktionerna( \\\(f\\\) och \\\(g\\\))? ges av|\bPolynomet( \\\(\w\\\))? ges av|\bEn (potens|exponential)?funktion ges av \\\(/;
  for (const [kurs, bank] of Object.entries(banker)) for (const q of bank) for (const t of texter(q)) if (re.test(t)) fel.push(`${kurs} ${q.id}: ${t.slice(0, 80)}`);
  assert.deepEqual(fel, []);
});

test('korta frågor nämner samma funktion på båda sidor om "då"', () => {
  let n = 0;
  for (const kurs of ['ma1', 'matf1', 'mato2']) for (const q of banker[kurs]) {
    const m = ren(q.t).match(/^(?:Bestäm|Beräkna)(?: det exakta värdet av)? \\\((\w)[('^].* då \\\((\w)\(\w\)=.*\\\)\.$/);
    if (!m) continue;
    n++;
    assert.equal(m[1], m[2], `${kurs} ${q.id}`);
  }
  assert.ok(n >= 30, `bara ${n} korta frågor hittades`);
});

test('inledningen före en delfråga är en hel mening', () => {
  for (const id of ['2.06', '2.69']) assert.match(banker.mato2.find((q) => q.id === id).spelIntro, /^<p>För funktionen \\\(f\\\) gäller att \\\(f\(x\)=.*\\\)\.<\/p>$/);
  assert.match(ren(banker.mato2.find((q) => q.id === '2.154').t), /Noah försöker derivera täljare och nämnare var för sig/);
});
