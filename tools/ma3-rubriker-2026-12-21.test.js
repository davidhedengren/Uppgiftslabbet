'use strict';
// Rubriker i facit för områdena i tools/ma3-rubriker-<område>-2026-12-21.txt (agent/MA3_RUBRIKER_2026-12-21.md).
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const { spawnSync } = require('node:child_process');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const bank = Object.values(c.window).find(Array.isArray);
const filer = fs.readdirSync(__dirname).filter((f) => /^ma3-rubriker-.*-2026-12-21\.txt$/.test(f));
const ids = filer.flatMap((f) => [...fs.readFileSync(path.join(__dirname, f), 'utf8').matchAll(/^## (\S+)/gm)].map((m) => m[1]));
const kort = ids.map((id) => bank.find((q) => q.id === id));

test('varje steg har en rubrik och varje del ett svar', () => {
  assert.ok(filer.length >= 4);
  const fel = [];
  for (const q of kort) {
    const steg = (q.s.match(/<li>/g) || []).length;
    const rubriker = (q.s.match(/<li><p class="facit-rubrik">/g) || []).length;
    if (!steg || steg !== rubriker) fel.push(q.id + ' steg utan rubrik');
    const delar = (q.s.match(/class="facit-mark"/g) || []).length || 1;
    if ((q.s.match(/<p class="facit-svar"><strong>Svar:<\/strong> /g) || []).length !== delar) fel.push(q.id + ' svar per del');
    if (/\\boxed|\\\([^)]*\d,\d[^)]*\\\)|\\\[[^\]]*\d,\d/.test(q.s)) fel.push(q.id + ' ruta eller decimalkomma utan klamrar');
  }
  assert.deepEqual(fel, []);
});

test('teckentabellernas pilar följer derivatans tecken', () => {
  let antal = 0;
  for (const q of kort) {
    for (const [, der, f] of q.s.matchAll(/\\hline [^&]*& (.*?)\\\\ [^&]*& (.*?)\\end\{array\}/g)) {
      const tecken = der.split(' & ').map((x) => x.trim());
      const pilar = f.split(' & ').map((x) => x.trim());
      assert.equal(tecken.length, pilar.length, q.id);
      tecken.forEach((t, i) => {
        if (t === '+') assert.equal(pilar[i], '\\nearrow', q.id);
        if (t === '-') assert.equal(pilar[i], '\\searrow', q.id);
      });
      antal++;
    }
  }
  assert.ok(antal >= 90, String(antal));
});

test('likheterna i formelraderna stämmer', () => {
  const r = spawnSync('python', ['-X', 'utf8', path.join(__dirname, 'fy1-rubriker-rakna-2026-12-21.py'), 'ma3'], { encoding: 'utf8' });
  assert.match(r.stdout, /likheter, 0 avviker/, r.stdout);
});

test('graferna i 3.363 och 3.511 visar alla extrempunkter', () => {
  const q = (id) => bank.find((x) => x.id === id);
  assert.match(q('3.363').t, />5<\/text>/);
  assert.match(q('3.511').t, />−14<\/text>/);
});
