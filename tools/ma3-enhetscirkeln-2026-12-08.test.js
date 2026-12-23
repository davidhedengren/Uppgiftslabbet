'use strict';
/* Ma3c enhetscirkeln, påfyllnad 2026-12-08 (agent/MA3_ENHETSCIRKELN_2026-12-08.md):
   32 kort 4.859–4.890, 14 omskrivna uppgiftstexter och 18 ledtrådar i äldre kort. Kontrollerar metadata, nivåer,
   facit, flerval och att alla svar räknas om. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 enhetscirkeln 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === 'enhetscirkeln'); assert.ok(t, id); return t; };
const nara = (id, v) => { const q = Q(id); assert.ok(Math.abs(q.rättSvar - v) <= Math.max(q.tolerans, 1e-9) + 1e-9, `${id}: ${q.rättSvar} ≠ ${v}`); };
const R = Math.PI / 180, sin = (v) => Math.sin(v * R), cos = (v) => Math.cos(v * R);
const losn = (f) => { const ut = []; for (let v = 0; v < 360; v++) if (Math.abs(f(v)) < 1e-9) ut.push(v); return ut; };
const utr = (id, v) => { const q = Q(id); assert.equal(q.svarstyp, 'uttryck', id);
  const g = new Function('return ' + q.rättSvar.replace(/(\d)(sqrt)/g, '$1*$2').replace(/sqrt/g, 'Math.sqrt'))();
  assert.ok(Math.abs(g - v) < 1e-12, `${id}: ${g} ≠ ${v}`); };

test('32 kort 4.859–4.890 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '4.' + (859 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'enhetscirkeln', q.id);
    assert.equal(q.kap, 4, q.id);
    assert.deepEqual(q.kurs, ['1c'], q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Koordinater och vinklar i enhetscirkeln': 14, 'Symmetri och exakta värden i enhetscirkeln': 18 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera/;
  for (const q of nya) {
    assert.doesNotMatch(q.t + q.s, FORBJUDET, q.id);
    assert.doesNotMatch(q.ledtrad, FORBJUDET, q.id);
    assert.doesNotMatch(q.t + q.s + q.ledtrad, /\\,\\'|\\\\\(/, q.id + ': felaktigt primtecken eller dubbelt bakstreck');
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

test('svaren räknas om', () => {
  nara('4.860', 0.6); nara('4.861', 3); nara('4.862', 2); nara('4.863', cos(0)); nara('4.864', sin(270));
  { const v = Q('4.865').rättSvar; assert.ok(v > 0 && v < 90 && Math.abs(sin(v) - sin(160)) < 1e-12); }
  { const v = Q('4.866').rättSvar; assert.ok(v > 0 && v < 90 && Math.abs(cos(v) - cos(300)) < 1e-12); }
  { const v = Q('4.869').rättSvar; assert.ok(Math.abs(cos(v) + 1) < 1e-12 && Math.abs(sin(v)) < 1e-12); }
  nara('4.870', Math.tan(45 * R));
  utr('4.871', sin(240));
  assert.deepEqual(Q('4.872').rättSvar, losn((v) => sin(v) + Math.sqrt(3) / 2));
  assert.deepEqual(Q('4.873').rättSvar, losn((v) => cos(v) + Math.SQRT2 / 2));
  nara('4.874', -Math.sqrt(1 - 0.36));
  nara('4.875', 180 - Math.asin(0.8) / R);
  assert.deepEqual(Q('4.876').rättSvar, [0.42, -0.42]); assert.ok(Math.abs(sin(155) - sin(25)) < 1e-12 && Math.abs(sin(205) + sin(25)) < 1e-12);
  nara('4.878', Math.tan(135 * R)); nara('4.879', 10 * sin(120)); nara('4.880', cos(120) - sin(330));
  for (const q of nya) assert.doesNotMatch(q.t + q.s + q.ledtrad, /trigonometriska ettan/i, q.id + ': Ma4-innehåll'); nara('4.881', sin(150) / 2);
  { const s = 0.6, co = -Math.sqrt(1 - s * s); nara('4.882', s / co); }
  assert.deepEqual(Q('4.883').rättSvar, losn((v) => 2 * cos(v) + 1));
  nara('4.884', Math.sqrt(1 - 0.64));
  utr('4.885', Math.hypot(cos(30) - cos(150), sin(30) - sin(150)));
  assert.deepEqual(Q('4.886').rättSvar, losn((v) => sin(v) - cos(20)).filter((v) => v <= 180));
  { const v = 180 + Math.atan(2) / R; nara('4.887', sin(v) * cos(v)); }
  nara('4.888', losn((v) => Math.abs(sin(v)) / 2 - 0.25).length);
  utr('4.889', 6 * sin(60) / 2);
  assert.deepEqual(Q('4.890').rättSvar, losn((v) => sin(v) - Math.sqrt(3) * cos(v)));
});

test('flervalens rätta svar', () => {
  assert.equal(Q('4.859').alternativ.find((a) => a.ratt).txt, '\\(\\cos v\\)');
  assert.equal(Q('4.867').alternativ.find((a) => a.ratt).txt, '\\(\\sin v\\)');
  assert.match(Q('4.868').alternativ.find((a) => a.ratt).txt, /Mitt emot/);
  assert.equal(Q('4.877').alternativ.find((a) => a.ratt).txt, '\\(320^\\circ\\)');
});

test('språkgenomläsningen av äldre kort', () => {
  assert.doesNotMatch(Q('4.96').t, /Dessutom/);
  for (const id of ['4.209', '4.210', '4.211', '4.215']) assert.equal((Q(id).t.match(/med hjälp av figuren/g) || []).length, 1, id);
  for (const id of ['4.213', '4.216']) assert.doesNotMatch(Q(id).t, /ungefär/, id);
  assert.doesNotMatch(Q('4.240').t, /decimaler/); assert.match(Q('4.240').kgInstruktion, /tre decimaler/);
  assert.doesNotMatch(Q('4.66').t, /alla vinklar/);
  for (const id of ['4.86', '4.203', '4.428']) assert.doesNotMatch(Q(id).t, / x-axeln/, id);
  for (const id of ['4.574', '4.575', '4.578']) assert.doesNotMatch(Q(id).kgInstruktion, /Avrunda/, id);
  const mall = /Placera vinkeln i rätt kvadrant|Använd punktens x-koordinat för cosinus|Bestäm referensvinkeln och använd kvadranten|Använd referensvinkeln och kvadranten för att bestämma tecknen/;
  for (const q of B.filter((x) => x.omr === 'enhetscirkeln')) assert.doesNotMatch(q.ledtrad || '', mall, q.id);
  // svaren är oförändrade
  assert.equal(Q('4.66').rättSvar, 120); assert.equal(Q('4.428').rättSvar, 120); assert.deepEqual(Q('4.240').rättSvar, [0.799, 0.602]);
});
