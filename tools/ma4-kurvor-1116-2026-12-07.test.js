'use strict';
/* Ma4 1.116 (2026-12-07): ledtråden avslöjade förklaringen som frågan ber om, och facit var i den gamla formen utan
   rubriker och förklarade inte varför v blir entydigt (A > 0 behövs). Se agent/FELMONSTER_OCH_BESLUT.md. */
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato2.js'), 'utf8'), c);
const u = c.window.BANKMATO2.find((x) => x.id === '1.116');

test('Ma4 1.116: ledtråd utan förklaringen och facit enligt facitmallen', () => {
  assert.equal(u.omr, 'kurvor_radianer');
  assert.doesNotMatch(u.ledtrad, /bara ett värde|gör att/);
  const steg = [...u.s.matchAll(/<li>([\s\S]*?)<\/li>/g)];
  assert.ok(steg.length >= 5);
  for (const m of steg) assert.match(m[1], /^<p class="facit-rubrik">/);
  assert.doesNotMatch(u.s, /facit-metod/);
  assert.match(u.s, /A&gt;0/);
  assert.match(u.s, /class="facit-svar"/);
  // f(x) = 2 sin(x − π/3) + 1: max 3, min −1, uppåt genom medellinjen i π/3, och bara v = −π/3 i (−π, π]
  const f = (x) => 2 * Math.sin(x - Math.PI / 3) + 1;
  assert.ok(Math.abs(f(5 * Math.PI / 6) - 3) < 1e-12 && Math.abs(f(11 * Math.PI / 6) + 1) < 1e-12);
  assert.ok(Math.abs(f(Math.PI / 3) - 1) < 1e-12 && f(Math.PI / 3 + 0.01) > 1);
  const v = [-3, -2, -1, 0, 1, 2, 3].map((n) => -Math.PI / 3 + 2 * Math.PI * n).filter((x) => x > -Math.PI && x <= Math.PI);
  assert.equal(v.length, 1);
  assert.match(u.s, /v=-\\frac\{\\pi\}\{3\}/);
});
