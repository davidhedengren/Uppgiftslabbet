/* Kvalitetslyftet omgång 265: punkter på en cirkel ligger på cirkeln, och en vit textkant ligger bakom sin text. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const attr = (s, n) => (s.match(new RegExp(`(?:^|\\s)${n}="([^"]*)"`)) || [])[1];
const figurer = q => ['t', 's'].flatMap(k => (q[k] || '').match(/<svg[\s\S]*?<\/svg>/g) || []);
const ma4 = bank('uppgiftermato2'), kort = new Map(ma4.map(q => [q.id, q]));

test('Cirkeln följer rutnätet i de nio komplexa talplanen', () => {
  for (const id of ['4.571', '4.577', '4.584', '4.586', '4.590', '4.593', '4.596', '4.598', '4.599']) {
    const s = figurer(kort.get(id))[0], xs = new Set(), ys = new Set();
    for (const [r] of s.matchAll(/<line\b[^>]*stroke="#e3e9f0"[^>]*>/g)) {
      if (attr(r, 'x1') === attr(r, 'x2')) xs.add(+attr(r, 'x1')); else ys.add(+attr(r, 'y1'));
    }
    const steg = m => (Math.max(...m) - Math.min(...m)) / (m.size - 1);
    const ellipser = [...s.matchAll(/<ellipse\b[^>]*>/g)].map(m => m[0]).filter(e => +attr(e, 'rx') > 30);
    assert.ok(ellipser.length, id);
    for (const e of ellipser) assert.ok(Math.abs(attr(e, 'ry') / attr(e, 'rx') - steg(ys) / steg(xs)) < 0.003, id);
  }
  // rötterna ligger på cirkeln
  for (const id of ['4.593', '4.596', '4.598', '4.599']) {
    const s = figurer(kort.get(id))[0], e = s.match(/<ellipse\b[^>]*>/)[0];
    const p = [...s.matchAll(/<circle\b[^>]*r="5"[^>]*>/g)].map(m => m[0]);
    assert.ok(p.length >= 3, id);
    for (const c of p) assert.ok(Math.abs(Math.hypot((attr(c, 'cx') - attr(e, 'cx')) / attr(e, 'rx'), (attr(c, 'cy') - attr(e, 'cy')) / attr(e, 'ry')) - 1) < 0.01, `${id} ${c}`);
  }
});

test('Ingen vit textkant ligger kvar där texten inte längre står', () => {
  const fel = [];
  for (const q of ma4) for (const s of figurer(q)) {
    const T = [...s.matchAll(/<text\b([^>]*)>([\s\S]*?)<\/text>/g)].map(m => ({x: +attr(m[1], 'x'), y: +attr(m[1], 'y'), vit: /^#fff(fff)?$/i.test(attr(m[1], 'fill') || ''), v: m[2]}));
    for (const h of T.filter(t => t.vit)) {
      const tvilling = T.filter(t => !t.vit && t.v === h.v);
      if (tvilling.length && !tvilling.some(t => Math.hypot(t.x - h.x, t.y - h.y) < 0.6)) fel.push(`${q.id}: ${h.v}`);
    }
  }
  assert.deepEqual(fel, []);
});
