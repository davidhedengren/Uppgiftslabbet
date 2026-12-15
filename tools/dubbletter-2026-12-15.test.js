// Exakta dubbletter (2026-12-15, tools/dubbletter-2026-12-15.py, agent/DUBBLETTER_2026-12-15.md).
// Ingen uppgift får ha samma uppgiftstext och samma figur som en annan uppgift i samma bank, utom uppgifter som
// skiljer sig i svarsalternativen. De 13 omskrivna kopiorna har kvar sina svar efter kontrollräkning.
const test = require('node:test');
const a = require('node:assert/strict');
const fs = require('fs');
const path = require('path');

const ROT = path.join(__dirname, '..');
const las = f => { const s = fs.readFileSync(path.join(ROT, f), 'utf8'); return JSON.parse(s.slice(s.indexOf('['), s.lastIndexOf(']') + 1)); };
const BANKER = ['uppgifter.js', 'uppgifter2.js', 'uppgifterma1.js', 'uppgifterma2.js', 'uppgiftermato1.js', 'uppgiftermato2.js', 'uppgiftermatf1.js', 'uppgifterai.js'];
const norm = h => String(h || '').replace(/\s+/g, ' ').trim();

test('ingen uppgiftstext finns två gånger i samma bank', () => {
  for (const f of BANKER) {
    const sett = new Map();
    for (const u of las(f)) {
      if (u.historisk || !u.t) continue;
      const alt = JSON.stringify((u.alternativ || []).map(x => (x && x.txt) || x));
      const k = norm(u.t) + '|' + alt;
      a.ok(!sett.has(k), `${f}: ${u.id} har samma text som ${sett.get(k)}`);
      sett.set(k, u.id);
    }
  }
});

test('de omskrivna kopiorna', () => {
  const ma2 = Object.fromEntries(las('uppgifterma2.js').map(u => [u.id, u]));
  const sq = Math.sqrt;
  a.deepEqual(ma2['1.312'].rättSvar, [80, 70]);
  a.equal(120 * 80 + 80 * 70, 15200);
  a.deepEqual(ma2['1.293'].rättSvar, ['2', '-1', '3']);
  a.deepEqual(ma2['1.294'].rättSvar, ['18', '16', '13']);
  a.equal(18 + 16 + 13, 47); a.equal(2 * 18 + 16, 52); a.equal(18 + 2 * 13, 44);
  a.deepEqual(ma2['6.01'].rättSvar, [-13, 13]);
  a.equal(ma2['2.603'].rättSvar, 10000);
  a.ok(Math.abs(80 * 1.25 ** ma2['2.702'].rättSvar - 500) < 3);
  for (const x of ma2['2.695'].rättSvar) a.equal(2 * (x - 3) ** 2, 32);
  a.equal(ma2['2.697'].rättSvar, 9); a.equal(sq(9 + 7), 9 - 5); a.notEqual(sq(2 + 7), 2 - 5);
  for (const x of ma2['2.701'].rättSvar) a.equal(2 * x * x + x - 6, 0);
  a.ok(Math.abs(2 * ma2['2.1819'].rättSvar ** 3 - 90) < 1e-9);
  a.equal(ma2['1.1468'].rättSvar, '(5x-3)(5x+3)');
  a.equal(las('uppgifterma1.js').find(u => u.id === '1.1346').rättSvar, 21);
  const fy = las('uppgifter2.js').find(u => u.id === '2.517');
  const w = 2 * Math.PI * 196;
  a.ok(Math.abs(fy.rättSvar[0] - 1.5e-3 * w) < 1e-9 && Math.abs(fy.rättSvar[1] - 1.5e-3 * w * w) < 1e-6);
  a.ok(fy.spelDelar.every(d => d.t.startsWith(fy.spelIntro)), 'delkorten delar inledningen');
});
