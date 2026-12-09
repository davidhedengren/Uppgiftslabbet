'use strict';
/* Ma3c derivatans_definition, påfyllnad 2026-12-09 (agent/MA3_DERIVATANS_DEFINITION_2026-12-09.md):
   32 kort 2.1634–2.1665. Kontrollerar metadata, nivåer, facit, deluppgifter, flerval, unika svar i området och räknar om
   alla svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 derivatans_definition 2026-12-09');
const Q = (id) => { const t = nya.find((x) => x.id === id); assert.ok(t, id); return t; };
const svar = (id) => Q(id).rättSvar;
const nara = (a, b, e = 1e-5, m = '') => assert.ok(Math.abs(a - b) < e, `${m} ${a} ≠ ${b}`);
const D = (f, a, h = 1e-6) => (f(a + h) - f(a - h)) / (2 * h);

test('32 kort 2.1634–2.1665 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1634 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'derivatans_definition', q.id);
    assert.equal(q.kap, 2, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 9, 2: 10, 3: 8, 4: 5 });
  assert.deepEqual(fam, { 'Derivatans definition': 16, 'Tolka differenskvoter och gränsvärden': 16 });
  for (const q of nya) assert.equal(q.miniräknare, q.id === '2.1634', q.id);
});

test('facit, ledtrådar, stil och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|abc-formeln/;
  const GENERISK = /facit-rubrik">(Steg \d+|Lös ekvationen|Lös|Förenkla|Beräkna|Svar|Sätt in|Kontrollera|Kontroll|Derivera)<\/p>/;
  for (const q of nya) {
    const allt = q.t + q.s + q.ledtrad + (q.spelDelar || []).map((d) => d.s + d.ledtrad + (d.fraga || '')).join('')
      + (q.alternativ || []).map((a) => a.txt + (a.kommentar || '')).join('');
    assert.doesNotMatch(allt, FORBJUDET, q.id);
    assert.doesNotMatch(allt, /[\t\x08\x0c]/, q.id + ': styrtecken (trasig LaTeX)');
    assert.ok(!allt.includes("\\'"), q.id + ': accent i stället för prim');
    assert.doesNotMatch(allt, GENERISK, q.id + ': allmän rubrik');
    assert.doesNotMatch(q.t, /<p>(Grafen visar|Tabellen visar)/, q.id + ': stilguiden');
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 25, q.id + ': för kort ledtråd');
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
    if (q.svarstyp === 'uttryck') assert.match(q.kgInstruktion, /Svara med ett uttryck i/, q.id);
  }
});

test('mängdträning med deluppgifter: samma inledning, egna facit och stigande nivå', () => {
  const del = nya.filter((q) => q.spelDelning === 'deluppgifter').map((q) => q.id);
  assert.deepEqual(del, ['2.1634', '2.1643']);
  for (const id of del) {
    const q = Q(id);
    assert.equal(q.spelDelar.length, q.rättSvar.length, id);
    assert.ok(q.spelIntro && q.t.startsWith(q.spelIntro), id + ': gemensam inledning');
    for (const d of q.spelDelar) {
      assert.match(d.s, /facit-steglista/, id + d.etikett);
      assert.match(d.s, /facit-rubrik[^>]*>[^<]*\\\(/, id + d.etikett + ': rubrik med formel');
      assert.doesNotMatch(d.ledtrad + (d.fraga || ''), /som i [a-d]\)|från [a-d]\)/, id + d.etikett + ': hänvisar till annan del');
    }
    assert.ok(q.spelDelar.every((d, i) => i === 0 || d.traningsniva >= q.spelDelar[i - 1].traningsniva), id + ': stigande nivå');
  }
});

test('inga svar upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === 'derivatans_definition' && q.svarstyp !== 'alternativ' && q.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ')) {
    const krock = omr.filter((w) => w.id !== q.id && JSON.stringify(w.rättSvar) === JSON.stringify(q.rättSvar)).map((w) => w.id);
    assert.deepEqual(krock, [], q.id);
  }
});

test('svaren räknas om', () => {
  { const f = (x) => x * x + x; const [a, b, cc] = svar('2.1634'); nara(a, f(2) - f(1)); nara(b, (f(1.1) - f(1)) / 0.1); nara(cc, D(f, 1)); }
  nara(svar('2.1635'), (4 - 1) / (2 - -1));
  nara(svar('2.1636'), -3.5);
  nara(svar('2.1638'), D((t) => 500 - 8 * t, 10));
  nara(svar('2.1639'), (1e-7 ** 2 - 9e-7) / 1e-7);
  nara(svar('2.1640'), (52 - 45) / 5);
  nara(svar('2.1642'), (27 - 8) / 1);
  { const f = (x) => x * x + 4 * x; const [a, b, cc] = svar('2.1643'); nara(a, D(f, 1)); nara(b, D(f, -2)); nara(D(f, cc), 10); }
  assert.equal(svar('2.1644'), '8+h');
  nara(svar('2.1645'), D((x) => 3 * x - x * x, 5));
  nara(svar('2.1646'), D((t) => 2 * t * t + t, 2));
  nara(svar('2.1647'), (43 - 40) / 0.2);
  nara(svar('2.1648'), D((x) => x ** 3 / 4, 1));
  nara(svar('2.1649'), D((t) => 40 * t + 3 * t * t, 5));
  nara(svar('2.1651'), (27 - 1) / 2);
  nara(svar('2.1653'), D((x) => x ** 3 + x, 3), 1e-4);
  assert.equal(svar('2.1654'), '2x+5');
  for (const a of svar('2.1655')) nara(D((x) => x ** 3, a), 27, 1e-4);
  nara(svar('2.1656'), D((t) => 2 + 15 * t - 5 * t * t, 2));
  { const h = svar('2.1657'); nara(((2 + h) ** 2 - 4) / h, 4.6); }
  { const a = svar('2.1659'); nara(((a + 2) ** 2 - a * a) / 2, D((x) => x * x, 1.5)); }
  nara(svar('2.1658'), D((s) => s ** 3, 4), 1e-4);
  nara(svar('2.1660'), D((t) => 4 + 0.5 * t - 0.01 * t * t, 10));
  nara(svar('2.1661'), D((x) => 3 / x, -1));
  assert.equal(svar('2.1662'), '6x^2');
  { const [b, cc] = svar('2.1663'), f = (x) => x * x + b * x + cc; nara(D(f, 1), 0); nara(f(1), 4); }
  nara(svar('2.1664'), D((x) => x ** 4, 2), 1e-4);
  { const a = svar('2.1665'); nara(D((t) => a * t * t + t, 4), 13); }
});

test('flervalens rätta svar', () => {
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.match(ratt('2.1637'), /Tangenten .* lutningen \\\(-2\\\)/);
  assert.equal(ratt('2.1641'), 'cm/h');
  assert.match(ratt('2.1650'), /horisontell/);
  assert.equal(ratt('2.1652'), '\\(x^2+2xh+h^2-x-h\\)');
});
