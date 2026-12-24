'use strict';
// Rubriker i facit för områdena i tools/matf1-rubriker-<område>-2026-12-21.txt (agent/MATF1_RUBRIKER_2026-12-21.md).
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const { spawnSync } = require('node:child_process');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermatf1.js'), 'utf8'), c);
const bank = Object.values(c.window).find(Array.isArray);
const filer = fs.readdirSync(__dirname).filter((f) => /^matf1-rubriker-.*-2026-12-21\.txt$/.test(f));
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

test('steg före a) följer med till varje delkort', () => {
  for (const q of kort) {
    const fore = q.s.match(/^<div class="facit-v2 facit-stegvis"><ol[^>]*>(.*?)<\/ol><div class="facit-del">/s);
    if (!fore) continue;
    for (const d of q.spelDelar || []) {
      // Delfråga b) i 2.614 anger redan Y = 6 000 (omgång 231), så stegen fram till Y hör inte dit.
      if (q.id === '2.614' && /b/.test(d.etikett) && /Y=6\\,000/.test(d.t)) continue;
      assert.ok(d.s.includes(fore[1]), q.id);
    }
  }
});

test('likheterna i formelraderna stämmer', () => {
  const r = spawnSync('python', ['-X', 'utf8', path.join(__dirname, 'fy1-rubriker-rakna-2026-12-21.py'), 'matf1'], { encoding: 'utf8' });
  assert.match(r.stdout, /likheter, 0 avviker/, r.stdout + r.stderr);
});

test('delkortens text stämmer med uppgiften', () => {
  // Kunskapsgymmet visar spelIntro + fraga, men delkorten har också en egen kopia av texten
  const fel = [];
  for (const q of kort) for (const d of q.spelDelar || []) {
    // Delkorten i 3.322 och 3.323 har samma inledning i singular
    if (q.spelIntro && !q.t.startsWith(q.spelIntro) && !['3.322', '3.323'].includes(q.id)) fel.push(q.id + ' inledning');
    if (d.t && d.fraga && !d.t.includes(d.fraga)) fel.push(q.id + d.etikett + ' fråga');
  }
  assert.deepEqual([...new Set(fel)], []);
});
