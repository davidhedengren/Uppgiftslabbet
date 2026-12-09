'use strict';
/* Ma2 lösningsformeln, påfyllnad 2026-12-09 (agent/MA2_LOSNINGSFORMEL_2026-12-09.md):
   32 kort 2.1870–2.1901 (omgång 21). Kontrollerar metadata, nivåer, facit (pq-formeln), flerval och att varje svar löser sin ekvation. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'losningsformel_andragrad';
const nya = B.filter((q) => q.tillagd === 'ma2 losningsformel 2026-12-09');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const varde = (v, a = 0) => (typeof v === 'number' ? v
  : Function('a', 'return ' + v.replace(/sqrt/g, 'Math.sqrt').replace(/(\d)\*?Math/g, '$1*Math'))(a));

test('32 kort 2.1870–2.1901 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1870 + i)));
  const niv = {}, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 2, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    assert.equal(q.miniräknare, q.id === '2.1890', q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
    /* Nivå 1: ingen koefficient framför x² och heltalsrötter. */
    if (q.traningsniva === 1) {
      assert.doesNotMatch(q.t, /\d\s*x\^2/, q.id);
      if (Array.isArray(q.rättSvar)) for (const v of q.rättSvar) assert.ok(Number.isInteger(v), q.id);
    }
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  assert.deepEqual(fam, { 'Lösa med pq-formeln': 26, 'Ekvationer där x²-termen har en koefficient': 6 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|Endast svar|abc-formeln/;
  for (const q of nya) {
    const alt = (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' ');
    assert.doesNotMatch(q.t + q.s + q.ledtrad + alt, FORBJUDET, q.id);
    for (const k of ['t', 's', 'ledtrad']) assert.doesNotMatch(q[k], /[\u0000-\u001f]/, q.id + ': styrtecken i ' + k);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.match(q.s, /facit-svar/, q.id);
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 20, q.id + ': för kort ledtråd');
    assert.doesNotMatch(q.s, /<svg/, q.id + ': ingen grafisk huvudlösning i Ma2');
    if (q.svarstyp !== 'alternativ' && !['2.1874', '2.1878', '2.1891'].includes(q.id)) assert.match(q.s, /pq-formeln/, q.id);
    const exakt = Array.isArray(q.svarFormat) && q.svarFormat[0] === 'uttryck' && /sqrt/.test(q.rättSvar[0]);
    assert.equal(q.kgInstruktion, exakt ? 'Svara exakt.' : undefined, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
});

test('inga svar och inga uppgiftstexter upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === OMR && q.svarstyp !== 'alternativ' && q.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ')) {
    const krock = omr.filter((w) => w.id !== q.id && JSON.stringify(w.rättSvar) === JSON.stringify(q.rättSvar)).map((w) => w.id);
    assert.deepEqual(krock, [], q.id);
  }
  /* 2.1900 var först en kopia av 2.1772 (rötter i förhållandet 1 : 3) och byttes ut. */
  assert.notEqual(Q('2.1900').t, B.find((x) => x.id === '2.1772').t);
});

test('varje svar löser sin ekvation', () => {
  const ekv = {
    '2.1870': [3, -10], '2.1871': [-9, 14], '2.1872': [10, 21], '2.1873': [-2, -24], '2.1876': [1, -30], '2.1877': [-12, 35],
    '2.1878': [14, 49], '2.1879': [4, -45], '2.1880': [4, -32], '2.1882': [1, -12], '2.1883': [-2, -15], '2.1884': [-0.5, -1.5],
    '2.1885': [-2, 0.75], '2.1886': [-6, 7], '2.1887': [2, -4], '2.1888': [-3, -28], '2.1889': [-10, 9], '2.1890': [5, 2],
    '2.1891': [5, -50], '2.1892': [2, -7], '2.1895': [-4, 3.75], '2.1896': [-5, 4], '2.1897': [1, -3], '2.1898': [-13, 30],
  };
  for (const [id, [pp, qq]] of Object.entries(ekv)) {
    const r = [].concat(Q(id).rättSvar);
    for (const v of r) { const x = varde(v); assert.ok(Math.abs(x * x + pp * x + qq) < 1e-9, id + ' ' + v); }
  }
  for (const a of [0, 2.5, -4]) for (const v of Q('2.1899').rättSvar) {
    const x = varde(v, a); assert.ok(Math.abs(x * x - 2 * a * x + a * a - 9) < 1e-9, '2.1899 ' + v);
  }
  assert.deepEqual(Q('2.1874').rättSvar, [-5, -6]);
  for (const k of Q('2.1893').rättSvar) assert.equal((k / 2) ** 2 - 9, 0);
  const [pp, qq] = Q('2.1894').rättSvar; for (const x of [4, -6]) assert.equal(x * x + pp * x + qq, 0);
  for (const p of Q('2.1900').rättSvar) {
    const d = (p / 2) ** 2 - 6; assert.ok(d > 0); const s = Math.sqrt(d);
    assert.ok(Number.isInteger(-p / 2 + s) && Number.isInteger(-p / 2 - s), '2.1900 ' + p);
  }
  for (let p = -20; p <= 20; p++) {
    const d = (p / 2) ** 2 - 6; const hel = d >= 0 && Number.isInteger(-p / 2 + Math.sqrt(d)) && Number.isInteger(-p / 2 - Math.sqrt(d)) && d > 0;
    assert.equal(hel, Q('2.1900').rättSvar.includes(p), 'p = ' + p);
  }
  for (const x of Q('2.1901').rättSvar) assert.equal((x * x + x) ** 2 - 8 * (x * x + x) + 12, 0);
  assert.equal(Q('2.1875').rättSvar, '\\(x=4\\pm\\sqrt{16-12}\\)');
  assert.equal(Q('2.1881').rättSvar, 'Ingen');
});
