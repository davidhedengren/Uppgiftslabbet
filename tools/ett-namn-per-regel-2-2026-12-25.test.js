'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter(q => !q.historisk); };
const hittar = (f, re) => bank(f).filter(q => [q, ...(q.spelDelar || [])].some(o => re.test((o.s || '') + ' ' + (o.ledtrad || '')))).map(q => q.id);
test('Ma3c: kuben av en summa och integralkalkylens huvudsats har ett namn var', () => {
  assert.deepEqual(hittar('uppgiftermato1', /[Kk]ubregeln/), []);
  assert.deepEqual(hittar('uppgiftermato1', /[Hh]uvudsatsen/), []);
});
test('Ma3c: areasatsen skrivs som ett bråk med nämnaren 2', () => assert.deepEqual(hittar('uppgiftermato1', /\\[dt]?frac12\s*ab\\sin/), []));
test('Ma4: derivatan av sinus och cosinus skrivs med parentes', () => assert.deepEqual(hittar('uppgiftermato2', /D\\,\\(?:sin|cos)/), []));
