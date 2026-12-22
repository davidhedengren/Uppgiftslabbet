'use strict';
// Kvalitetslyftet omgång 42: fysikfigurerna jämförda med uppgiftstexten.
const test = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const { execFileSync } = require('node:child_process');
const las = (f, n) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f), 'utf8'))(w); return w[n].uppgifter || w[n]; };
const FY1 = las('uppgifter.js', 'BANK'), FY2 = las('uppgifter2.js', 'BANK2');
const q = (b, id) => b.find(x => x.id === id);
const fig = s => [...(s || '').matchAll(/<svg[\s\S]*?<\/svg>/g)].map(m => m[0]);

test('frågans figur visar inte svaret', () => {
  const lampa = fig(q(FY1, '8.84').t)[0];
  assert.doesNotMatch(lampa, /0,516|6,0/);
  assert.match(lampa, /12 V, 24 W/);
  const skydd = fig(q(FY1, '9.7').t)[0];
  assert.doesNotMatch(skydd, /en del kvar|stoppar|dämpar/);
  assert.match(skydd, /points="202,137/);
  assert.match(skydd, /points="202,194/);
});
test('8.84 c har kvar de resistanser som delfrågan ger', () => {
  assert.match(q(FY1, '8.84').spelDelar[2].t, /6,0 Ω[\s\S]*0,516 Ω/);
});
test('loket går först i färdriktningen och båda linorna drar pråmen framåt', () => {
  assert.match(q(FY1, '3.91').t, /M 200 106 L 200 28\.5/);
  const pram = fig(q(FY1, '4.230').t)[0];
  assert.equal((pram.match(/>30°</g) || []).length, 2);
  const spets = [...pram.matchAll(/<line x1="240" y1="110" x2="([\d.]+)" y2="([\d.]+)" stroke="#B43123"/g)].map(m => [m[1] - 240, m[2] - 110]);
  assert.equal(spets.length, 2);
  for (const [x, y] of spets) assert.ok(x > 0 && Math.abs(Math.atan2(Math.abs(y), x) * 180 / Math.PI - 30) < 0.2);
  assert.ok(spets[0][1] * spets[1][1] < 0);
});
test('kraftnamn i Fy1-figurerna har nedsänkta index', () => {
  for (const u of FY1) if (!u.historisk) for (const s of [...fig(u.t), ...fig(u.s)])
    assert.doesNotMatch(s, />F(?:g|A|B|E|h|mot|driv|luft|lyft|vind|magnet|fjäder)(?:, [a-zåäö]+)?<\/text>/, u.id);
});
test('parallellkretsens ledningar slutar vid sista grenen', () => {
  for (const id of ['8.53', '8.127', '8.129', '8.139', '8.142', '8.245', '8.247', '8.249', '8.250', '8.251']) {
    const L = [...fig(q(FY1, id).t)[0].matchAll(/<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)" stroke="#(?:374151|293747)"/g)].map(m => m.slice(1).map(Number));
    const X = Math.max(...L.filter(l => l[0] === l[2]).map(l => l[0]));
    for (const l of L) assert.ok(l[2] <= X + 0.01, id);
  }
});
test('högtalarnas namn ligger inte på måttlinjen', () => {
  for (const id of ['2.162', '2.163', '2.165', '2.166', '2.167', '2.168', '2.169', '2.170', '2.171'])
    assert.doesNotMatch(q(FY2, id).t, /y="39"[^>]*>S[₁₂]</, id);
});
test('skriptet är idempotent', () => {
  const ut = execFileSync('python', ['-X', 'utf8', path.join(__dirname, 'figurer-fysik-2026-12-22.py')], { encoding: 'utf8' });
  assert.doesNotMatch(ut, /objekt ändrade|saknas/);
});
