// Fy1 kapitel 9: svar i alla facit och deluppgifter, i mallens form (kvalitetslyftet 2026-12-18)
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifter.js'), 'utf8'), c);
const kap9 = c.window.BANK.filter(q => q.kap === 9);
const Q = Object.fromEntries(kap9.map(q => [q.id, q]));
const alla = kap9.flatMap(q => [[q.id, q.s], ...(q.spelDelar || []).map((d, i) => [q.id + '#' + i, d.s])]).filter(x => x[1]);
const rader = s => [...s.matchAll(/<p class="facit-svar"><strong>Svar:<\/strong> (.*?)<\/p>/g)].map(m => m[1].replace(/\u00a0/g, ' '));

test('varje facit och varje deluppgift har ett svar', () => {
  for (const [id, s] of alla) {
    assert.ok(rader(s).length >= 1, id);
    assert.doesNotMatch(s, /<div class="facit-del"><div/, id);
  }
});

test('varje del har ett eget svar, och det står sist', () => {
  for (const [id, s] of alla) {
    const d = s.split('<div class="facit-del">').slice(1);
    if (d.length < 2) continue;
    d.forEach((x, i) => {
      assert.equal(rader(x).length, 1, id + ' del ' + (i + 1));
      assert.doesNotMatch(x.slice(x.lastIndexOf('<p class="facit-svar">')), /<li>|<ol/, id + ' del ' + (i + 1));
    });
  }
});

test('delarna märks a), b), c) …', () => {
  for (const [id, s] of alla) {
    assert.doesNotMatch(s, /facit-mark">[a-h]<|<p><strong>[a-h]\)<\/strong><\/p>/, id);
  }
  for (const q of kap9) {
    const m = [...q.s.matchAll(/facit-mark">([a-h])\)/g)].map(x => x[1]).join('');
    assert.ok('abcdefgh'.startsWith(m), q.id + ' ' + m);
  }
});

test('facit är hel HTML', () => {
  for (const [id, s] of alla) {
    for (const t of ['div', 'ol', 'li', 'p', 'strong', 'span']) {
      assert.equal((s.match(new RegExp('<' + t + '\\b', 'g')) || []).length, (s.match(new RegExp('</' + t + '>', 'g')) || []).length, id + ' ' + t);
    }
    assert.doesNotMatch(s, /<p>(?:(?!<\/p>)[\s\S])*<(?:div|table|ol)\b/, id);
  }
});

test('inget flyttalsbrus och inga långa tal utan tiopotens i formlerna', () => {
  for (const [id, s] of alla) {
    for (const f of s.match(/\\\[[\s\S]*?\\\]/g) || []) {
      assert.doesNotMatch(f, /\{,\}\d{9,}/, id);
      for (const t of f.match(/(?<![\d}])\d{8,}(?![\d{])/g) || []) assert.doesNotMatch(t, /0000$/, id);
    }
  }
});

test('stickprov på svaren', () => {
  assert.deepEqual(rader(Q['9.4'].s), ['20 minuter.', '\\(5{,}78\\cdot10^{-4}\\) s⁻¹.', '100 Bq.']);
  assert.match(rader(Q['9.401'].s)[0], /173 MeV/);
  assert.match(rader(Q['9.451'].s)[0], /Par C/);
  assert.match(rader(Q['9.63'].s)[4], /Cesium-137/);
  assert.equal(rader(Q['9.34'].s).length, 5);
  assert.doesNotMatch(Q['9.111'].s, /Pb/);
  // egen räkning: 1,0 g uran-235 och 200 MeV per klyvning
  const N = 1e-3 / (235.0439231 * 1.6605e-27);
  assert.ok(Math.abs(N - 2.56e21) < 0.01e21);
  assert.ok(Math.abs(N * 200 * 1.602e-13 - 8.21e10) < 0.01e10);
  assert.match(rader(Q['9.407'].s)[1], /8\{,\}21\\cdot10\^\{10\}/);
});
