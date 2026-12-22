// Omgång 24: rimliga värden och fel föremål (Fy1 och Ma3c).
const { test } = require('node:test');
const assert = require('node:assert');
const fs = require('node:fs');
const path = require('node:path');
const las = (fil) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const fy1 = las('uppgifter.js'), ma3 = las('uppgiftermato1.js');
const tal = (s) => +s.replace(',', '.');
const alla = (q) => [q.t, q.spelIntro, ...(q.spelDelar || []).map((d) => d.t)].join(' ').replace(/<[^>]+>/g, ' ');

test('bensin ger 30–36 MJ per liter eller 42–46 MJ per kg', () => {
  const fel = [];
  for (const q of fy1) {
    const t = alla(q).replace(/[\u00a0]/g, ' ');
    if (!/bensin/i.test(t)) continue;
    for (const m of t.matchAll(/(\d+(?:,\d+)?) MJ per (liter|kg)/g)) {
      const [a, b] = m[2] === 'liter' ? [30, 36] : [42, 46];
      if (tal(m[1]) < a || tal(m[1]) > b) fel.push(`${q.id}: ${m[0]}`);
    }
  }
  assert.deepStrictEqual(fel, []);
});

test('de nya värdena ger de skrivna svaren', () => {
  const q = fy1.find((x) => x.id === '5.598');
  assert.deepStrictEqual(q.rättSvar.map((x) => +x.toPrecision(3)), [4480, 512, 114]);
  assert.strictEqual(+fy1.find((x) => x.id === '5.599').rättSvar[1].toPrecision(3), 25.5);
  assert.match(fy1.find((x) => x.id === '5.113').s, /\\frac\{6000\}\{240\}=25/);
});

test('ingen simmare simmar 4,9 m/s och ingen boll faller med 4 m/s²', () => {
  assert.doesNotMatch(alla(fy1.find((x) => x.id === '3.28')), /simmar/);
  const fel = ma3.filter((q) => /\bboll/i.test(q.t) && /(kastas|höjd)/i.test(q.t)).filter((q) => {
    const m = q.t.replace(/<svg[\s\S]*?<\/svg>/g, '').match(/h\(t\)=[^\\]*?(\d+(?:\{,\}\d+)?)t\^2/);
    return m && Math.abs(tal(m[1].replace('{,}', ',')) - 4.95) > 0.1;
  }).map((q) => q.id);
  assert.deepStrictEqual(fel, []);
});
