'use strict';
// Rubriker i facit för områdena i tools/fy2-rubriker-<område>-2026-12-21.txt (agent/FY2_RUBRIKER_2026-12-22.md).
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const { spawnSync } = require('node:child_process');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifter2.js'), 'utf8'), c);
const bank = Object.values(c.window).find(Array.isArray);
const filer = fs.readdirSync(__dirname).filter((f) => /^fy2-rubriker-.*-2026-12-21\.txt$/.test(f));
const ids = filer.flatMap((f) => [...fs.readFileSync(path.join(__dirname, f), 'utf8').matchAll(/^## (\S+)/gm)].map((m) => m[1]));
const kort = ids.map((id) => bank.find((q) => q.id === id));

test('varje steg har en rubrik och varje del ett svar', () => {
  assert.ok(filer.length >= 1);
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

// Delkorten i omgång 231 börjar i det värde som frågan ger, så där behövs inte stegen före a).
const givet = fs.readFileSync(path.join(__dirname, 'delfacit-fran-givet-varde-2026-12-24.py'), 'utf8');

test('steg före a) följer med till varje delkort', () => {
  for (const q of kort) {
    const fore = q.s.match(/^<div class="facit-v2 facit-stegvis"><ol[^>]*>(.*?)<\/ol><div class="facit-del">/s);
    if (!fore) continue;
    for (const d of q.spelDelar || []) assert.ok(d.s.includes(fore[1]) || givet.includes(`'${q.id} ${d.etikett}'`), q.id);
  }
});

test('likheterna i formelraderna stämmer', () => {
  const r = spawnSync('python', ['-X', 'utf8', path.join(__dirname, 'fy1-rubriker-rakna-2026-12-21.py'), 'fy2'], { encoding: 'utf8' });
  assert.match(r.stdout, /likheter, 0 avviker/, r.stdout + r.stderr);
});

test('delkortens text stämmer med uppgiften', () => {
  // Kunskapsgymmet visar spelIntro + fraga, men delkorten har också en egen kopia av texten
  const fel = [];
  for (const q of kort) for (const d of q.spelDelar || []) {
    if (q.spelIntro && !q.t.startsWith(q.spelIntro)) fel.push(q.id + ' inledning');
    if (d.t && d.fraga && !d.t.includes(d.fraga)) fel.push(q.id + d.etikett + ' fråga');
  }
  assert.deepEqual([...new Set(fel)], []);
});
