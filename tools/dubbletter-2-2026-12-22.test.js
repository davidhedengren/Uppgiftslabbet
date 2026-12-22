'use strict';
// Kvalitetslyftet omgång 43: kort som var kopior av ett annat kort har egna tal, och svaren räknas om här.
const test = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const { execFileSync } = require('node:child_process');
const las = (f, n) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f), 'utf8'))(w); return new Map((w[n].uppgifter || w[n]).map(q => [q.id, q])); };
const B = { fy1: las('uppgifter.js', 'BANK'), fy2: las('uppgifter2.js', 'BANK2'), ma1: las('uppgifterma1.js', 'BANKMA1'), mato1: las('uppgiftermato1.js', 'BANKMATO1'), matf1: las('uppgiftermatf1.js', 'BANKMATF1') };
const q = (b, id) => B[b].get(id);
const ren = s => s.replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\{,\}/g, ',').replace(/\s+/g, ' ');
const tal = s => new Set((ren(s).match(/\d+(?:,\d+)?/g) || []).filter(x => x.length > 1));
const PAR = { fy1: [['5.18', '5.85'], ['5.84', '5.629'], ['5.186', '5.521'], ['5.204', '5.528'], ['5.211', '5.530'], ['5.212', '5.531'], ['5.220', '5.540'], ['5.225', '5.544'], ['5.227', '5.532'], ['5.229', '5.534'], ['5.238', '5.545'], ['5.239', '5.546'], ['5.240', '5.547'], ['5.244', '5.550'], ['9.62', '9.396'], ['8.173', '8.844'], ['5.752', '5.846'], ['9.582', '9.842'], ['9.565', '9.833']],
  fy2: [['2.311', '2.516'], ['3.26', '3.346'], ['2.308', '2.512']], ma1: [['2.498', '2.691'], ['2.499', '2.692']], mato1: [['1.434', '1.435'], ['4.03', '4.248'], ['4.108', '4.23'], ['4.106', '4.73'], ['3.957', '3.1045'], ['4.110', '4.83'], ['4.915', '4.678'], ['3.952', '3.989'], ['3.74', '3.300']], matf1: [['4.485', '4.557']] };

