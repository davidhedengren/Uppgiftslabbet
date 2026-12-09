// Felrapport Fy1 2.8 (2026-12-09): mätpunkterna får inte ligga på den anpassade linjen.
// Eleven ska behöva läsa av punkter på linjen som inte är mätvärden. Logg: agent/FELRAPPORTER_2026-12-09_0937.md
// Samma dag kompletterat: linjen går genom ett rutkryss, nya lutningar i 2.8, 2.173, 2.174 och 5.464
// (agent/FY_ANPASSAD_LINJE_RUTKRYSS_2026-12-09.md, tools/fy-anpassad-linje-rutkryss-2026-12-09.test.js).
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const vm = require('vm');

function bank(fil, namn) {
  const c = {window: {}};
  vm.runInNewContext(fs.readFileSync(fil, 'utf8'), c);
  return c.window[namn];
}
const fy1 = bank('uppgifter.js', 'BANK');
const fy2 = bank('uppgifter2.js', 'BANK2');
const hitta = (b, id) => b.find((u) => u.id === id);

function strangar(o, ut = []) {
  if (typeof o === 'string') ut.push(o);
  else if (Array.isArray(o)) o.forEach((v) => strangar(v, ut));
  else if (o && typeof o === 'object') Object.values(o).forEach((v) => strangar(v, ut));
  return ut;
}

// id: linjens lutning och skärning i diagrammets enheter, största axelvärden.
const FY1 = {
  '2.8': [8.0, 0],
  '2.39': [2.0, 0],
  '2.171': [0.4, 0],
  '2.172': [0.9, 0],
  '2.173': [140, 100],
  '2.174': [7.2, 0],
};

function data(svg) {
  const xt = [...svg.matchAll(/x="([\d.]+)" y="[\d.]+" text-anchor="middle">([\d,. ]+)<\/text>/g)]
    .map((m) => [Number(m[1]), Number(m[2].replace(/ /g, '').replace(',', '.'))]);
  const yt = [...svg.matchAll(/x="[\d.]+" y="([\d.]+)" text-anchor="end">([\d,. ]+)<\/text>/g)]
    .map((m) => [Number(m[1]) - 4, Number(m[2].replace(/ /g, '').replace(',', '.'))]);
  const kx = (xt[1][0] - xt[0][0]) / xt[1][1];
  const ky = (yt[0][0] - yt[1][0]) / yt[1][1];
  const punkter = [...svg.matchAll(/<circle cx="([\d.]+)" cy="([\d.]+)" r="4" class="matpunkt"\/>/g)]
    .map((m) => [(Number(m[1]) - xt[0][0]) / kx, (yt[0][0] - Number(m[2])) / ky]);
  return {punkter, xsteg: xt[1][1], ymax: yt[yt.length - 1][1]};
}

for (const [id, [k, m0]] of Object.entries(FY1)) {
  test(`Fy1 ${id}: mätpunkterna sprider sig runt linjen och ligger inte i rutnätets avläsningspunkter`, () => {
    const q = hitta(fy1, id);
    const svgs = new Set(strangar(q).flatMap((s) => s.match(/<svg[^]*?<\/svg>/g) || []).filter((s) => s.includes('matpunkt')));
    assert.strictEqual(svgs.size, 1, 'samma figur i uppgift och delkort');
    const {punkter, xsteg, ymax} = data([...svgs][0]);
    assert.ok(punkter.length >= 5);
    for (const [v, m] of punkter) {
      const avv = Math.abs(m - (k * v + m0));
      assert.ok(avv >= 0.02 * ymax, `${id}: punkten (${v.toFixed(2)}, ${m.toFixed(1)}) ligger för nära linjen`);
      const iRutnat = Math.abs(v / xsteg - Math.round(v / xsteg)) < 0.02;
      assert.ok(!iRutnat, `${id}: punkten V=${v.toFixed(2)} ligger på en rutnätslinje`);
    }
    // Minsta kvadrat-anpassningen ska fortfarande ge linjen (facit är oförändrat).
    const n = punkter.length;
    let kk;
    if (m0 === 0) kk = punkter.reduce((a, [v, m]) => a + v * m, 0) / punkter.reduce((a, [v]) => a + v * v, 0);
    else {
      const mv = punkter.reduce((a, [v]) => a + v, 0) / n;
      const mm = punkter.reduce((a, [, m]) => a + m, 0) / n;
      kk = punkter.reduce((a, [v, m]) => a + (v - mv) * (m - mm), 0) / punkter.reduce((a, [v]) => a + (v - mv) ** 2, 0);
    }
    assert.ok(Math.abs(kk - k) / k < 0.015, `${id}: anpassningen ${kk} skiljer sig från linjen ${k}`);
  });
}

test('Fy1 2.8: facit läser av rutkrysset på linjen', () => {
  const q = hitta(fy1, '2.8');
  assert.strictEqual(q.rättSvar, 8.0);
  assert.match(q.s, /\(20 cm³, 160 g\), där linjen går genom ett\s+rutkryss/);
});

test('Fy2 5.464: galaxerna ligger inte på linjen, och ingen punkt P är given', () => {
  const q = hitta(fy2, '5.464');
  const svg = q.t.match(/<svg[^]*?<\/svg>/)[0];
  const {punkter} = data(svg);
  assert.strictEqual(punkter.length, 7);
  for (const [d, v] of punkter) assert.ok(Math.abs(v - 75 * d) >= 700, `galaxen (${d}, ${v}) ligger på linjen`);
  assert.doesNotMatch(q.t, /markerade punkten/);
  assert.strictEqual(q.rättSvar, 75.0);
});
