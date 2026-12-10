'use strict';
/* Ma2 kvadreringsreglerna, påfyllnad 2026-12-09 (agent/MA2_KVADRERINGSREGLERNA_2026-12-09.md):
   32 kort 1.1337–1.1368 (omgång 22). Kontrollerar metadata, nivåer, facit, flerval, figuren och att varje svar stämmer. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'kvadreringsreglerna';
const nya = B.filter((q) => q.tillagd === 'ma2 kvadreringsreglerna 2026-12-09');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
/* Uttryckssvaren jämförs numeriskt med uppgiftens uttryck i några punkter. */
const js = (s) => s.replace(/sqrt/g, 'Math.sqrt').replace(/(\d)([a-z(])/g, '$1*$2').replace(/\)\(/g, ')*(').replace(/\)([a-z])/g, ')*$1')
  .replace(/([xya])(?=[xya(])/g, '$1*').replace(/(^|\()-/g, '$10-').replace(/\^/g, '**').replace(/M\*ath/g, 'Math');
const ut = (s) => Function('x', 'y', 'a', 'return ' + js(s));
const samma = (id, orig) => {
  const f = ut(Q(id).rättSvar), g = ut(orig);
  for (const v of [[1.3, 0.7, 2.1], [2.4, -1.9, 0.8], [-1.7, 2.2, -0.6]]) assert.ok(Math.abs(f(...v) - g(...v)) < 1e-9, id);
};

test('32 kort 1.1337–1.1368 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1337 + i)));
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
  assert.deepEqual(fam, { 'Utveckla med kvadreringsreglerna': 13, 'Kvadreringsregler med parametrar och rötter': 19 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|Endast svar|abc-formeln/;
  for (const q of nya) {
    const alt = (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' ');
    assert.doesNotMatch(q.t + q.s + q.ledtrad + alt, FORBJUDET, q.id);
    for (const k of ['t', 's', 'ledtrad']) assert.doesNotMatch(q[k], /[\u0000-\u001f]/, q.id + ': styrtecken i ' + k);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.match(q.s, /kvadreringsregeln: \\\(\(a[+-]b\)\^2=a\^2[+-]2ab\+b\^2\\\)/, q.id + ': regeln utskriven');
    assert.match(q.s, /facit-svar/, q.id);
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 20, q.id + ': för kort ledtråd');
    assert.equal(q.kgInstruktion, undefined, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
});

test('ramfiguren har sina texter inom bilden och utanför ramen', () => {
  const svg = Q('1.1366').t.match(/<svg[^>]*viewBox="0 0 (\d+) (\d+)"[\s\S]*?<\/svg>/);
  const [W, H] = [Number(svg[1]), Number(svg[2])];
  for (const m of svg[0].matchAll(/<text x="([\d.]+)" y="([\d.]+)"[^>]*>([^<]*)</g)) {
    const [x, y] = [Number(m[1]), Number(m[2])];
    assert.ok(x > 5 && x < W - 30 && y > 12 && y < H - 3, m[3]);
    if (m[3] !== 'tavla') assert.ok(y > 230, m[3] + ' står under ramen');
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
    '1.1337': '(x+9)^2', '1.1338': '(a-4)^2', '1.1339': '(2x+1)^2', '1.1340': '(5-y)^2', '1.1344': '(x+2)^2', '1.1346': '(x-10)^2',
    '1.1347': '(4+x)^2', '1.1348': '(3a+1)^2', '1.1349': '(x+1/2)^2', '1.1350': '(2x-3y)^2', '1.1351': '(x+3)^2-x^2',
    '1.1352': '(x-1)^2+(x+1)^2', '1.1355': '2(x+4)^2', '1.1357': '(x+5)^2-x^2', '1.1358': '(x^2+3)^2',
  };
  for (const [id, orig] of Object.entries(uttryck)) samma(id, orig);
  assert.ok(Math.abs(ut(Q('1.1354').rättSvar)() - (Math.sqrt(5) - 1) ** 2) < 1e-12);
  assert.ok(Math.abs(ut(Q('1.1362').rättSvar)() - (Math.sqrt(7) + Math.sqrt(3)) ** 2) < 1e-12);
  const tal = { '1.1341': 21 ** 2, '1.1342': 99 ** 2, '1.1345': 49, '1.1356': 48 ** 2, '1.1360': 53, '1.1364': 24, '1.1368': 12 };
  for (const [id, v] of Object.entries(tal)) assert.equal(Q(id).rättSvar, v, id);
  const x53 = Q('1.1353').rättSvar; assert.equal((x53 - 2) ** 2, x53 ** 2 - 16);
  const x61 = Q('1.1361').rättSvar; assert.equal((x61 + 5) ** 2 - (x61 - 3) ** 2, 80);
  const s = Q('1.1363').rättSvar; assert.equal((s + 4) ** 2 - s ** 2, 120);
  const x66 = Q('1.1366').rättSvar; assert.equal((x66 + 2) ** 2 - x66 ** 2, 32);
  const [a, b] = Q('1.1359').rättSvar; for (const x of [0, 1, -2]) assert.equal((a * x + b) ** 2, 9 * x * x - 24 * x + 16);
  const [a2, b2] = Q('1.1365').rättSvar; for (const x of [0, 1, -2]) assert.equal((x + a2) ** 2 + b2, x * x - 6 * x + 14);
  const [n, m] = Q('1.1367').rättSvar; assert.equal(m, n + 1); assert.equal(n * n + m * m, 365);
  assert.equal(Q('1.1343').rättSvar, '\\(12x\\)');
});
