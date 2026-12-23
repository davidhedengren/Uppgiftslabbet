'use strict';
/* Ma3c trig_ekvationer, påfyllnad 2026-12-09 (agent/MA3_TRIG_EKVATIONER_2026-12-09.md):
   32 kort 4.891–4.922. Kontrollerar metadata, nivåer, facit, deluppgifter, flerval, unika svar i området och räknar om
   alla svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 trig_ekvationer 2026-12-09');
const Q = (id) => { const t = nya.find((x) => x.id === id); assert.ok(t, id); return t; };
const svar = (id) => Q(id).rättSvar;
const R = Math.PI / 180, sin = (v) => Math.sin(v * R), cos = (v) => Math.cos(v * R), tan = (v) => Math.tan(v * R);
const asin = (y) => Math.asin(y) / R, acos = (x) => Math.acos(x) / R, atan = (y) => Math.atan(y) / R;
const r1 = (v) => Math.round(v * 10 + 1e-9) / 10;

test('32 kort 4.891–4.922 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '4.' + (891 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'trig_ekvationer', q.id);
    assert.equal(q.kap, 4, q.id);
    assert.deepEqual(q.kurs, ['1c'], q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 9, 2: 11, 3: 7, 4: 5 });
  assert.deepEqual(fam, { 'Lösa trigonometriska ekvationer': 24, 'Trigonometriska ekvationer i sammanhang': 8 });
  // räknare där svaret kräver sin⁻¹, cos⁻¹ eller tan⁻¹ på ett icke-exakt värde, annars inte
  const mr = ['4.896', '4.900', '4.902', '4.904', '4.905', '4.906', '4.907', '4.908', '4.912', '4.913', '4.915', '4.916'];
  for (const q of nya) assert.equal(q.miniräknare, mr.includes(q.id), q.id);
});

test('facit, ledtrådar, stil och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|abc-formeln/;
  const GENERISK = /facit-rubrik">(Steg \d+|Lös ekvationen|Lös|Förenkla|Beräkna|Svar|Sätt in|Kontrollera|Kontroll|Lös ut sinusvärdet|Lös ut cosinusvärdet|Kontroll i figuren)<\/p>/;
  for (const q of nya) {
    const allt = q.t + q.ledtrad + (q.spelDelar || []).map((d) => d.s + d.ledtrad + (d.fraga || '')).join('');
    assert.doesNotMatch(allt.replace(/alltså klockan/, ''), FORBJUDET, q.id);
    assert.doesNotMatch(q.t + q.s + allt, /[\t\x08\x0c]/, q.id + ': styrtecken (trasig LaTeX)');
    assert.doesNotMatch(q.s + allt, GENERISK, q.id + ': allmän rubrik');
    assert.doesNotMatch(q.t, /<p>(Grafen visar|Tabellen visar)/, q.id + ': stilguiden');
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 25, q.id + ': för kort ledtråd');
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
    // decimalsvar har tolerans 0,05 och en instruktion i Kunskapsgymmet; exakta svar har tolerans 0
    if (Array.isArray(q.rättSvar)) q.rättSvar.forEach((v, i) => assert.equal(q.tolerans[i], Number.isInteger(v) ? 0 : 0.05, q.id + '[' + i + ']'));
    const dec = [].concat(q.rättSvar).some((v) => typeof v === 'number' && !Number.isInteger(v));
    if (dec) assert.equal(q.kgInstruktion, 'Svara med en decimal.', q.id);
    assert.doesNotMatch(q.t, /decimal/, q.id + ': svarsinstruktion i uppgiftstexten');
  }
});

test('mängdträning med deluppgifter: samma inledning, egna facit och stigande nivå', () => {
  const del = nya.filter((q) => q.spelDelning === 'deluppgifter').map((q) => q.id);
  assert.deepEqual(del, ['4.891', '4.901', '4.902']);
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
});

test('inga svar upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === 'trig_ekvationer' && q.svarstyp !== 'alternativ' && q.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ')) {
    const krock = omr.filter((w) => w.id !== q.id && JSON.stringify(w.rättSvar) === JSON.stringify(q.rättSvar)).map((w) => w.id);
    assert.deepEqual(krock, [], q.id);
  }
});

test('svaren räknas om', () => {
  const lika = (id, ekv, lista) => {
    assert.deepEqual(svar(id), lista, id);
    for (const x of lista) assert.ok(Math.abs(ekv(x)) < 0.01, `${id}: ${x}`);
  };
  // deluppgifter: en lösning per del i intervallet
  lika('4.891', () => 0, [60, 135, 150]);
  assert.ok(Math.abs(cos(60) - 0.5) < 1e-12 && Math.abs(cos(135) + Math.SQRT2 / 2) < 1e-12 && Math.abs(2 * cos(150) + Math.sqrt(3)) < 1e-12);
  lika('4.892', (x) => cos(x) + Math.SQRT2 / 2, [-135, 135]);
  lika('4.893', (x) => cos(x) - 1, [0, 360]);
  assert.equal(svar('4.894'), [60, 300, 420].filter((x) => Math.abs(cos(x) - 0.5) < 1e-9).length);
  assert.equal(svar('4.895'), 45);
  assert.equal(svar('4.896'), r1(asin(0.3)));
  assert.ok(Math.abs(sin(40) - sin(svar('4.899'))) < 1e-12);
  assert.equal(svar('4.900'), r1(asin(0.5 / 0.9)));
  lika('4.901', () => 0, [135, 240, 210]);
  assert.ok(Math.abs(sin(135) - Math.SQRT1_2) < 1e-12 && Math.abs(sin(240) + Math.sqrt(3) / 2) < 1e-12 && Math.abs(2 * sin(210) + 1) < 1e-12);
  assert.deepEqual(svar('4.902'), [r1(asin(0.4)), r1(acos(0.15)), r1(atan(4 / 3))]);
  lika('4.903', (x) => tan(x) + 1, [135, 315]);
  lika('4.904', (x) => cos(x) - 0.4, [r1(acos(0.4)), r1(360 - acos(0.4))]);
  lika('4.905', (x) => sin(x) + 0.2, [r1(180 + asin(0.2)), r1(360 - asin(0.2))]);
  lika('4.906', (x) => sin(x) - 0.85, [r1(asin(0.85)), r1(180 - asin(0.85))]);
  lika('4.907', (v) => 4 + 1.5 * cos(v) - 5, [r1(acos(2 / 3)), r1(360 - acos(2 / 3))]);
  lika('4.908', (v) => 80 + 40 * sin(v) - 110, [r1(asin(0.75)), r1(180 - asin(0.75))]);
  lika('4.910', (x) => cos(x) - cos(70), [70, 290]);
  lika('4.911', (x) => 2 * cos(x) - 1, [60, 300, 420, 660]);
  lika('4.912', (x) => tan(x) - 2, [r1(atan(2)), r1(atan(2) + 180)]);
  lika('4.913', (x) => 5 * sin(x) + 2, [r1(180 + asin(0.4)), r1(360 - asin(0.4))]);
  lika('4.914', (x) => cos(x) - 0.5, [-60, 60]);
  lika('4.915', (v) => 20 - 16 * cos(v) - 30, [r1(acos(-0.625)), r1(360 - acos(-0.625))]);
  lika('4.916', (x) => sin(x) - 0.5 * cos(x), [r1(atan(0.5)), r1(atan(0.5) + 180)]);
  lika('4.918', (x) => sin(x) * (2 * sin(x) - 1), [0, 30, 150, 180]);
  lika('4.919', (x) => 2 * sin(x) ** 2 - 1, [45, 135, 225, 315]);
  lika('4.920', (t) => 5 + 2 * sin(30 * t) - 6, [1, 5]);
  assert.equal(svar('4.921'), 40);
  assert.ok(Math.abs(sin(40) - sin(140)) < 1e-12 && 140 - 40 === 100);
  assert.equal(svar('4.922'), 135);
  assert.ok(sin(135) > 0 && cos(135) < 0 && Math.abs(sin(135) + cos(135)) < 1e-12);
});

test('flervalens rätta svar', () => {
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.match(ratt('4.897'), /\\cos x=0\{,\}5/);
  assert.match(ratt('4.898'), /180\^\\circ\\lt x\\lt270/);
  assert.equal(ratt('4.909'), 'Adam');
  assert.match(ratt('4.917'), /a=-1/);
});
