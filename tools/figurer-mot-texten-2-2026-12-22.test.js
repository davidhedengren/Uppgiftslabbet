// Kvalitetslyftet omgång 41: figurerna i Ma3c och Ma4 stämmer med uppgiftstexten och visar inte svaret.
const test = require('node:test'), assert = require('node:assert'), fs = require('fs'), path = require('path');
const { execFileSync } = require('child_process');
const rot = path.join(__dirname, '..');
const las = f => { const w = {}; new Function('window', fs.readFileSync(path.join(rot, f), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const B = Object.fromEntries(['uppgifter', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'].map(f => [f, las(f + '.js')]));
const kort = (f, id) => B[f].find(u => u.id === id);
const fig = s => String(s || '').match(/<svg[\s\S]*?<\/svg>/g) || [];
const etiketter = s => [...s.matchAll(/<text[^>]*>([\s\S]*?)<\/text>/g)].map(m => m[1].replace(/<[^>]+>/g, '').trim());

test('enhetscirklarna visar ekvationens linje men inte lösningen', () => {
  for (const [id, svar] of [['4.159', '210°'], ['4.162', '45°'], ['4.189', '45°'], ['4.409', '60°']]) {
    const s = fig(kort('uppgiftermato1', id).t)[0];
    assert.ok(!etiketter(s).includes(svar), id);
    assert.match(s, /stroke-dasharray/, id);
  }
});
test('pariserhjulet och flödena i Ma4 avslöjar inte svaren', () => {
  const a = etiketter(fig(kort('uppgiftermato2', '1.02').t)[0]), b = etiketter(fig(kort('uppgiftermato2', '3.81').t)[0]);
  assert.ok(!a.some(x => /^(40|4) m$/.test(x)));
  assert.ok(!b.includes('6'));
  assert.ok(b.includes('inflöde') && b.includes('utflöde'));
});
test('rektangelns hörn ligger på kurvan', () => {
  const s = fig(kort('uppgiftermato2', '2.12').t)[0], r = s.match(/<rect x="55" y="([\d.]+)" width="([\d.]+)"/);
  const x = r[2] / 40, y = (225 - r[1]) / 15;
  assert.ok(Math.abs(12 - x * x - y) < 0.05);
  const h = fig(kort('uppgiftermato1', '3.451').t)[0].match(/<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"/g).pop().match(/[\d.]+/g).map(Number);
  assert.ok(Math.abs(Math.hypot(h[0] - 195, 190 - h[1]) - 127) < 1);
});
test('diagram över tid har tid på x-axeln', () => {
  for (const id of ['3.556', '3.593', '3.597', '3.601', '3.604', '3.605', '3.609', '3.734']) {
    const e = etiketter(fig(kort('uppgiftermato1', id).t)[0]);
    assert.ok(e.some(x => /^t \(/.test(x)) && !e.includes('x') && !e.includes('y'), id);
  }
});
test('kurvor slutar vid diagrammets kant i stället för att bli vågräta', () => {
  for (const id of ['3.428', '3.430', '3.434', '3.464', '3.484', '3.502', '3.503', '3.504', '3.523', '1.566'])
    for (const m of fig(kort('uppgiftermato1', id).t)[0].matchAll(/<(?:path|polyline)[^>]* (?:d|points)="([^"]{400,})"/g)) {
      const n = m[1].match(/-?[\d.]+/g).map(Number), y = n.filter((_, i) => i % 2);
      if (Math.max(...y) - Math.min(...y) < 5) continue;
      for (const q of [y, [...y].reverse()]) if (q[0] !== q[Math.floor(q.length / 2)]) assert.ok(!(q[0] === q[1] && q[1] === q[2] && Math.abs(q[4] - q[3]) > 1), id);
    }
});
test('negativa tal i figurer har minustecken', () => {
  for (const [f, bank] of Object.entries(B)) for (const u of bank) if (!u.historisk)
    for (const s of [...fig(u.t), ...fig(u.s)]) for (const e of etiketter(s)) assert.doesNotMatch(e, /^-\d[\d,]*°?$/, f + ' ' + u.id);
});
test('skriptet är idempotent', () => {
  const ut = execFileSync('python', ['-X', 'utf8', path.join(__dirname, 'figurer-mot-texten-2-2026-12-22.py')], { encoding: 'utf8' });
  assert.doesNotMatch(ut, /objekt ändrade/);
});
