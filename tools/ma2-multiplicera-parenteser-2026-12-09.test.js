'use strict';
/* Ma2 multiplicera parenteser, påfyllnad 2026-12-09 (agent/MA2_MULTIPLICERA_PARENTESER_2026-12-09.md):
   32 kort 1.1305–1.1336 (omgång 19). Kontrollerar metadata, nivåer, facit, flerval, figurerna och att varje svar stämmer. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'multiplicera_parenteser';
const nya = B.filter((q) => q.tillagd === 'ma2 multiplicera parenteser 2026-12-09');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
/* Uttryckssvaren jämförs numeriskt med uppgiftens produkt i några punkter. */
const js = (s) => s.replace(/(\d)([a-z(])/g, '$1*$2').replace(/\)\(/g, ')*(').replace(/\)([a-z])/g, ')*$1')
  .replace(/([xyabn])\(/g, '$1*(').replace(/([xyab])(?=[xyab])/g, '$1*').replace(/(^|\()-/g, '$10-').replace(/\^/g, '**');
const ut = (s) => Function('x', 'y', 'a', 'b', 'return ' + js(s));
const samma = (id, orig) => {
  const f = ut(Q(id).rättSvar), g = ut(orig);
  for (const v of [[1.3, 0.7, 2.1, 1.6], [2.4, 1.9, 0.8, 3.2], [-1.7, 2.2, -0.6, 0.9]]) assert.ok(Math.abs(f(...v) - g(...v)) < 1e-6, id);
};

test('32 kort 1.1305–1.1336 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1305 + i)));
  const niv = {}, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 1, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    assert.equal(q.miniräknare, false, q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  assert.deepEqual(fam, { 'Utveckla produkter av parenteser': 17, 'Förenkla och bestämma konstanter': 15 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|Endast svar/;
  for (const q of nya) {
    const alt = (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' ');
    assert.doesNotMatch(q.t + q.s + q.ledtrad + alt, FORBJUDET, q.id);
    for (const k of ['t', 's', 'ledtrad']) assert.doesNotMatch(q[k], /[\u0000-\u001f]/, q.id + ': styrtecken i ' + k);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.match(q.s, /facit-svar/, q.id);
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 25, q.id + ': för kort ledtråd');
    assert.equal(q.kgInstruktion, undefined, q.id);
    if (q.svarstyp === 'uttryck') assert.equal(q.svarFormat, 'förenklat_polynom', q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
});

test('figurerna har sina etiketter inom bilden', () => {
  for (const id of ['1.1309', '1.1333']) {
    const svg = Q(id).t.match(/<svg[^>]*viewBox="0 0 (\d+) (\d+)"[\s\S]*?<\/svg>/);
    assert.ok(svg, id);
    const [W, H] = [Number(svg[1]), Number(svg[2])];
    for (const m of svg[0].matchAll(/<text x="([\d.]+)" y="([\d.]+)"/g)) {
      assert.ok(Number(m[1]) > 5 && Number(m[1]) < W - 5 && Number(m[2]) > 10 && Number(m[2]) < H - 3, id + ' ' + m[0]);
    }
  }
});

test('inga svar upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === OMR && q.svarstyp !== 'alternativ' && q.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ')) {
    const krock = omr.filter((w) => w.id !== q.id && JSON.stringify(w.rättSvar) === JSON.stringify(q.rättSvar)).map((w) => w.id);
    assert.deepEqual(krock, [], q.id);
  }
});

test('varje svar stämmer', () => {
  const uttryck = {
    '1.1305': '(x+6)(x+1)', '1.1306': '(y-5)(y+8)', '1.1307': '(3x+2)(x+4)', '1.1308': '(a+1)(a-9)', '1.1309': '(2x+1)(x+5)',
    '1.1311': '(x+5)(x+2)-x^2', '1.1312': '(2-x)(4+x)', '1.1314': '(5a+2)(a-1)', '1.1315': '2(x+3)+(x+1)(x+2)', '1.1316': '(x+7)(x-2)',
    '1.1317': '(2x+3)(3x-4)', '1.1318': '-2(x-4)(x+1)', '1.1319': '(x+2)(x+6)-(x+3)(x+4)', '1.1320': 'x(x+2)(x-5)',
    '1.1321': '(x^2+1)(x-3)', '1.1324': '(x+3)(x-2)', '1.1325': '(a+2b)(3a-b)', '1.1326': '(3x-1)(x+2)-3(x^2+1)',
    '1.1331': '(x+1)(x+2)(x-3)', '1.1333': 'x(30-2x)(20-2x)',
  };
  for (const [id, orig] of Object.entries(uttryck)) samma(id, orig);
  assert.equal(Q('1.1310').alternativ.find((a) => a.ratt).txt, '\\(2x^2+5x-3\\)');
  assert.equal(Q('1.1313').rättSvar, 12);
  const x22 = 4; assert.equal((x22 + 5) * (x22 - 1), x22 ** 2 + 11); assert.equal(Q('1.1322').rättSvar, 4);
  const b = Q('1.1323').rättSvar; assert.equal(b - 3, 2); assert.equal(-3 * b, -15);
  const a = Q('1.1327').rättSvar; assert.ok(Math.abs(a + 4 - 4 * a) < 1e-12);
  const x28 = Q('1.1328').rättSvar; assert.ok(Math.abs((2 * x28 + 1) * (x28 - 3) - (2 * x28 - 1) * (x28 + 2)) < 1e-12);
  for (const x of [0, 3, 7.5]) assert.equal((x + 4) ** 2 - (x + 3) * (x + 5), Q('1.1329').rättSvar);
  const [a30, b30] = Q('1.1330').rättSvar;
  for (const x of [0.5, 2, -3]) assert.ok(Math.abs((a30 * x - 2) * (x + b30) - (4 * x * x + 10 * x - 6)) < 1e-9);
  const [a32, b32] = Q('1.1332').rättSvar;
  for (const x of [0.5, 2, -3]) assert.ok(Math.abs((x + a32) * (x * x - 2 * x + b32) - (x ** 3 + 3 * x * x - 7 * x + 15)) < 1e-9);
  const x34 = Q('1.1334').rättSvar; assert.equal((x34 + 2) * (x34 + 3) - (x34 - 1) * (x34 + 4), 3 * x34);
  const n = Q('1.1335').rättSvar; assert.equal((n + 2) * (n + 3) - n * (n + 1), 98);
  const [a36, b36, c36] = Q('1.1336').rättSvar;
  for (const x of [0.5, 2, -3]) assert.ok(Math.abs((x * x + a36 * x + 2) * (x + b36) - (x ** 3 + 5 * x * x + c36 * x + 6)) < 1e-9);
});
