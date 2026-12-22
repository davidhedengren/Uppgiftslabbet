'use strict';
/*
 * Fristående delkort utan överflödiga data (användarens finslipning 2026-12-16, punkt 3): Fy1 8.5 (kylskåpet).
 * Bygg: tools/bygg-fy1-fristaende-delkort-2026-12-16.py. Webbläsare: tools/fristaende-delkort-2026-12-16.browser.cjs.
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
const q = BANK.find((x) => x.id === '8.5');
const del = (et) => q.spelDelar.find((d) => d.etikett === et);

test('8.5 visas som fristående delkort i Kunskapsgymmet', () => {
  assert.equal(q.kgFristaendeDelar, true);
  assert.equal(q.spelDelning, 'deluppgifter');
  assert.deepEqual(q.spelDelar.map((d) => d.etikett), ['a', 'b', 'c']);
});

test('varje delkort har de data delen behöver och inga andra', () => {
  const a = ren(del('a').t), b = ren(del('b').t), cc = ren(del('c').t);
  for (const s of ['120 W', '30 %', '365 dagar']) assert.ok(a.includes(s), `a saknar ${s}`);
  assert.doesNotMatch(a, /Elpris|kr\/kWh/);
  for (const s of ['315,4 kWh', '2,5 kr/kWh']) assert.ok(b.includes(s), `b saknar ${s}`);
  assert.doesNotMatch(b, /120 W|30 %/);
  assert.match(cc, /dörren har lämnats öppen/);
  assert.match(cc, /ingen värme går ut genom rummets väggar eller fönster/);
  assert.doesNotMatch(cc, /\d/);
});

test('Lärarbladet har tre delar, samma värmevillkor som kort c och oförändrad rättning', () => {
  assert.equal(q.t, '<p>Ett kylskåp har effekten 120 W när kompressorn arbetar. Den arbetar 30 % av tiden. Elpriset är 2,5 kr/kWh.</p>'
    + '<ol type="a"><li>Hur mycket elenergi används under ett år?</li><li>Vad kostar elen?</li>'
    + '<li>Kylskåpsdörren lämnas öppen. Förklara vad som händer med temperaturen om ingen värme lämnar rummet.</li></ol>');
  assert.deepEqual(q.rättSvar.slice(0, 1), [315.36]);
  assert.equal(del('a').rättSvar, 315.36);
  assert.equal(del('b').rättSvar, 788.5);
  assert.equal(del('c').rättSvar, 'Kylskåpet tillför värme till rummet.');
  assert.deepEqual(del('c').alternativ.filter((x) => x.ratt).map((x) => x.txt), ['Kylskåpet tillför värme till rummet.']);
});

test('Kunskapsgymmet hoppar över kedjan för kgFristaendeDelar', { skip: !fs.existsSync(path.join(__dirname, '../../kunskapsgymmet/index.html')) }, () => {
  const kg = fs.readFileSync(path.join(__dirname, '../../kunskapsgymmet/index.html'), 'utf8');
  assert.match(kg, /foralder\.kgFristaendeDelar===true\) return \[\]/);
  assert.match(kg, /q\.t=del\?\.t\s*\n?\s*\|\|/);
});
