'use strict';
/* Ma3c trig_ratvinkliga, påfyllnad 2026-12-09 (agent/MA3_TRIG_RATVINKLIGA_2026-12-09.md):
   32 kort 4.955–4.986. Kontrollerar metadata, nivåer, facit, deluppgifter, flerval, unika svar i området och räknar om
   alla svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 trig_ratvinkliga 2026-12-09');
const Q = (id) => { const t = nya.find((x) => x.id === id); assert.ok(t, id); return t; };
const svar = (id) => Q(id).rättSvar;
const nara = (a, b, e = 0.051, m = '') => assert.ok(Math.abs(a - b) < e, `${m} ${a} ≠ ${b}`);
const rad = (v) => (v * Math.PI) / 180, deg = (x) => (x * 180) / Math.PI;
const sin = (v) => Math.sin(rad(v)), cos = (v) => Math.cos(rad(v)), tan = (v) => Math.tan(rad(v));
const at = (x) => deg(Math.atan(x)), as = (x) => deg(Math.asin(x));
const varde = (s) => Function('return ' + s.replace(/sqrt/g, 'Math.sqrt').replace(/(\d)\*?Math/g, '$1*Math'))();

test('32 kort 4.955–4.986 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '4.' + (955 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 };
  for (const q of nya) {
    assert.equal(q.omr, 'trig_ratvinkliga', q.id);
    assert.equal(q.kap, 4, q.id);
    assert.deepEqual(q.kurs, ['1c'], q.id);
    niv[q.traningsniva]++;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
    if (q.svarstyp === 'uttryck') assert.equal(q.miniräknare, false, q.id + ': exakta värden utan räknare');
  }
  assert.deepEqual(niv, { 1: 8, 2: 9, 3: 9, 4: 6 });
});

test('facit, ledtrådar, stil och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|abc-formeln/;
  const GENERISK = /facit-rubrik">(Steg \d+|Lös ekvationen|Lös|Förenkla|Beräkna|Svar|Sätt in|Kontrollera|Kontroll|Rimlighet|Omkretsen)<\/p>/;
  for (const q of nya) {
    const allt = q.t + q.s + q.ledtrad + (q.spelDelar || []).map((d) => d.s + d.ledtrad + (d.fraga || '')).join('')
      + (q.alternativ || []).map((a) => a.txt + (a.kommentar || '')).join('');
    assert.doesNotMatch(allt, FORBJUDET, q.id);
    assert.doesNotMatch(allt, /[\t\x08\x0c]/, q.id + ': styrtecken (trasig LaTeX)');
    assert.doesNotMatch(allt, GENERISK, q.id + ': allmän rubrik');
    assert.doesNotMatch(q.t, /<p>(Grafen visar|Tabellen visar)/, q.id + ': stilguiden');
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 15, q.id + ': för kort ledtråd');
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
  for (const id of ['4.955', '4.956', '4.958', '4.963', '4.964', '4.971', '4.982']) assert.match(Q(id).t, /<svg/, id + ': figur');
});

test('mängdträning med deluppgifter: samma inledning, egna facit och stigande nivå', () => {
  const del = nya.filter((q) => q.spelDelning === 'deluppgifter').map((q) => q.id);
  assert.deepEqual(del, ['4.963']);
  const q = Q('4.963');
  assert.ok(q.spelIntro && q.t.startsWith(q.spelIntro));
  assert.deepEqual(q.spelDelar.map((d) => d.traningsniva), [1, 1, 2]);
  for (const d of q.spelDelar) assert.match(d.s, /facit-rubrik[^>]*>[^<]*\\\(/, d.etikett);
});

test('inga svar upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === 'trig_ratvinkliga' && q.svarstyp !== 'alternativ' && q.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ')) {
    const krock = omr.filter((w) => w.id !== q.id && JSON.stringify(w.rättSvar) === JSON.stringify(q.rättSvar)).map((w) => w.id);
    assert.deepEqual(krock, [], q.id);
  }
});

test('svaren räknas om', () => {
  nara(svar('4.955'), 7 / 25, 1e-9);
  nara(svar('4.956'), 12 * cos(25));
  nara(svar('4.957'), at(1.5));
  nara(varde(svar('4.959')), tan(30), 1e-9);
  nara(varde(svar('4.960')), cos(45), 1e-9);
  nara(svar('4.961'), 8 / tan(40));
  nara(svar('4.962'), 450 * sin(22));
  { const [a, b, A] = svar('4.963'); nara(a, 15 * sin(28)); nara(b, 15 * cos(28)); nara(A, (15 * sin(28) * 15 * cos(28)) / 2); }
  nara(svar('4.964'), at(5 / 9));
  nara(varde(svar('4.965')), 8 * cos(45), 1e-9);
  nara(svar('4.966'), as(8.5 / 24));
  nara(svar('4.967'), at(0.12));
  nara(svar('4.968'), 1.2 / tan(14));
  nara(varde(svar('4.969')), Math.cos(Math.asin(5 / 13)), 1e-9);
  nara(svar('4.970'), at(12 / 5));
  nara(svar('4.971'), 4.5 * sin(32));
  nara(svar('4.972'), 50 * (tan(38) - tan(30)));
  nara(svar('4.973'), 0.5 * 8 * 8 * sin(50));
  nara(svar('4.974'), 2 * 5 * sin(22.5));
  nara(varde(svar('4.975')), 5 + 10 + 10 * cos(30), 1e-9);
  nara(varde(svar('4.976')), Math.sin(Math.atan(2 / 3)), 1e-9);
  nara(svar('4.977'), at(0.5));
  nara(svar('4.978'), as(0.06));
  nara(svar('4.979'), 10 / tan(30) - 10 / tan(50));
  { const h = svar('4.981'); nara(h / tan(28) - h / tan(46), 30, 0.1); }
  nara(varde(svar('4.982')), 6 / tan(30) - 6 / tan(45), 1e-9);
  nara(svar('4.983'), at(1 / Math.sqrt(2)));
  nara(svar('4.984'), 5 * 0.5 * 4 * (2 / tan(36)));
  { const c2 = varde(svar('4.985')); nara(c2 + c2 * sin(30) + c2 * cos(30), 30, 1e-9); }
  nara(svar('4.986'), 30 / tan(10) + 30 / tan(15));
});

test('flervalens rätta svar', () => {
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('4.958'), '\\(\\dfrac{b}{c}\\)');
  assert.equal(ratt('4.980'), 'Hypotenusan är alltid längre än kateterna.');
});
