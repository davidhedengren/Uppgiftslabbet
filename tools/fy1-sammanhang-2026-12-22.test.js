// Omgång 19: egna sammanhang i Fy1, delfrågor som lista, vanligt språk i Ma4 och {,} i formler (2026-12-22).
const test = require('node:test');
const a = require('node:assert/strict');
const fs = require('fs');
const path = require('path');

const las = f => { const s = fs.readFileSync(path.join(__dirname, '..', f), 'utf8'); return JSON.parse(s.slice(s.indexOf('['), s.lastIndexOf(']') + 1)); };
const F1 = Object.fromEntries(require('./grundenheter.js')(las('uppgifter.js'), 'fy1').map(u => [u.id, u]));
const M4 = las('uppgiftermato2.js');
const nara = (x, y, id) => a.ok(Math.abs(x - y) <= Math.abs(y) * 0.006, `${id}: ${x} ≠ ${y}`);

test('svaren stämmer med talen i de omskrivna Fy1-korten', () => {
  const g = 9.82, R = id => [].concat(F1[id].rättSvar);
  nara(R('5.343')[0], 20 - 6, '5.343'); nara(R('5.332')[0], 900 / .75, '5.332'); a.equal(R('4.13')[0], +(160 / (50 * g)).toFixed(2));
  nara(R('5.527')[0], 6.2 * g * (1.90 - .82), '5.527'); nara(R('6.141')[0], 100 * 2.40 / 1.50, '6.141'); nara(R('7.137')[0], 4180 * 34 * 80, '7.137');
  nara(R('8.400')[0], (12 - 8.8) / 45, '8.400'); nara(R('8.205')[0], .070 * 4, '8.205'); nara(R('8.840')[0], 24e-9 / 1.602e-19, '8.840');
  [2 * 3600, 3.7 * 7.2, 2 / .45].forEach((v, i) => nara(R('8.156')[i], v, '8.156'));
  nara(R('9.173')[0], .012 / 60 * 1000, '9.173'); nara(R('9.168')[0], 1.5 * 4.2, '9.168'); nara(R('9.191')[0], 110 * .25 * 1.25, '9.191');
  nara(R('9.189')[0], .45 * 20 + 2.6, '9.189'); nara(R('5.789')[0], 800 * .05 ** 2 / 2, '5.789'); nara(R('4.43')[0], 1.4 * g / 95 * 100, '4.43');
  nara(R('6.278')[0], 11.5 / (11.5 - 6.5) * 1000, '6.278'); nara(R('7.99')[0], .23 * (2.1 * 14 + 334 + 4.18 * 30), '7.99');
  [5.4 * g * 3, Math.sqrt(2 * g * 3), Math.sqrt(2 * g * 2)].forEach((v, i) => nara(R('5.475')[i], v, '5.475'));
  [7 * 2400 / 365, 100 / (2400 / 365), 50 / (2400 / 365)].forEach((v, i) => nara(R('9.98')[i], v, '9.98'));
  a.ok(!/sten/i.test(JSON.stringify([F1['5.475'].t, F1['5.475'].spelDelar, F1['5.475'].s])));
});

test('a), b) och c) står i en lista i Fy1, inte i löpande text', () => {
  const fel = Object.values(F1).filter(u => !u.historisk && !/<ol|<table/.test(u.t) && /(^|>)\s*(<strong>)?a\)/.test(u.t) && /(^|>)\s*(<strong>)?b\)/.test(u.t)).map(u => u.id);
  a.deepEqual(fel, []);
});

test('Ma4-delfrågor säger inte "för denna del", och decimalkomma har klamrar', () => {
  const fel = [];
  for (const u of M4) for (const h of [u.t, u.spelIntro, ...(u.spelDelar || []).flatMap(d => [d.t, d.fraga])]) {
    if (/ör denna del/.test(h || '')) fel.push(u.id);
    for (const m of String(h || '').matchAll(/\\\(.*?\\\)|\\\[.*?\\\]/gs)) if (/(=|\\lt|\\gt|&lt;|&gt;|P\()\s*-?\d+,\d+(?!\d*[,;])/.test(m[0])) fel.push(`${u.id} ${m[0].slice(0, 40)}`);
  }
  a.deepEqual([...new Set(fel)], []);
});
