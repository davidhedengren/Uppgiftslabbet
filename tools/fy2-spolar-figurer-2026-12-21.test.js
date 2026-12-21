'use strict';
// Fy2 Spolar: lindningsriktningen syns som i 3.97 (agent/FY2_SPOLAR_FIGURER_2026-12-21.md).
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const vm = require('vm');
const path = require('path');

const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifter2.js'), 'utf8'), c);
const q = (id) => c.window.BANK2.find((u) => u.id === id);
const FRAM = /stroke="#a95628" stroke-width="3\.3"/g;
const BAK = /stroke="#cfac91" stroke-width="2\.3"/g;

test('3.476–3.482: lindning med främre och bakre halvvarv i stället för lika ellipser', () => {
  for (const id of ['3.476', '3.477', '3.478', '3.479', '3.480', '3.481', '3.482']) {
    const t = q(id).t;
    assert.doesNotMatch(t, /<ellipse/, id);
    assert.equal((t.match(FRAM) || []).length, 11, id);
    assert.equal((t.match(BAK) || []).length, 10, id);
    // ledningarna finns kvar: upptill vid första varvet och nedtill vid sista
    assert.match(t, /<line x1="95\.0" y1="59\.0" x2="40\.0" y2="59\.0"/, id);
    assert.match(t, /<line x1="335\.5" y1="151\.0" x2="400\.0" y2="151\.0"/, id);
    // strömmens riktning syns: pil in i spolen upptill till vänster och ut nedtill till höger
    assert.match(t, /<polygon data-strompil="1" points="77\.0,59\.0 63\.0,53\.0 63\.0,65\.0"/, id);
    assert.match(t, /<polygon data-strompil="1" points="379\.0,151\.0 365\.0,145\.0 365\.0,157\.0"/, id);
  }
  // järnkärnan ligger mellan bakre och främre halvvarven
  const t = q('3.479').t;
  const karna = t.indexOf('fill="#9ca3af"');
  assert.ok(t.lastIndexOf('#cfac91', karna) > 0 && t.indexOf('#a95628', karna) > karna);
});

test('3.34, 3.63, 3.70, 3.99, 3.102: ingen pil ovanpå lindningen, strömmen markerad i ledningen', () => {
  for (const id of ['3.34', '3.63', '3.70', '3.99', '3.102']) {
    const t = q(id).t;
    assert.doesNotMatch(t, /y1="92\.866"/, id);
    assert.equal((t.match(FRAM) || []).length, 10, id);
    const x = id === '3.70' ? '45.0' : '85.0';
    assert.match(t, new RegExp(`<polygon points="${x.replace('.', '\\.')},138\\.0 `), id);
    assert.match(t, /text-anchor="end">I( = 2,0 A)?<\/text>/, id);
  }
  assert.doesNotMatch(q('3.34').t, />2,0 A<\/text>/);
});

test('3.70: rätt text och facit utan rörelsemängd', () => {
  const u = q('3.70');
  assert.match(u.t, /Strömriktningen är markerad i ledningen\./);
  assert.doesNotMatch(u.s, /rörelsemängd|positiv riktning/i);
  assert.match(u.s, /facit-rubrik">Högerhandsregeln för en spole/);
  assert.match(u.s, /Svar:<\/strong> Magneten dras mot spolen\./);
});
