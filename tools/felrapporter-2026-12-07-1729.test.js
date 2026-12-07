// Felrapporter 2026-12-07 17:29. Logg: agent/FELRAPPORTER_2026-12-07_1729.md
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const vm = require('vm');

const las = (fil) => {
  const c = {window: {}};
  vm.runInNewContext(fs.readFileSync(fil, 'utf8'), c);
  return Object.values(c.window).find((v) => Array.isArray(v) && v.length > 100);
};
const mato1 = las('uppgiftermato1.js'), matf1 = las('uppgiftermatf1.js'), ma2 = las('uppgifterma2.js');
const q = (b, id) => b.find((x) => x.id === id);

test('mato1 3.732: samma skala på x- och y-axeln', () => {
  const t = q(mato1, '3.732').t;
  const lodlinjer = [...t.matchAll(/<line x1="([\d.]+)" y1="[\d.]+" x2="\1"/g)].map((m) => Number(m[1]));
  const vagrata = [...t.matchAll(/<line x1="[\d.]+" y1="([\d.]+)" x2="[\d.]+" y2="\1"/g)].map((m) => Number(m[1]));
  const steg = (v) => Math.min(...v.slice(1).map((x, i) => Math.abs(x - v[i])).filter((d) => d > 1));
  assert.ok(Math.abs(steg(lodlinjer) - steg(vagrata)) < 0.5, `${steg(lodlinjer)} ${steg(vagrata)}`);
  assert.match(t, /aria-label="Kvartscirkel med radien 4/);
});

test('matf1 2.195: facit med division med rest', () => {
  const u = q(matf1, '2.195');
  assert.match(u.s, /12\\cdot28=336/);
  assert.match(u.s, /facit-rubrik">Division med rest: \\\(/);
  assert.ok(!/Byt varje tal mot dess rest/.test(u.s));
  assert.strictEqual(u.rättSvar, 11);
});

test('ma2 1.1140: miniräknare tillåten, svaret oförändrat', () => {
  const u = q(ma2, '1.1140');
  assert.strictEqual(u.miniräknare, true);
  assert.strictEqual(u.rättSvar, -40);
  assert.match(u.s, /\\frac\{32\}\{-0\{,\}8\}=-40/);
});

test('matf1 1.717 b: minst en miss, 1 − 0,8^7', () => {
  const u = q(matf1, '1.717');
  assert.strictEqual(u.rättSvar[1], '61741/78125');
  assert.ok(Math.abs(61741 / 78125 - (1 - 0.8 ** 7)) < 1e-15);
  assert.match(u.t, /missar mitten minst en gång/);
  assert.strictEqual(u.spelDelar[1].fraga, 'Hur stor är sannolikheten att hon missar mitten minst en gång?');
  assert.match(u.spelDelar[1].t, /missar mitten minst en gång/);
  assert.ok(!/78124/.test(JSON.stringify(u)));
});
