// Omgång 118: tabeller används när de behövs, och variabler i tabeller är formler.
const test = require('node:test'), assert = require('node:assert'), fs = require('fs'), path = require('path');
const las = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const B = Object.fromEntries(['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'].map(f => [f, las(f)]));
const rutor = q => [...JSON.stringify([q.t, q.s, q.spelIntro, q.alternativ, q.spelDelar]).matchAll(/<t[hd]\b[^>]*>(.*?)<\/t[hd]>/g)].map(m => m[1]);
const KOD = new Set(['uppgifterma1 6.433']); // x är en programvariabel

test('variabler i tabellernas rutor är formler', () => {
  const fel = [];
  for (const [f, bank] of Object.entries(B)) for (const q of bank) if (!KOD.has(f + ' ' + q.id))
    for (const r of rutor(q)) if (/^([a-z]|[a-zA-Z]\([a-z]\))( \([^()]*\))?$/.test(r)) fel.push(`${f} ${q.id}: ${r}`);
  assert.deepStrictEqual(fel, []);
});

test('negativa tal i tabeller har minustecken', () => {
  const fel = [];
  for (const [f, bank] of Object.entries(B)) for (const q of bank) for (const r of rutor(q)) if (/^-\d/.test(r)) fel.push(`${f} ${q.id}: ${r}`);
  assert.deepStrictEqual(fel, []);
});

test('Ma3c: ett par givna värden står i frågan, inte i en egen tabell', () => {
  for (const q of B.uppgiftermato1) {
    assert.doesNotMatch(q.t, /<th[^>]*>(Givet|Givet värde|Storhet|Villkor|Händelse|Kostnad|x-värde)<\/th>/, q.id);
    if (/tabell/i.test(q.t.replace(/teckentabell/gi, '').replace(/<[^>]+>/g, ' '))) assert.match(q.t, /<table|<svg|<img/, q.id);
  }
});

test('de omskrivna korten har rätt svar', () => {
  const Q = id => B.uppgiftermato1.find(q => q.id === id), nar = (a, b) => assert.ok(Math.abs(a - b) < 1e-3 * Math.max(1, Math.abs(b)), `${a} ${b}`);
  nar(Q('5.16')['rättSvar'], 3000 * (1.04 ** 2 + 1.04 + 1));
  assert.equal(Q('1.934')['rättSvar'], 360 / 60);
  assert.equal(Q('2.1181')['rättSvar'], 38 + 3 * 12);
  nar(Q('2.1195')['rättSvar'], 12 / 80);
  nar(Q('2.1199')['rättSvar'], Math.log(1.1));
  assert.equal(Q('2.1203')['rättSvar'], Math.sqrt(4 * 25));
  assert.equal(Q('2.1205')['rättSvar'], 4 - (10 - 4) / 2);
  nar(Q('2.1212')['rättSvar'], Math.log(4) / 0.2);
  assert.equal(Q('3.1216')['rättSvar'], 2 - (5 - (3 - 4)));
  assert.equal(Q('2.1246')['rättSvar'], 3 * (120 - 85));
  const [x, y] = [8.4, 2.4]; // 4.169: båda villkoren är uppfyllda med likhet
  nar(3 * x + 2 * y, 30); nar(2 * x + 3 * y, 24); nar(5 * x + 4 * y, 51.6);
  assert.match(Q('4.169').s, /51,6 tusen kronor/);
});
