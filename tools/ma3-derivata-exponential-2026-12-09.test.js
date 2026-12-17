'use strict';
/* Ma3c derivata_exponential, påfyllnad 2026-12-09 (agent/MA3_DERIVATA_EXPONENTIAL_2026-12-09.md):
   32 kort 2.1602–2.1633. Kontrollerar metadata, nivåer, facit, deluppgifter, flerval, unika svar i området och räknar om
   alla svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 derivata_exponential 2026-12-09');
const Q = (id) => { const t = nya.find((x) => x.id === id); assert.ok(t, id); return t; };
const svar = (id) => Q(id).rättSvar;
const nara = (a, b, e = 1e-6, m = '') => assert.ok(Math.abs(a - b) < e, `${m} ${a} ≠ ${b}`);
const { exp, log } = Math;

test('32 kort 2.1602–2.1633 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1602 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.ok(q.omr === 'derivata_exponential' || (q.omrTidigare || []).includes('derivata_exponential'), q.id); /* 2026-12-17: e- och ln-kort flyttade till sina områden (tools/mato1-exponential-ordning-2026-12-17.py) */
    assert.equal(q.kap, 2, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    niv[q.traningsniva]++;
    const fu = q.omr === 'derivata_exponential' ? q.familj : q.familjTidigare[q.familjTidigare.length - 1]; fam[fu] = (fam[fu] || 0) + 1; // flyttade kort räknas i sin gamla familj
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 9, 2: 11, 3: 7, 4: 5 });
  assert.deepEqual(fam, { 'Derivatan är proportionell mot funktionsvärdet': 22, 'Proportionalitet i grafer och tabeller': 10 });
  // räknare där svaret kräver e eller ln
  for (const id of ['2.1622', '2.1623', '2.1624', '2.1627', '2.1629', '2.1630', '2.1631', '2.1633']) assert.equal(Q(id).miniräknare, true, id);
});

test('facit, ledtrådar, stil och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|abc-formeln/;
  const GENERISK = /facit-rubrik">(Steg \d+|Lös ekvationen|Lös|Förenkla|Beräkna|Svar|Derivera|Sätt in|Kontrollera|Tolka[^<\\]*|Kvar blir[^<\\]*|Läs av i figuren)<\/p>/;
  for (const q of nya) {
    const allt = q.t + q.s + q.ledtrad + (q.spelDelar || []).map((d) => d.s + d.ledtrad + (d.fraga || '')).join('');
    assert.doesNotMatch(allt, FORBJUDET, q.id);
    assert.doesNotMatch(allt, /[\t\x08\x0c]/, q.id + ': styrtecken (trasig LaTeX)');
    assert.doesNotMatch(allt, GENERISK, q.id + ': allmän rubrik');
    assert.doesNotMatch(q.t, /<p>(Grafen visar|Tabellen visar|Derivatan till en funktion är)/, q.id + ': stilguiden');
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 25, q.id + ': för kort ledtråd');
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
});

test('mängdträning med deluppgifter: samma inledning, egna facit och stigande nivå', () => {
  const del = nya.filter((q) => q.spelDelning === 'deluppgifter').map((q) => q.id);
  assert.deepEqual(del, ['2.1602', '2.1609', '2.1610', '2.1618']);
  for (const id of del) {
    const q = Q(id);
    assert.equal(q.svarstyp, 'flera_delar', id);
    assert.equal(q.spelDelar.length, q.rättSvar.length, id);
    assert.ok(q.spelIntro && q.t.startsWith(q.spelIntro), id + ': gemensam inledning');
    for (const d of q.spelDelar) {
      assert.match(d.s, /facit-steglista/, id + d.etikett);
      assert.match(d.s, /facit-rubrik[^>]*>[^<]*\\\(/, id + d.etikett + ': rubrik med formel');
      assert.doesNotMatch(d.ledtrad + (d.fraga || ''), /som i [a-d]\)|från [a-d]\)/, id + d.etikett + ': hänvisar till annan del');
    }
    assert.ok(q.spelDelar.every((d, i) => i === 0 || d.traningsniva >= q.spelDelar[i - 1].traningsniva), id + ': stigande nivå');
  }
  // delkorten b och c i 2.1618 får k i sin egen fråga
  for (const d of Q('2.1618').spelDelar.slice(1)) assert.match(d.fraga, /k=-0\{,\}3/, '2.1618' + d.etikett);
});

