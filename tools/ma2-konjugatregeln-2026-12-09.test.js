'use strict';
/* Ma2 konjugatregeln, påfyllnad 2026-12-09 (agent/MA2_KONJUGATREGELN_2026-12-09.md):
   32 kort 1.1273–1.1304 (omgång 17). Kontrollerar metadata, nivåer, facit, flerval, figuren och att varje svar stämmer. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'konjugatregeln';
const nya = B.filter((q) => q.tillagd === 'ma2 konjugatregeln 2026-12-09');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const lika = (id, v) => assert.deepEqual(Q(id).rättSvar, v, id);
/* Uttryckssvaren jämförs numeriskt med uppgiftens uttryck i några punkter. */
const js = (s) => s.replace(/(\d)([a-z(])/g, '$1*$2').replace(/\)\(/g, ')*(').replace(/\^/g, '**');
const ut = (s) => Function('x', 'y', 'a', 'b', 't', 'return ' + js(s));
const samma = (id, orig) => {
  const f = ut(Q(id).rättSvar), g = ut(orig);
  for (const v of [[1.3, 0.7, 2.1, 1.6, 0.4], [2.4, 1.9, 0.8, 3.2, 5.5]]) assert.ok(Math.abs(f(...v) - g(...v)) < 1e-6, id);
};

test('32 kort 1.1273–1.1304 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1273 + i)));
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
  assert.deepEqual(fam, { 'Utveckla och räkna med konjugatregeln': 18, 'Faktorisera och lösa ekvationer med konjugatregeln': 14 });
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
    if (q.svarstyp === 'uttryck') assert.ok(['förenklat_polynom', 'faktoriserat'].includes(q.svarFormat), q.id);
    if (/^Faktorisera/.test(q.t.replace(/<[^>]+>/g, ''))) assert.equal(q.svarFormat, 'faktoriserat', q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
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

test('uttryckssvaren är lika med uppgiftens uttryck', () => {
  samma('1.1273', '(x+8)*(x-8)'); samma('1.1274', '(3*a-1)*(3*a+1)'); samma('1.1275', '(6-t)*(6+t)');
  samma('1.1276', 'x^2-36'); samma('1.1277', '9*y^2-16'); samma('1.1283', '(a+3)*(a-3)'); samma('1.1284', '4*x^2-1');
  samma('1.1285', '(x^3+2)*(x^3-2)'); samma('1.1287', '50-2*x^2'); samma('1.1292', '(a+b)*(a-b)+b^2');
  samma('1.1295', '(2*x+3)^2-(2*x-3)^2'); samma('1.1300', 'x^4-81'); samma('1.1301', '(a-2)*(a+2)*(a^2+4)*(a^4+16)');
});

test('talsvaren stämmer', () => {
  lika('1.1278', 41 * 39); lika('1.1279', 21 * 19); lika('1.1280', [-10, 10]); lika('1.1282', 144);
  for (const x of [1.3, -2]) assert.equal((2 * x + 5) * (2 * x - 5) - 4 * x * x + 25 < 1e-9, true); lika('1.1286', -25);
  lika('1.1288', [-4.5, 4.5]); assert.ok(Math.abs(Q('1.1289').rättSvar - 9.8 * 10.2) < 1e-9);
  lika('1.1290', 75 ** 2 - 25 ** 2); lika('1.1291', [-8, 8]); assert.equal((8 - 2) * (8 + 2), 60); lika('1.1294', 1001 ** 2 - 999 ** 2);
  lika('1.1296', [3, -1]); for (const x of [3, -1]) assert.equal((3 * x - 1) ** 2 - (x + 5) ** 2, 0);
  lika('1.1297', 5); lika('1.1298', [22, 23]); assert.equal(23 ** 2 - 22 ** 2, 45); lika('1.1299', 10); assert.equal(Q('1.1299').svarEnhet, 'm²');
  lika('1.1302', 14); assert.equal(22 * 8 - 21 * 7, 29); lika('1.1303', [49, 51]); assert.equal(49 * 51, 2499);
  lika('1.1304', (2025 ** 2 - 1) / 2024);
});

test('flerval och figur', () => {
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('1.1281'), '\\(4x^2-9\\)'); assert.equal(ratt('1.1293'), '\\(x^2-49\\)');
  const t = Q('1.1299').t, vb = t.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);
  assert.ok(vb);
  for (const m of t.matchAll(/<text[^>]*\bx="([-\d.]+)"[^>]*\by="([-\d.]+)"[^>]*>([^<]*)/g)) {
    const w = m[3].length * 7.5, x = +m[1], anchor = /text-anchor="end"/.test(m[0]) ? 'end' : /start/.test(m[0]) ? 'start' : 'middle';
    const x0 = anchor === 'end' ? x - w : anchor === 'start' ? x : x - w / 2;
    assert.ok(x0 >= 0 && x0 + w <= +vb[1], 'texten ' + m[3] + ' inom bilden');
  }
});
