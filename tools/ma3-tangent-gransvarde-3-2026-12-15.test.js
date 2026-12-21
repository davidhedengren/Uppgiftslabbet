'use strict';
/* Ma3c tangent och sekant (1.1629–1.1660, omgång 52) och gränsvärde (1.1661–1.1692, omgång 53), påfyllnad 2026-12-15
   (agent/MA3_TANGENT_GRANSVARDE_3_2026-12-15.md). Kontrollerar metadata, nivåer, facit, flerval och räknar om varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const OMG = [['tangent_sekant', 'ma3 tangent_sekant 3 2026-12-15', 1629], ['gransvarde', 'ma3 gransvarde 3 2026-12-15', 1661]];
const FLYTT_1217 = new Set(['1.483', '1.941', '1.1568', '1.1661', '1.1666', '1.1670', '1.1502', '1.1517', '3.51', '3.816', '1.1516', '1.1579', '1.1679', '1.276', '1.277', '1.1687']); // 2026-12-17: ensidiga gränsvärden flyttade till deriverbarhet (tools/mato1-gransvarde-nivaer-2026-12-17.py)
const Q = (id) => { const t = B.find((x) => x.id === id && x.tillagd && x.tillagd.endsWith('3 2026-12-15')); assert.ok(t, id); return t; };
const nara = (a, b, e = 1e-6) => assert.ok(Math.abs(a - b) < e, `${a} ≠ ${b}`);
const lim = (f, a, h = 1e-6) => (f(a - h) + f(a + h)) / 2;
const sek = (f, a, b) => (f(b) - f(a)) / (b - a);
const tang = (f, a, h = 1e-6) => (f(a + h) - f(a - h)) / (2 * h);
const oandl = (f) => f(1e7);

for (const [OMR, TAG, START] of OMG) {
  const nya = B.filter((q) => q.tillagd === TAG);
  test(`${OMR}: 32 kort 1.${START}–1.${START + 31} med rätt metadata och nivåer`, () => {
    assert.equal(nya.length, 32);
    assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (START + i)));
    const niv = {};
    for (const q of nya) {
      const fl = FLYTT_1217.has(q.id);
      assert.equal(q.omr, fl ? 'deriverbarhet' : OMR, q.id); assert.equal(q.kap, fl ? 3 : 1, q.id); assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
      niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
      const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
      if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
    }
    // 2026-12-17 (gransvarde): 1.1664, 1.1665, 1.1667 och 1.1668 nivå 1 → 2; 1.1674, 1.1677 och 1.1681 nivå 2 → 3.
    // 21 december, 1.1670 kräver val av uttryck och insättning av ett negativt tal.
    assert.deepEqual(niv, OMR === 'gransvarde' ? { 1: 7, 2: 12, 3: 8, 4: 3, 5: 2 } : { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  });

  test(`${OMR}: facit, ledtrådar och flerval följer reglerna`, () => {
    const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|[Aa]vrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|Endast svar|abc-formeln|decimaler\.|streckad/;
    const MALL = /facit-rubrik">(Förenkla|Lös ekvationen|Steg \d|Första villkoret|Andra villkoret|Faktorisera nämnaren)</;
    for (const q of nya) {
      const synlig = q.t + q.s + q.ledtrad + (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' ');
      assert.doesNotMatch(synlig, FORBJUDET, q.id);
      assert.doesNotMatch(q.s, MALL, q.id + ': allmän mallrubrik');
      assert.match(q.s, /facit-steglista/, q.id);
      assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
      assert.equal((q.s.match(/<div/g) || []).length, (q.s.match(/<\/div>/g) || []).length, q.id + ': balanserade div');
      assert.doesNotMatch(q.s, /<p><\/p>/, q.id);
      assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 20, q.id);
      assert.equal(q.kgInstruktion, undefined, q.id);
      if (q.svarstyp === 'alternativ') {
        assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
        assert.equal(q.alternativ[0].ratt, false, q.id + ': rätt alternativ inte först');
        assert.equal(q.alternativ.find((a) => a.ratt).txt, q.rättSvar, q.id);
        for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
      }
      if (q.svarstyp === 'flera_delar') assert.equal(q.svarEtiketter.length, q.rättSvar.length, q.id + ': namngivna svarsrutor');
    }
  });

  test(`${OMR}: inga svar och inga frågetexter upprepar ett annat kort i området`, () => {
    const omr = B.filter((q) => q.omr === OMR);
    const text = (t) => t.replace(/<svg[^]*?<\/svg>/g, '').replace(/<[^>]+>/g, '').trim();
    const norm = (v) => JSON.stringify(typeof v === 'string' && v.trim() !== '' && !isNaN(+v) ? +v : v);
    for (const q of nya) {
      if (q.svarstyp !== 'alternativ') {
        const krock = omr.filter((w) => w.id !== q.id && w.svarstyp !== 'alternativ' && norm(w.rättSvar) === norm(q.rättSvar));
        assert.deepEqual(krock.map((w) => w.id), [], q.id);
      }
      assert.deepEqual(omr.filter((w) => w.id !== q.id && text(w.t) === text(q.t)).map((w) => w.id), [], q.id);
    }
  });
}

test('tangent och sekant: svaren stämmer', () => {
  const S = (id) => Q(id).rättSvar;
  nara(S('1.1629'), sek((x) => -0.3 * x * x + 0.9 * x + 4.4, -3, 2));
  nara(S('1.1630'), (1500 - 400) / 10);
  nara(S('1.1631'), sek((x) => x * x - 3, 3, 6));
  nara(S('1.1632'), (1 - 3) / (3 + 2));
  nara(S('1.1634'), 3 * 4 + 5);
  nara(S('1.1635'), sek((x) => 12 / x, 1, 2));
  nara(S('1.1636'), sek((t) => 2.5 * t * t + 15 * t, 2, 6));
  nara(S('1.1637'), sek((t) => 200 * 2 ** t, 1, 3));
  nara(S('1.1638'), sek((t) => 100 - 29 / 3 * t - t * t / 3, 1, 6));
  nara(S('1.1639'), sek((x) => 20 - x * x, 2, 6));
  nara(S('1.1640'), 3 + 4 * 4);
  nara(S('1.1641'), sek((t) => 1.5 * t * t + 1.5 * t, 2.9, 3.1));
  assert.equal(S('1.1642'), 'y=-1.5x+4'); assert.equal(S('1.1643'), 'h+1'); assert.equal(S('1.1647'), 'y=0.5x+1');
  nara(sek((x) => x * x - 5 * x, 3, 3.37), 1.37);
  nara(S('1.1644'), sek((t) => 4.9 * t * t, 0.5, 1));
  nara(sek((x) => S('1.1645') * 2 ** x, 1, 3), 1.2);
  nara(S('1.1646'), tang((t) => 30 * Math.exp(0.25 * (t - 6)), 6));
  nara(S('1.1648'), tang(Math.sqrt, 9));
  nara(S('1.1650'), sek((x) => 0.03 * x * x + 6 * x + 400, 100, 300));
  nara(S('1.1651'), tang((x) => 2 * x * x + x, -2));
  nara(S('1.1652'), 0.5 * 5 * 10);
  nara(S('1.1653'), tang((t) => 25 * t - t * t, 2));
  nara(sek((x) => x * x - 4 * x, 1, S('1.1654')), 5.5);
  const s = (t) => 1.5 + 14 * t - 4.9 * t * t, t2 = (14 + Math.sqrt(196 - 4 * 4.9 * 8.5)) / 9.8;
  nara(s(t2), 10); nara(S('1.1656'), Math.abs(tang(s, t2)), 0.01);
  nara(sek((x) => x ** 3, S('1.1657') - 1, S('1.1657') + 1), 25, 1e-6);
  const V = (t) => 2000 + 120 * t - 3 * t * t, [m, tt] = S('1.1658');
  nara(m, sek(V, 5, 22)); nara(tang(V, tt), m);
  const [p, q] = S('1.1659');
  nara(sek((x) => x * x, p, q), tang((x) => x * x, 1.5)); nara(p * p - 3 * p, 10); nara(q * q - 3 * q, 10);
  for (const k of S('1.1660')) { const a = k / 2; nara(k * (1 - a) + a * a, -3); }
  assert.match(S('1.1633'), /^Medelhastigheten/);
  assert.match(S('1.1655'), /k_A\\gt k_\{AB\}\\gt k_B/);
});

test('gränsvärde: svaren stämmer', () => {
  const S = (id) => Q(id).rättSvar;
  nara(S('1.1661'), 0.5 * 2 - 3.5);
  nara(S('1.1662'), lim((x) => x ** 3 + 2 * x, 3));
  nara(S('1.1663'), lim((x) => (x ** 3 - 8) / (5 * (x - 2)), 2));
  nara(S('1.1664'), oandl((x) => (6 * x + 1) / (5 * x)));
  nara(S('1.1665'), 220 - 200 * Math.exp(-0.1 * 1e3));
  nara(S('1.1667'), lim((x) => (2 * x * x + 17 * x) / x, 0));
  nara(S('1.1668'), 1500 + 6500 * 0.8 ** 500);
  nara(S('1.1669'), 5 ** 2 - 6);
  nara(S('1.1670'), (-3) ** 3 + 1);
  nara(S('1.1672'), lim((x) => (x * x + 1) / (x * x - 1), 2));
  nara(S('1.1673'), lim((x) => (x * x - x - 42) / (x + 6), -6));
  nara(S('1.1674'), lim((x) => (x * x - 1) / (x * x + 3 * x - 4), 1));
  nara(S('1.1675'), oandl((x) => (3 * x - 7 * x * x) / (2 * x * x + 5)));
  nara(S('1.1676'), 1000 * Math.E, 0.01);
  nara(16 + 4 * S('1.1677') + 3, 0, 1e-12);
  nara(S('1.1678'), 3 * (-0.5 * 1 - 1));
  nara(4 * S('1.1679'), 2 + 7);
  assert.deepEqual(S('1.1680'), [1500, 400]);
  nara(S('1.1681'), lim((x) => (x ** 3 + x * x - 12 * x) / (x + 4), -4));
  nara(S('1.1682'), -3 / 4);
  nara(S('1.1683'), lim((x) => (Math.sqrt(3 * x + 4) - 4) / (x - 4), 4), 1e-5);
  nara(S('1.1684'), lim((x) => (x ** 4 - 1) / (x * x + x - 2), 1));
  const [vmax, L] = S('1.1685'); nara(vmax, oandl((l) => 18 * l / (l + 250)), 1e-3); nara(18 * L / (L + 250), vmax / 2);
  const [a3, b3] = S('1.1686'); nara(oandl((x) => (a3 * x + b3) / (x - 2)), 3, 1e-5); nara(b3 / -2, -4);
  const [v, h] = S('1.1687'); nara(v, lim((x) => x + 2, 2)); nara(h, lim((x) => (x * x - 5 * x + 6) / (x - 2), 2));
  const [a4, b4] = S('1.1688'); nara(9 + 3 * a4 + b4, 0); nara(lim((x) => (x * x + a4 * x + b4) / (x * x - 9), 3), 1.5);
  nara(S('1.1689'), 21 + 64 * 0.8 ** 3);
  nara(S('1.1690'), lim((x) => (1 / (x * x) - 1 / 9) / (x - 3), 3));
  const [a5, b5] = S('1.1691'); assert.equal(b5, 1); nara(oandl((x) => Math.sqrt(x * x + a5 * x + 3) - b5 * x), 2.5, 1e-5);
  let Ld = 0; for (let i = 0; i < 300; i++) Ld = 0.75 * Ld + 30; nara(S('1.1692'), Ld);
  assert.equal(S('1.1666'), 'Gränsvärdet finns inte');
  assert.match(S('1.1671'), /allt närmare 2/);
});
