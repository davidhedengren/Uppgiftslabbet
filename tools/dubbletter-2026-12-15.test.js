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

// Ma4: inget Kunskapsgymmet-delkort (inledning + fråga) får finnas i två olika uppgifter
// (tools/ma4-delkortsdubbletter-2026-12-15.py, 65 delkort i 43 uppgifter).
test('Ma4: inga identiska delkort i olika uppgifter', () => {
  const sett = new Map();
  for (const u of las('uppgiftermato2.js')) {
    if (u.historisk) continue;
    for (const d of u.spelDelar || []) {
      const k = norm(d.t || ((u.spelIntro || '') + (d.fraga || '')));
      if (k.length <= 20) continue;
      a.ok(!sett.has(k) || sett.get(k) === u.id, `${u.id}${d.etikett} är identiskt med ett delkort i ${sett.get(k)}`);
      if (!sett.has(k)) sett.set(k, u.id);
    }
  }
});

test('Ma4: de nya delkorten har rätt svar', () => {
  const B = Object.fromEntries(las('uppgiftermato2.js').map(u => [u.id, u]));
  const rs = (id, et) => { const u = B[id]; return u.rättSvar[u.spelDelar.findIndex(d => d.etikett === et)]; };
  const r = Math.PI / 180, nara = (x, y) => Math.abs(x - y) < 1e-9;
  a.ok(nara(Math.cos(165 * r), -(Math.sqrt(6) + Math.sqrt(2)) / 4) && rs('1.39', 'a') === '-(sqrt(6)+sqrt(2))/4');
  a.ok(nara(Math.sin(195 * r), (Math.sqrt(2) - Math.sqrt(6)) / 4) && rs('1.39', 'b') === '(sqrt(2)-sqrt(6))/4');
  a.ok(nara(Math.cos(285 * r), (Math.sqrt(6) - Math.sqrt(2)) / 4) && rs('1.39', 'd') === '(sqrt(6)-sqrt(2))/4');
  a.ok(nara(Math.sin(165 * r), (Math.sqrt(6) - Math.sqrt(2)) / 4) && nara(Math.cos(195 * r), -(Math.sqrt(6) + Math.sqrt(2)) / 4));
  a.ok(nara(rs('1.131', 'a')[1], Math.atan2(3, 4) / r) && rs('1.131', 'a')[0] === 5);
  a.ok(nara(Math.tan(240 * r), Math.sqrt(3)) && nara(Math.tan(210 * r), Math.sqrt(3) / 3) && nara(Math.cos(-120 * r), -0.5));
  a.deepEqual(rs('1.71', 'c'), ['120', '300']); a.ok(nara(Math.tan(120 * r), -Math.sqrt(3)) && nara(Math.tan(300 * r), -Math.sqrt(3)));
  a.deepEqual(rs('1.92', 'c'), [30, 210]);
  a.equal(rs('3.213', 'c'), 6); a.equal(rs('3.226', 'a'), 16); a.equal(rs('3.226', 'd'), 4); a.equal(rs('3.34', 'a'), 12);
  a.equal(rs('3.47', 'd'), 0.5); a.equal(rs('3.85', 'd'), 3); a.equal(rs('3.86', 'b'), 5); a.equal(rs('3.86', 'c'), 2);
  a.equal(rs('4.47', 'c'), 17); a.equal(rs('4.47', 'a'), '14+5*i'); a.equal(rs('4.47', 'b'), '8-6*i'); a.equal(rs('4.119', 'a'), '-1+2*i');
  // polynomdivisionerna: kvot gånger nämnare ska ge täljaren
  const pol = (k, n, x) => k(x) * n(x);
  for (const x of [-2, 0.5, 3, 7]) {
    a.ok(nara(pol(t => t * t + 3 * t + 9, t => t - 3, x), x ** 3 - 27));
    a.ok(nara(pol(t => t * t - 2 * t + 4, t => t + 2, x), x ** 3 + 8));
    a.ok(nara(pol(t => t * t + 3, t => t * t + 2, x), x ** 4 + 5 * x ** 2 + 6));
    a.ok(nara(pol(t => 2 * t * t - 5 * t + 2, t => t + 3, x), 2 * x ** 3 + x ** 2 - 13 * x + 6));
  }
  a.deepEqual(rs('4.312', 'b'), ['2*x^2-5*x+2', 0]);
});
