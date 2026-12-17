'use strict';
/*
 * Enskilda fristående delkort i Fy1 (användarens finslipning 2026-12-16, punkt 3, del 2): 23 delar med
 * spelDelar[].kgFristaende, som Kunskapsgymmets kedjaSyskon lyfter ur kedjan a → b → … .
 * Bygg: tools/bygg-fy1-fristaende-del-2026-12-16.py. Webbläsare: tools/fristaende-del-2026-12-16.browser.cjs.
 * Logg: agent/KVALITETSLYFT_FRISTAENDE_DELKORT_2026-12-16.md.
 */
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifter.js'), 'utf8'), c);
const BANK = JSON.parse(JSON.stringify(c.window.BANK));
const ren = (s) => String(s || '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
const URVAL = ['8.8d', '8.32b', '8.54d', '8.60c', '8.69c', '8.93d', '8.95c', '8.105d', '8.139c', '8.162c', '8.164c',
  '8.168b', '9.1c', '9.15c', '9.26b', '9.49b', '9.56c', '9.67b', '9.72c', '9.91c', '9.92c', '9.111c', 'KG-FY1-BP-04b'];
const del = (kort) => {
  const id = kort.slice(0, -1), et = kort.slice(-1);
  const q = BANK.find((x) => x.id === id);
  return { q, d: q.spelDelar.find((x) => x.etikett === et) };
};

test('exakt de 23 handvalda delarna är fristående', () => {
  const flaggade = [];
  for (const q of BANK) for (const d of q.spelDelar || []) if (d.kgFristaende === true) flaggade.push(q.id + d.etikett);
  assert.deepEqual(flaggade.sort(), [...URVAL].sort());
  for (const k of URVAL) assert.notEqual(del(k).q.kgFristaendeDelar, true, k);
});

test('de fristående delarna börjar inte med inledningen', () => {
  // 9.56c behåller med flit första meningen om fluor-18 men inte 20 GBq och klockslaget (nästa test).
  for (const k of URVAL.filter((x) => x !== '9.56c')) {
    const { q, d } = del(k);
    const andra = q.spelDelar.filter((x) => x !== d && x.kgFristaende !== true);
    const inledning = ren(q.spelIntro || (andra.find((x) => x.t) || {}).t);
    if (!inledning) continue;
    const forsta = inledning.split(/(?<=[.?!])\s/)[0];
    assert.ok(!ren(d.t).startsWith(forsta), `${k} börjar fortfarande med inledningen`);
  }
});

test('8.139c och 9.56c har egna korta inledningar', () => {
  assert.match(ren(del('8.139c').d.t), /^Två resistorer är parallellkopplade\. Varför blir ersättningsresistansen mindre/);
  assert.doesNotMatch(ren(del('8.139c').d.t), /Ω|V\b/);
  const t = ren(del('9.56c').d.t);
  assert.match(t, /^Fluor-18 för PET-undersökningar har halveringstiden 110 minuter\./);
  assert.doesNotMatch(t, /GBq|09:00/);
});

test('Kunskapsgymmets kedjaSyskon läser flaggan per del', { skip: !fs.existsSync(path.join(__dirname, '..', '..', 'kunskapsgymmet', 'index.html')) }, () => {
  const html = fs.readFileSync(path.join(__dirname, '..', '..', 'kunskapsgymmet', 'index.html'), 'utf8');
  const fn = html.slice(html.indexOf('function kedjaSyskon('), html.indexOf('function kedjaSyskon(') + 1500);
  assert.match(fn, /d\?\.kgFristaende===true/);
  assert.match(fn, /filter\(x=>!fri\(x\.deluppgift\)\)/);
});