test('inga talsvar upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === 'derivata_exponential' && q.svarstyp !== 'alternativ' && q.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ')) {
    const krock = omr.filter((w) => w.id !== q.id && JSON.stringify(w.rättSvar) === JSON.stringify(q.rättSvar)).map((w) => w.id);
    assert.deepEqual(krock, [], q.id);
  }
});

test('svaren räknas om', () => {
  assert.deepEqual(svar('2.1602'), [0.4 * 15, -0.3 * 40, +(1.5 * 0.8).toFixed(10)]);
  assert.equal(svar('2.1603'), 0.06 * 25000);
  nara(svar('2.1604'), 0.9 * 5);
  nara(svar('2.1606'), -10 / 50);
  { const f = (x) => 50 * exp(-0.2 * x); assert.equal((f(1)).toFixed(2), '40.94'); assert.equal((-0.2 * f(2)).toFixed(2), '-6.70'); }
  assert.equal(svar('2.1608'), 3.5);
  assert.deepEqual(svar('2.1609'), [2, -0.4, 0.25]);
  assert.deepEqual(svar('2.1610'), [0.5 * 2, 0.5 * 8]);
  nara(svar('2.1612'), 450 / 0.03, 1e-6);
  assert.equal(svar('2.1613'), 0.4 * 40 - 0.1 * 40);
  nara(svar('2.1614'), (4 / 5) / 4);
  nara(svar('2.1615'), -(-12 / 80) * 50);
  assert.equal(svar('2.1616'), -0.8);
  nara(svar('2.1617'), 3 * log(2) * 4, 0.01);
  { const k = -15 / 50; const [a, b2, c2] = svar('2.1618'); nara(a, k); nara(b2, k * 12); nara(c2, -6 / k); }
  { const f = (x) => 12 * exp(-0.5 * x), x = 2 * log(3); nara(-0.5 * f(x), -2); nara(f(x), svar('2.1619')); }
  nara(svar('2.1620'), 1.5 / 5);
  nara(svar('2.1622'), 10 * exp((-4 / 10) * 5));
  nara(svar('2.1623'), log(2) / (600 / 4000));
  nara(svar('2.1624'), (log(4) / 4) * 12);
  assert.equal(svar('2.1625'), 6 - 0.5 * 6 * 4);
  nara(svar('2.1627'), exp(0.25));
  nara(svar('2.1628'), (2.4 / 60) * 15);
  { const k = 3 / 6, C = svar('2.1629'); nara(C * exp(k), 6); }
  { const k = log(9) / 4, C = 2 / (k * exp(k)); nara(k * C * exp(5 * k), 18); nara(svar('2.1630'), C * exp(3 * k)); }
  nara(200 * exp(-0.2 * svar('2.1631')), 50);
  { const k = (2 / 2.5) / 2; nara(svar('2.1632'), 5 / k); }
  { const k = log(8) / 3; nara(svar('2.1633'), k * 32); }
});

test('flervalens rätta svar', () => {
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.match(ratt('2.1605'), /4\\cdot0\{,\}5\^x/); /* 2026-12-17: e- och ln-kort flyttade till sina områden (tools/mato1-exponential-ordning-2026-12-17.py) */
  assert.match(ratt('2.1607'), /-0\{,\}5/);
  assert.match(ratt('2.1611'), /planar ut/);
  assert.match(ratt('2.1621'), /2 %/);
  assert.match(ratt('2.1626'), /e\^\{3x\+1\}/);
});