test('paren har inte längre samma tal', () => {
  for (const [b, par] of Object.entries(PAR)) for (const [x, y] of par) {
    const a = tal(q(b, x).t), c = tal(q(b, y).t), g = [...c].filter(z => a.has(z)).length;
    assert.ok(g <= c.size / 2, `${b} ${x} ${y}: ${g} av ${c.size}`);
  }
});
test('de nya svaren stämmer med uppgiftens tal', () => {
  const g = 9.82, r = Math.PI / 180, s = Math.sin, c = Math.cos;
  const F = 24 * g * s(15 * r), sin546 = 0.105 / Math.hypot(1, 0.105), fall = 88 * 9 / 2 + 88 * g * 12 - 20 * 160;
  const facit = { fy1: { 5.629: 1.5 * 2, 5.521: 20 * (24 * 15 / 0.45 + 70), 5.528: [40 * g, 40 * g * 0.55, -40 * g * 0.55], '5.530': [F, F * 35, (F + 30) * 35],
    5.531: [0.3 * 20 * g * c(25 * r) * 2.4, 20 * g * 2.4 * s(25 * r)], 5.532: [85 * g * 0.8, Math.asin(0.25) / r, 85 * g / 4, 85 * g * 0.8], 5.534: [300 * c(25 * r), 0.2 * (12 * g - 50 * s(25 * r)) * 6],
    '5.540': (18000 * 90 - 1100 * (22 ** 2 - 10 ** 2) - 150000) / (2200 * g), 5.544: [(88 * g * 3 / 40 + 20) * 4, Math.sqrt(2 * fall / 88)], 5.545: Math.sqrt(2 * (6 + 225 - 15 * g * s(20 * r) - 4.5 * g * c(20 * r)) / 3),
    5.546: [1050 * (18 ** 2 - 8 ** 2) + 2100 * g * 450 * sin546 + 550 * 450, 1.5e6 / 40], 5.547: Math.sqrt((62 - 0.4 * 8 * g) * 5 / 32), '5.550': Math.sqrt(2 * (640 + 8640 - 80 * g * 7.2 - 1440) / 80),
    9.396: (28 * 1.007825 + 30 * 1.0086649 - 57.9353429) * 931.49 / 58, 8.844: -3e13 * 1.602e-19 * 1e6, 5.846: 4 * 1.5 ** 2 / 2 - 6 / 2, 9.842: [(235 - 207) / 4, 82 - 92 + 14], 9.833: 2e9 / (17.6e6 * 1.602e-19) },
  fy2: { 2.512: 0.6 * 1.6 / 2 / Math.PI, 2.516: 2 * Math.PI * 30 * 0.01, 3.346: [((2e-7 - 1.5e-10 * g) / 1.5e-10) * 1e-6 / 2, Math.atan((2e-7 - 1.5e-10 * g) / 1.5e-10 * 1e-3 / 20) / r] },
  ma1: { '1.1020': 32 / (2 - 1.8) }, mato1: { 3.989: 3 - 0.5 * 2, 1.435: 800, 4.23: Math.sqrt(14 ** 2 + 22 ** 2 - 616 * c(130 * r)), 4.73: 120 * s(58 * r) / s(78 * r) * s(44 * r), 3.1045: 0.4 * 40 + 30, 4.678: 180 }, matf1: { 4.557: 160 * 1.5 ** 4 } };
  for (const [b, L] of Object.entries(facit)) for (const [id, v] of Object.entries(L)) {
    const har = [q(b, id).rättSvar].flat(), ska = [v].flat();
    assert.equal(har.length, ska.length, id);
    ska.forEach((x, i) => assert.ok(Math.abs(har[i] - x) <= Math.max(1e-9, Math.abs(x) * 1e-3), `${b} ${id}: ${har[i]} mot ${x}`));
  }
});
test('gamla tal och namn finns inte kvar i de ändrade korten', () => {
  const allt = (b, id) => { const { t, s, ledtrad, spelIntro, spelDelar } = q(b, id); return JSON.stringify({ t, s, ledtrad, spelIntro, spelDelar }); };
  assert.doesNotMatch(allt('fy1', '5.528'), /Greger|72 kg|707/);
  assert.doesNotMatch(allt('fy1', '5.544'), /Petra|72\\\\cdot|180 m/);
  assert.doesNotMatch(allt('fy1', '5.532'), /[Ll]åda|150/);
  assert.doesNotMatch(allt('fy1', '5.550'), /[Ll]åda|1500/);
  assert.doesNotMatch(allt('ma1', '2.691') + allt('ma1', '2.692'), /taxi|kilometer|ljus|timm/i);
  for (const id of ['3.989', '3.952', '2.763']) { assert.match(q('mato1', id).s, /C\/h/, id); assert.doesNotMatch(q('mato1', id).s, /C\/min/, id); }
  assert.doesNotMatch(allt('fy2', '2.516'), /stygn|nål/);
  assert.doesNotMatch(allt('mato1', '4.23'), /[Ff]artyg|>18 km|>60°/);
});
test('4.248: figurens vinklar stämmer med texten', () => {
  const s = q('mato1', '4.248').t.match(/<svg[\s\S]*?<\/svg>/)[0], L = [...s.matchAll(/<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"/g)].map(m => m.slice(1).map(Number));
  const v = l => Math.abs(Math.atan2(l[1] - l[3], Math.abs(l[2] - l[0])) * 180 / Math.PI);
  assert.ok(Math.abs(v(L[1]) - 55) < 0.5 && Math.abs(v(L[2]) - 62) < 0.5, `${v(L[1])} ${v(L[2])}`);
});
test('skriptet är idempotent', () => {
  assert.doesNotMatch(execFileSync('python', ['-X', 'utf8', path.join(__dirname, 'dubbletter-2-2026-12-22.py')], { encoding: 'utf8' }), /objekt ändrade/);
});

test('två tal i P(n, k) skrivs inte som ett decimaltal', () => {
  for (const u of B.matf1) if (u.omr === 'permutationer' || u.omr === 'kombinationer') assert.doesNotMatch(JSON.stringify(u), /\bP\(\d+\{,\}\d+\)/, u.id);
});
