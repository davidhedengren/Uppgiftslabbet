'use strict';
// Fy1 kap 4: varierade kort i newton3 och normalkraft (2026-12-06, tools/bygg-fy1-n3-normalkraft-2026-12-06.py).
// Svaren kontrolleras i fysik1-kapitel4.test.js; här kontrolleras flaggor, figurer, nivåer, alternativ och ord.
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), vm = require('node:vm'), path = require('node:path');
const c = {window: {}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../uppgifter.js'), 'utf8'), c);
const q = (id) => c.window.BANK.find((x) => x.id === id);
const N3 = ['4.1347', '4.1348', '4.1349', '4.1350', '4.1351', '4.1352', '4.1353', '4.1354', '4.1355', '4.1356'];
const NK = ['4.1357', '4.1358', '4.1359', '4.1360', '4.1361', '4.1362', '4.1363', '4.1364', '4.1365', '4.1366'];
const synlig = (s) => (s || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ');

test('Korten finns i rätt område, spelas i Kunskapsgymmet och har nivå 1–3', () => {
  for (const [ids, omr] of [[N3, 'newton3'], [NK, 'normalkraft']]) {
    const niv = [0, 0, 0];
    for (const id of ids) {
      const u = q(id);
      assert.ok(u, id);
      assert.equal(u.omr, omr, id);
      assert.equal(u.kap, 4, id);
      assert.equal(u.spel, true, id);
      assert.equal(u.niva, u.traningsniva === 3 ? 'C' : 'E', id);
      niv[u.traningsniva - 1]++;
    }
    assert.deepEqual(niv, [3, 5, 2], omr);
  }
});

test('Minst hälften av korten har figur eller graf i frågan', () => {
  for (const ids of [N3, NK]) assert.ok(ids.filter((id) => /<svg/.test(q(id).t)).length >= 5);
});

test('Flervalen har en rätt och kommentar till varje alternativ', () => {
  for (const id of [...N3, ...NK]) {
    const u = q(id);
    if (u.svarstyp !== 'alternativ') continue;
    assert.equal(u.alternativ.filter((a) => a.ratt).length, 1, id);
    for (const a of u.alternativ) assert.ok(a.kommentar.length > 20, `${id}: ${a.txt}`);
  }
});

test('Numeriska facit har formel i rubriken och svarsraden stämmer med rättSvar', () => {
  for (const id of [...N3, ...NK]) {
    const u = q(id);
    if (u.svarstyp === 'alternativ') continue;
    assert.match(u.s, /<p class="facit-rubrik">[^<]*\\\(/, id);
    if (u.traningsniva >= 2) assert.match(u.s, /Givet och sökt/, id);
    assert.equal(u.miniräknare, true, id);
  }
  assert.match(q('4.1355').s, /840 N/);
  assert.match(q('4.1362').s, /120 N/);
  for (const [id, svar] of [['4.1360',['61 kg.', '1,6 m/s² uppåt.']], ['4.1361',['5,9 N.', '15 N.']], ['4.1366',['420 N.', '76 N.']]]) {
    const delar = q(id).s.split('<div class="facit-del">').slice(1);
    assert.deepEqual(delar.map(d => d.match(/<strong>Svar:<\/strong> (.*?)<\/p>/)[1]), svar, id);
  }
});

test('Frågorna saknar konstanter, svarsinstruktioner och dolda tabellvärden', () => {
  for (const id of [...N3, ...NK]) {
    const u = q(id);
    for (const t of [synlig(u.t), synlig(u.ledtrad)]) {
      assert.doesNotMatch(t, /9,82|9,81|Svara|värdesiffr|decimal|likformig|fartbelopp|ungefär|cirka/, id);
    }
  }
});

test('Grafen i hisskortet stämmer med svaret: 600 N i vila och 700 N mellan 2 och 4 s', () => {
  const u = q('4.1360');
  assert.match(u.t, /600 N mellan 0 och 2 s, 700 N mellan 2 och 4 s/);
  assert.ok(Math.abs(u.rättSvar[1] - (700 - 600) / (600 / 9.82)) < 1e-9);
});
