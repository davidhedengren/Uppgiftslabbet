'use strict';
// Rubriker i facit för områdena i tools/ma4-rubriker-<område>-2026-12-21.txt (agent/MA4_RUBRIKER_2026-12-21.md).
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const { spawnSync } = require('node:child_process');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato2.js'), 'utf8'), c);
const bank = Object.values(c.window).find(Array.isArray);
const filer = fs.readdirSync(__dirname).filter((f) => /^ma4-rubriker-.*-2026-12-21\.txt$/.test(f));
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
    for (const d of q.spelDelar || []) assert.ok(d.s.includes(fore[1]), q.id);
  }
});

test('likheterna i formelraderna stämmer', () => {
  const r = spawnSync('python', ['-X', 'utf8', path.join(__dirname, 'fy1-rubriker-rakna-2026-12-21.py'), 'ma4'], { encoding: 'utf8' });
  assert.match(r.stdout, /likheter, 0 avviker/, r.stdout + r.stderr);
});

test('alla figurer i banken har en beskrivning, utom de som ska ritas om', () => {
  const kvar = new Set(['4.10', '4.21', '4.31', '4.52', '4.124']);
  const fel = [...bank].filter((q) => !kvar.has(q.id) && (q.t + q.s).match(/<svg[^>]*>/g)?.some((m) => !/aria-label="[^"]+"/.test(m))).map((q) => q.id);
  assert.deepEqual(fel, []);
});

test('Delkort som bara består av en formel har samma formel som arbetsbladet', () => {
  // 2.70 och 2.147 fick nya funktioner i uppgiften men inte på delkorten (rättat 2026-12-22)
  global.window = {};
  delete require.cache[require.resolve('../uppgiftermato2.js')];
  require('../uppgiftermato2.js');
  const bank = Object.values(global.window).find(Array.isArray);
  const ren = s => s.replace(/\s|\\left|\\right/g, '');
  let antal = 0;
  for (const q of bank) for (const d of q.spelDelar || []) {
    const m = /^<p>\\\(((?:(?!\\\)).)+)\\\)<\/p>$/.exec((d.fraga || '').trim());
    if (!m) continue;
    antal++;
    assert.ok(ren(q.t).includes(ren(m[1])), `${q.id} ${d.etikett}: ${m[1]}`);
  }
  assert.ok(antal > 200, `bara ${antal} delkort prövades`);
});

test('Inledningen till delkorten har samma formler och figur som uppgiften', () => {
  // Kunskapsgymmet visar spelIntro + delens fråga. 2026-12-22 låg gamla funktioner kvar där när uppgiften hade fått nya tal.
  const norm = (s) => s.replace(/<svg.*?<\/svg>/gs, '').replace(/\\[dt]?frac/g, '\\frac').replace(/<[^>]+>/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&')
    .replace(/\{,\}/g, ',').replace(/\\(?:text|mathrm)\s*\{?C\}?/g, 'C').replace(/\\frac(\d)(?=\D)/g, '\\frac{$1}').replace(/\\[,;]/g, '').replace(/\s+/g, '');
  const svg = (s) => s.match(/<svg.*?<\/svg>/gs) || [];
  const fel = [];
  for (const q of bank.filter((x) => x.spelIntro)) {
    const t = norm(q.t);
    for (const [, a, b] of q.spelIntro.replace(/<svg.*?<\/svg>/gs, '').matchAll(/\\\((.*?)\\\)|\\\[(.*?)\\\]/gs)) {
      const f = norm(a ?? b).replace(/[.,]$/, '');
      if (!t.includes(f) && !['1.45', '4.53'].includes(q.id)) fel.push(`${q.id}: ${f}`);
    }
    if (svg(q.spelIntro).some((x) => !q.t.includes(x))) fel.push(`${q.id}: figuren skiljer`);
  }
  assert.deepEqual(fel, []);
});
