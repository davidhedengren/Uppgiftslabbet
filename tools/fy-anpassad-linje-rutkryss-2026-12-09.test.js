'use strict';
/* Felrapport Fy1 2.8 (2026-12-09): i diagram med mätpunkter och en redan anpassad linje ska punkterna spridas
   tydligt, så att eleven måste läsa av punkter på linjen och inte på mätvärdena. Linjen ska gå exakt genom ett
   rutkryss långt ut. Gäller Fy1 2.8, 2.39, 2.171–2.174 och Fy2 5.464 (tools/fy-anpassad-linje-rutkryss-2026-12-09.py).
   Testet läser figurerna: rutnätets linjer och etiketter, den röda linjen och mätpunkterna. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), vm = require('node:vm'), path = require('node:path');
const bank = (f) => { const c = { window: {} }; vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', f), 'utf8'), c); return Object.values(c.window).find(Array.isArray); };
const B = { 'uppgifter.js': bank('uppgifter.js'), 'uppgifter2.js': bank('uppgifter2.js') };
const KORT = { '2.8': 'uppgifter.js', '2.39': 'uppgifter.js', '2.171': 'uppgifter.js', '2.172': 'uppgifter.js', '2.173': 'uppgifter.js', '2.174': 'uppgifter.js', '5.464': 'uppgifter2.js' };
const get = (id) => { const t = B[KORT[id]].find((x) => x.id === id); assert.ok(t, id); return t; };
const tal = (s) => Number(s.replace(/\s/g, '').replace(',', '.'));

function las(svg) {
  const v = [], h = [];
  for (const m of svg.matchAll(/<line x1="([\d.]+)" y1="46" x2="\1" y2="276"\/><text[^>]*>([^<]+)<\/text>/g)) v.push([+m[1], tal(m[2])]);
  for (const m of svg.matchAll(/<line x1="65" y1="([\d.]+)" x2="460" y2="\1"\/><text[^>]*>([^<]+)<\/text>/g)) h.push([+m[1], tal(m[2])]);
  const sx = (px) => v[0][1] + (px - v[0][0]) * (v.at(-1)[1] - v[0][1]) / (v.at(-1)[0] - v[0][0]);
  const sy = (py) => h[0][1] + (py - h[0][0]) * (h.at(-1)[1] - h[0][1]) / (h.at(-1)[0] - h[0][0]);
  const l = svg.match(/<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)" stroke="#B43123" stroke-width="3" stroke-linecap/);
  const [x1, y1, x2, y2] = [sx(+l[1]), sy(+l[2]), sx(+l[3]), sy(+l[4])];
  const k = (y2 - y1) / (x2 - x1), b = y1 - k * x1;
  const pts = [...svg.matchAll(/<circle cx="([\d.]+)" cy="([\d.]+)" r="4" class="matpunkt"/g)].map((m) => [sx(+m[1]), sy(+m[2])]);
  return { gx: v.map((x) => x[1]), gy: h.map((x) => x[1]), k, b, pts, ymax: h.at(-1)[1] };
}

const VAR = { '2.8': [8.0, 0], '2.39': [2.0, 0], '2.171': [0.4, 0], '2.172': [0.9, 0], '2.173': [140, 100], '2.174': [7.2, 0], '5.464': [75, 0] };

test('linjen går genom ett rutkryss långt ut och är anpassad till de spridda mätpunkterna', () => {
  for (const id of Object.keys(KORT)) {
    const t = get(id), svgs = [t.t, t.spelIntro, ...(t.spelDelar || []).map((d) => d.t)].filter(Boolean).map((s) => s.match(/<svg[\s\S]*?<\/svg>/)[0]);
    assert.ok(svgs.every((s) => s === svgs[0]), id + ': samma figur i alla delar');
    const f = las(svgs[0]), [k, b] = VAR[id];
    assert.ok(Math.abs(f.k - k) < 1e-3 * k && Math.abs(f.b - b) < 1e-3 * f.ymax, `${id}: linjen ${f.k}, ${f.b}`);
    const kryss = f.gx.filter((x) => x >= 0.6 * f.gx.at(-1)).flatMap((x) => f.gy.filter((y) => Math.abs(k * x + b - y) < 1e-9 * f.ymax).map((y) => [x, y]));
    assert.ok(kryss.length >= 1, id + ': inget rutkryss på linjen långt ut');
    // Minstakvadratanpassning: genom origo, eller med skärning för flaskan i 2.173.
    const xs = f.pts.map((p) => p[0]), ys = f.pts.map((p) => p[1]), n = xs.length;
    let kf;
    if (b === 0) kf = xs.reduce((s, x, i) => s + x * ys[i], 0) / xs.reduce((s, x) => s + x * x, 0);
    else { const mx = xs.reduce((a, c) => a + c) / n, my = ys.reduce((a, c) => a + c) / n; kf = xs.reduce((s, x, i) => s + (x - mx) * (ys[i] - my), 0) / xs.reduce((s, x) => s + (x - mx) ** 2, 0); }
    assert.ok(Math.abs(kf - k) < 0.005 * k, `${id}: anpassningen ger ${kf}`);
    for (const [x, y] of f.pts) {
      assert.ok(Math.abs(y - (k * x + b)) >= 0.034 * f.ymax, `${id}: (${x}, ${y}) ligger för nära linjen`);
      assert.ok(!f.gx.some((g) => Math.abs(g - x) < 1e-6), `${id}: (${x}, ${y}) på en lodrät rutnätslinje`);
    }
  }
});

test('lutning från skärningen och en enskild mätpunkt ger fel svar', () => {
  for (const id of Object.keys(KORT)) {
    const t = get(id), f = las(t.t.match(/<svg[\s\S]*?<\/svg>/)[0]), [k, b] = VAR[id];
    const r = Array.isArray(t.rättSvar) ? t.rättSvar : [t.rättSvar], tol = Array.isArray(t.tolerans) ? t.tolerans : [t.tolerans];
    const i = { '2.39': 1, '2.173': 0 }[id] ?? 0, skala = id === '2.173' ? 100 : 1;
    if (r[i] == null) continue;   // 2.174 rättas för hand
    assert.ok(Math.abs(r[i] - k / skala) < 1e-9, `${id}: rättSvar ${r[i]}`);
    for (const [x, y] of f.pts) assert.ok(Math.abs((y - b) / x / skala - k / skala) > tol[i], `${id}: (${x}, ${y}) ger rätt lutning`);
  }
});

test('svar och facit stämmer med linjen', () => {
  assert.deepEqual([...get('2.39').rättSvar], [40, 2]);
  assert.match(get('2.39').s, /inte den närmaste mätpunkten/);
  assert.deepEqual([...get('2.173').rättSvar], [1.4, 100]);
  assert.equal(get('2.173').spelDelar[1].s.includes('100\\ \\mathrm g'), true);
  assert.match(get('2.174').s, /7\{,\}2/);
  assert.match(get('2.8').s, /\(20 cm³, 160 g\)/);
  assert.match(get('2.172').s, /\(200 cm³, 180 g\)/);
  const h = get('5.464');
  assert.doesNotMatch(h.t, /markerade punkten|17 000/);
  assert.match(h.s, /280\\ \\mathrm\{Mpc\}/);
});
