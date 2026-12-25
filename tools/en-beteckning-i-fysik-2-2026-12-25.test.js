'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const w = {};
new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgifter2.js'), 'utf8'))(w);
const kort = Object.values(w).find(Array.isArray).filter(q => !q.historisk);
const facit = q => [q.s, ...(q.spelDelar || []).map(d => d.s)].join(' ').replace(/<svg[\s\S]*?<\/svg>/g, '');
const hittar = re => kort.filter(q => re.test(facit(q))).map(q => q.id);
test('Fy2: ordningen i gitterekvationen heter n', () => {
  assert.deepEqual(hittar(/\\sin\s*\\(?:alpha|theta)\s*=\s*[mk]\\lambda/), []);
  assert.deepEqual(hittar(/Gitterformeln/), []);
});
test('Fy2: rörelseenergin heter E_k', () => assert.deepEqual(hittar(/(?<![A-Za-z\\{,_])K&?=|W_k/), []));
test('Fy2: ledarens längd heter l i F = BIl', () => assert.deepEqual(hittar(/I\\ell|B\\ell|BIℓ/), []));
test('Fy2: pendelns längd heter l', () => assert.deepEqual(hittar(/T=2\\pi\\sqrt\{\\d?frac\{L\}\{g\}\}/), []));
test('Fy2: brytningslagen har ett namn i facit', () => assert.deepEqual(hittar(/Snells lag/), []));
test('Fy2: arcsin följs av vinkeln', () => assert.deepEqual(hittar(/=\\arc(?:sin|cos|tan)\([^=≈]*\)\\\]/), []));
