// Fy1 kapitel 4–8: svar i alla delar av facit och i deluppgifterna (kvalitetslyftet 2026-12-18)
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifter.js'), 'utf8'), c);
const kort = c.window.BANK.filter(q => q.kap >= 4 && q.kap <= 8);
const Q = Object.fromEntries(kort.map(q => [q.id, q]));
const alla = kort.flatMap(q => [[q.id, q.s], ...(q.spelDelar || []).map((d, i) => [q.id + '#' + i, d.s])]).filter(x => x[1]);
const rader = s => [...s.matchAll(/<p class="facit-svar"><strong>Svar:<\/strong> (.*?)<\/p>/gs)].map(m => m[1].replace(/\u00a0/g, ' '));

test('varje facit och varje deluppgift har ett svar, och svarsraden har en form', () => {
  for (const [id, s] of alla) {
    assert.ok(rader(s).length >= 1, id);
    assert.equal((s.match(/Svar:/g) || []).length, rader(s).length, id);
    for (const r of rader(s)) assert.ok(r.trim().length > 1, id);
  }
});

test('varje del har ett eget svar, och det står sist', () => {
  for (const [id, s] of alla) {
    const d = s.split('<div class="facit-del">').slice(1);
    d.forEach((x, i) => {
      assert.equal(rader(x).length, 1, id + ' del ' + (i + 1));
      assert.doesNotMatch(x.slice(x.lastIndexOf('<p class="facit-svar">')), /<li>|<ol/, id + ' del ' + (i + 1));
    });
  }
});

test('delarna märks a), b), c) … och ligger i facit-del', () => {
  for (const [id, s] of alla) {
    assert.doesNotMatch(s, /facit-mark">[a-h]<|<p><strong>[a-h]\)<\/strong>|<div class="facit-del"><div/, id);
    const m = [...s.matchAll(/facit-mark">([a-h])\)/g)].map(x => x[1]).join('');
    assert.ok('abcdefgh'.startsWith(m), id + ' ' + m);
    assert.equal(m.length, (s.match(/class="facit-del"/g) || []).length, id);
  }
});

test('facit är hel HTML', () => {
  for (const [id, s] of alla) {
    for (const t of ['div', 'ol', 'li', 'p', 'strong', 'span']) {
      assert.equal((s.match(new RegExp('<' + t + '\\b', 'g')) || []).length, (s.match(new RegExp('</' + t + '>', 'g')) || []).length, id + ' ' + t);
    }
  }
});

test('taggarna är rätt nästlade, och en del innehåller bara märke och arbete', () => {
  for (const [id, s] of alla) {
    const stack = [];
    for (const m of s.matchAll(/<(\/?)(div|ol|li|p|strong|span)\b[^>]*>/g)) {
      if (!m[1]) {
        if (stack.at(-1) === '<div class="facit-del">') assert.match(m[0], /facit-mark|facit-arbete/, id);
        stack.push(m[0]);
      } else {
        assert.ok(stack.length && stack.pop().startsWith('<' + m[2]), id + ' ' + m[0]);
        if (!stack.length && m[2] === 'div') assert.doesNotMatch(s.slice(m.index + m[0].length), /facit/, id + ' flera facit');
      }
    }
    assert.equal(stack.length, 0, id);
  }
});

test('stickprov, räknade för sig', () => {
  const svar = (id, i) => rader(Q[id].s)[i];
  const t = v => Number(v.match(/-?\d[\d ]*(?:,\d+)?/)[0].replace(/ /g, '').replace(',', '.'));
  const nara = (a, b, tol = 0.01) => assert.ok(Math.abs(a - b) <= tol * Math.abs(b), a + ' ' + b);
  nara(t(svar('6.14', 0)), 998 * 0.36 * 9.82 / 1000);
  nara(t(svar('6.14', 2)), 85 / (81 * 3) * 100);
  nara(t(svar('6.197', 0)), 101300 * Math.PI * 0.04 ** 2 * 0.12 / (8.31 * 293.15));
  nara(t(svar('7.39', 1)), 7524 / (0.25 * 77.5));
  nara(t(svar('8.137', 3)), 12 / 0.045);
  nara(t(svar('8.33', 2)), Math.hypot(84.2812, 149.8333));
  nara(t(svar('8.160', 2)), Math.hypot(199.7778, 168.5625));
  nara(t(svar('8.157', 1)), 885 / 30);
  nara(t(svar('8.482', 0)), 0.0075 * 9.82 + 8.99e9 * 32e-9 * 58e-9 / 0.02 ** 2);
  assert.equal(rader(Q['8.31'].s).length, 3);
  assert.match(svar('6.123', 1), /\\rho=\\d?frac\{pM\}\{RT\}/);
  assert.match(svar('8.21', 0), /stöter bort/);
  assert.match(svar('8.23', 0), /dras mot/);
});
