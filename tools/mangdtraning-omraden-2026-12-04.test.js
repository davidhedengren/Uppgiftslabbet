'use strict';
// Mängdträning i tunna områden 2026-12-04 (agent/MANGDTRANING_OMRADEN_2026-12-04.md).
// Svaren räknas om oberoende av byggskriptet tools/bygg-mangdtraning-2026-12-04.py.
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

function bank(fil, namn) {
  const c = { window: {} };
  vm.runInNewContext(fs.readFileSync(fil, 'utf8'), c);
  return c.window[namn];
}
const rad = (v) => (v * Math.PI) / 180;
const deg = (x) => (x * 180) / Math.PI;
const near = (a, b, t, m) => assert.ok(Math.abs(a - b) <= t, `${m}: ${a} != ${b}`);

// Antal trianglar när A, b = AC och a = BC är givna (A spetsig).
function antal(A, b, a) {
  const h = b * Math.sin(rad(A));
  if (a < h - 1e-9) return 0;
  if (Math.abs(a - h) < 1e-9 || a >= b) return 1;
  return 2;
}

const MATO1 = bank('uppgiftermato1.js', 'BANKMATO1');
const q1 = (id) => MATO1.find((x) => x.id === id);

test('Ma3c sinussatsen_tva_fall: 4.611–4.618 finns med rätt område, nivå och markering', () => {
  for (let n = 611; n <= 618; n++) {
    const q = q1(`4.${n}`);
    assert.ok(q, `4.${n}`);
    assert.equal(q.omr, 'sinussatsen_tva_fall');
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    assert.ok(q.ledtrad && q.s.includes('facit-steglista'), q.id);
    for (const k of ['t', 's', 'ledtrad']) {
      assert.ok(!q[k].includes('<p></p>'), `${q.id} ${k}`);
      // Råa < och > i matematik bryter HTML (t.ex. "h<a<b" blir en <a>-tagg).
      for (const m of q[k].matchAll(/\\\((.+?)\\\)|\\\[(.+?)\\\]/g)) assert.ok(!/[<>]/.test(m[0]), `${q.id} ${k} ${m[0]}`);
    }
  }
});

test('Ma3c sinussatsen_tva_fall: svaren stämmer', () => {
  assert.equal(q1('4.611').rättSvar, 180 - 58);
  assert.equal(q1('4.612').rättSvar, 12 * Math.sin(rad(30)) > 5.999 ? 6 : NaN);
  assert.equal(q1('4.613').rättSvar, antal(35, 8, 6));
  assert.equal(q1('4.614').rättSvar, antal(40, 5, 3));
  const B = deg(Math.asin((6.2 * Math.sin(rad(48))) / 11));
  near(q1('4.615').rättSvar, Math.round(B * 10) / 10, 1e-9, '4.615');
  assert.ok(48 + 180 - B > 180, 'den trubbiga vinkeln får inte plats');
  assert.deepEqual([...q1('4.616').rättSvar].sort((a, b) => a - b), [180 - 35 - 110, 180 - 35 - 70]);
  near(q1('4.617').rättSvar, Math.round(9 * Math.sin(rad(42)) * 10) / 10, 1e-9, '4.617');
  const ratt = q1('4.618').alternativ.filter((a) => a.ratt);
  assert.equal(ratt.length, 1);
  assert.match(ratt[0].txt, /30\^\\circ.*10.*7/);
  assert.equal(q1('4.618').rättSvar, ratt[0].txt);
  assert.equal(antal(30, 10, 7), 2);
  for (const a of q1('4.618').alternativ) assert.ok(a.kommentar, a.txt);
});

test('Ma3c sinussatsen_tva_fall: miniräknare bara där sinusvärdet inte är exakt', () => {
  for (const id of ['4.611', '4.612', '4.616']) assert.equal(q1(id).miniräknare, false, id);
  for (const id of ['4.613', '4.614', '4.615', '4.617']) assert.equal(q1(id).miniräknare, true, id);
});

const MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
const q2 = (id) => MATO2.find((x) => x.id === id);
const sorterad = (a) => [...a].sort((x, y) => x - y);
// Antal lösningar till f(x) = y0 på [a, b) genom teckenbyten i ett fint rutnät (förskjutet för att undvika exakta träffar).
function rotter(f, y0, a, b, n = 200000) {
  let k = 0;
  for (let i = 0; i < n; i++) {
    const x1 = a + ((b - a) * (i + 0.37)) / n, x2 = a + ((b - a) * (i + 1.37)) / n;
    if ((f(x1) - y0) * (f(x2) - y0) < 0) k++;
  }
  return k;
}

test('Ma4 trig_problemlosning_1: 1.708–1.717 finns med rätt område och markering', () => {
  for (let n = 708; n <= 717; n++) {
    const q = q2(`1.${n}`);
    assert.ok(q, `1.${n}`);
    assert.equal(q.omr, 'trig_problemlosning_1');
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    for (const k of ['t', 's', 'ledtrad']) {
      assert.ok(!q[k].includes('<p></p>'), `${q.id} ${k}`);
      for (const m of q[k].matchAll(/\\\((.+?)\\\)|\\\[(.+?)\\\]/g)) assert.ok(!/[<>]/.test(m[0]), `${q.id} ${k} ${m[0]}`);
    }
  }
});

test('Ma4 trig_problemlosning_1: svaren stämmer', () => {
  const s = (v) => Math.sin(rad(v)), c = (v) => Math.cos(rad(v));
  near(q2('1.708').rättSvar, 1 - 2 * 0.3 ** 2, 1e-12, '1.708');
  near(q2('1.709').rättSvar, 2.5 * Math.sqrt(1 - 0.28 ** 2), 1e-12, '1.709');
  const v = deg(Math.asin(10 / 12.5));
  assert.deepEqual(sorterad(q2('1.710').rättSvar), [Math.round(v * 10) / 10, Math.round((180 - v) * 10) / 10]);
  assert.deepEqual(sorterad(q2('1.711').rättSvar), [15, 75]);
  for (const x of q2('1.711').rättSvar) near(32 * s(x) * c(x), 8, 1e-9, '1.711');
  const t = deg(Math.atan(2));
  assert.deepEqual(sorterad(q2('1.712').rättSvar), [Math.round(t * 10) / 10, Math.round((t + 180) * 10) / 10]);
  assert.equal(rotter((x) => s(x) - 2 * c(x), 0, 0, 360), 2);
  assert.equal(q2('1.713').rättSvar, 70);
  near(s(2 * 70), s(2 * 20), 1e-12, '1.713');
  assert.equal(q2('1.714').rättSvar, rotter((x) => 12 + 8 * s(x), 16, 0, 360));
  assert.equal(q2('1.715').rättSvar, rotter((x) => 4 + 1.5 * s(30 * x), 5, 0, 24));
  // 2cos x = a på [0°, 360°): a = 2 bara i x = 0, a = -2 bara i x = 180°; andra a i (-2, 2) ger två lösningar.
  assert.deepEqual(sorterad(q2('1.716').rättSvar), [-2, 2]);
  assert.equal(rotter((x) => 2 * c(x), 1.3, 0, 360), 2);
  const ratt = q2('1.717').alternativ.filter((a) => a.ratt);
  assert.equal(ratt.length, 1);
  assert.equal(q2('1.717').rättSvar, ratt[0].txt);
  assert.match(ratt[0].txt, /0\\le k&lt;1/);
  assert.equal(rotter(s, 0.5, 0, 180), 2);
  for (const a of q2('1.717').alternativ) assert.ok(a.kommentar, a.txt);
});

test('Ma4 trig_problemlosning_1: miniräknare bara när arcsin eller arctan behövs numeriskt', () => {
  for (const id of ['1.709', '1.710', '1.712']) assert.equal(q2(id).miniräknare, true, id);
  for (const id of ['1.708', '1.711', '1.713', '1.714', '1.715', '1.716', '1.717']) assert.equal(q2(id).miniräknare, false, id);
});

test('Ma4 forandringshastigheter: 3.538–3.545 och svaren stämmer', () => {
  for (let n = 538; n <= 545; n++) {
    const q = q2(`3.${n}`);
    assert.equal(q.omr, 'forandringshastigheter', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    assert.ok(q.svarEnhet, q.id);
  }
  near(q2('3.538').rättSvar, 0.8 / (10 * 4), 1e-12, '3.538 pool');
  near(q2('3.539').rättSvar, -0.0065 * 8, 1e-12, '3.539 flygplan');
  near(q2('3.540').rättSvar, 1.8 * 4, 1e-12, '3.540 Fahrenheit');
  // Vasen i figuren: V = h^3/6, så dV/dh = h^2/2 = 50 vid h = 10.
  near(q2('3.541').rättSvar, (10 ** 2 / 2) * 0.4, 1e-12, '3.541 vas');
  near(q2('3.542').rättSvar, 1.6 * 1.4, 1e-12, '3.542 skuggans spets');
  near(q2('3.543').rättSvar, (-1200 / 16) * -0.5, 1e-12, '3.543 cykelpump');
  near(q2('3.544').rättSvar, ((Math.PI * 30) / 2) * 2, 1e-12, '3.544 pizza');
  near(q2('3.545').rättSvar, ((2 * 10) / 20) * 0.5, 1e-12, '3.545 effekt');
  assert.match(q2('3.539').kgInstruktion, /negativ förändringshastighet/);
});

test('Enheter i Kunskapsgymmets svarsinstruktioner har rätt skiftläge (2026-12-04)', () => {
  const MA2 = bank('uppgifterma2.js', 'BANKMA2');
  const alla = [...MATO1, ...MATO2, ...MA2];
  const kg = alla.map((q) => q.kgInstruktion || '').join('\n');
  for (const fel of ['Svara i °c', 'Svara i °f', 'Svara i kwh', 'Svara i n/s', 'Svara i k/s']) assert.ok(!kg.includes(fel), fel);
  assert.equal(q2('3.528').svarEnhet, 'N/s');
  assert.equal(q2('3.529').svarEnhet, 'K/s');
});

test('Ma3c deriverbarhet: 3.1280–3.1287 och svaren stämmer', () => {
  for (let n = 1280; n <= 1287; n++) {
    const q = q1(`3.${n}`);
    assert.equal(q.omr, 'deriverbarhet', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
  }
  const taxi = (x) => (x <= 10 ? 45 + 15 * x : 195 + 12 * (x - 10));
  near(q1('3.1280').rättSvar, (taxi(14.01) - taxi(13.99)) / 0.02, 1e-9, '3.1280 taxi');
  assert.equal(q1('3.1281').rättSvar, 0);
  near(q1('3.1282').rättSvar, (2.8 - 1.2) / 4, 1e-12, '3.1282 cyklist');
  assert.equal(q1('3.1283').rättSvar, 3);
  const d = (t) => Math.abs(2 * t - 6), der = (f, x) => (f(x + 1e-6) - f(x - 1e-6)) / 2e-6;
  near(q1('3.1284').rättSvar[0], der(d, 1), 1e-6, "d'(1)");
  near(q1('3.1284').rättSvar[1], der(d, 5), 1e-6, "d'(5)");
  const k = q1('3.1285').rättSvar;
  near(1 ** 3, k * 1 - 2, 1e-12, '3.1285 kontinuitet');
  near(3 * 1 ** 2, k, 1e-12, '3.1285 samma lutning');
  near(q1('3.1286').rättSvar, ((2 + 1e-7) ** 2 - 4) / 1e-7, 1e-6, '3.1286');
  const ratt = q1('3.1287').alternativ.filter((a) => a.ratt);
  assert.equal(ratt.length, 1);
  assert.match(ratt[0].txt, /^Nej, grafen gör ett hopp/);
  assert.equal(q1('3.1287').rättSvar, ratt[0].txt);
});

test('Ma5 induktionsbevis: 2.732–2.739 och svaren stämmer', () => {
  const MATF1 = bank('uppgiftermatf1.js', 'BANKMATF1');
  const q5 = (id) => MATF1.find((x) => x.id === id);
  for (let n = 732; n <= 739; n++) {
    const q = q5(`2.${n}`);
    assert.equal(q.omr, 'induktionsbevis', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.equal(q.kurs, undefined, 'Ma5-banken har inget kursfält');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
  }
  const H = (n) => (n * (n - 1)) / 2;
  assert.equal(q5('2.732').rättSvar, H(11) - H(10));
  for (const k of [2, 5, 9]) assert.equal(H(k) + k, ((k + 1) * k) / 2);
  assert.match(q5('2.733').alternativ.find((a) => a.ratt).txt, /\(k\+1\)k/);
  assert.match(q5('2.734').alternativ.find((a) => a.ratt).txt, /\(k\+1\)\^2/);
  assert.equal(q5('2.735').rättSvar, 1 * 2 + 2 * 3 + 3 * 4);
  assert.equal(q5('2.735').rättSvar, (3 * 4 * 5) / 3);
  assert.equal(q5('2.736').rättSvar, (4 ** 3 - 1) / 3);
  let T = 1;
  for (let n = 1; n < 5; n++) T = 2 * T + 1;
  assert.equal(q5('2.737').rättSvar, T);
  for (let k = 1; k < 8; k++) assert.equal(6 ** (k + 1) - 1 - 6 * (6 ** k - 1), q5('2.738').rättSvar);
  assert.match(q5('2.739').alternativ.find((a) => a.ratt).txt, /^Nej, basfallet/);
  for (const id of ['2.733', '2.734', '2.739']) for (const a of q5(id).alternativ) assert.ok(a.kommentar, `${id} ${a.txt}`);
});

test('Fy2 langdkontraktion: 6.350–6.357, svaren stämmer med båda värdena på c', () => {
  const FY2 = bank('uppgifter2.js', 'BANK2');
  const qf = (id) => FY2.find((x) => x.id === id);
  const kv = (v) => Math.sqrt(1 - v * v);
  for (let n = 350; n <= 357; n++) {
    const q = qf(`6.${n}`);
    assert.equal(q.omr, 'langdkontraktion', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.equal(q.svarVardesiffror, 2, q.id);
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    // Inga naturkonstanter i frågan (c slås upp i formelsamlingen).
    assert.ok(!/10\^8|10\^\{8\}|2,998|3,00\s*·/.test(q.t), `${q.id} konstant i texten`);
  }
  const ok = (id, varde) => assert.ok(Math.abs(qf(id).rättSvar - varde) <= qf(id).tolerans, `${id}: ${varde}`);
  ok('6.350', 20);
  ok('6.351', 60 * kv(0.6));
  ok('6.352', 1e5 / 1e7);
  ok('6.353', 10 * 10 * kv(0.6));
  ok('6.354', 3.0 / kv(0.99));
  ok('6.355', kv(0.99));
  ok('6.356', (160 / kv(0.6)) * kv(0.8));
  for (const c of [2.998e8, 3.0e8]) ok('6.357', ((2000 * kv(0.6)) / (0.6 * c)) * 1e6);
});

test('Ma4 trig_ekv_formler: 1.718–1.725 och svaren stämmer', () => {
  const s = (v) => Math.sin(rad(v)), c = (v) => Math.cos(rad(v));
  for (let n = 718; n <= 725; n++) {
    const q = q2(`1.${n}`);
    assert.equal(q.omr, 'trig_ekv_formler', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
  }
  for (const t of q2('1.718').rättSvar) near(2 * t * t - 5 * t + 2, 0, 1e-12, `t=${t}`);
  assert.equal(q2('1.718').geogebra, true);
  assert.match(q2('1.718').s, /<svg/, 'grafisk lösning i facit');
  assert.equal(q2('1.719').rättSvar, rotter(s, 0.5, 0, 360));
  for (let x = 0; x < 360; x += 7) near(2 * c(x) ** 2 + s(x) - 1, -(2 * s(x) ** 2 - s(x) - 1), 1e-12, '1.720');
  assert.match(q2('1.720').alternativ.find((a) => a.ratt).txt, /2\\sin\^2x-\\sin x-1=0/);
  assert.deepEqual(sorterad(q2('1.721').rättSvar), [60, 120]);
  for (const v of q2('1.721').rättSvar) near(c(v) ** 2, 0.25, 1e-12, '1.721');
  assert.deepEqual(sorterad(q2('1.722').rättSvar), [0, 60, 180, 300]);
  for (const x of q2('1.722').rättSvar) near(s(x) * (2 * c(x) - 1), 0, 1e-12, '1.722');
  assert.match(q2('1.723').alternativ.find((a) => a.ratt).txt, /\\sin x\\,\(2\\cos x-1\)/);
  near(s(2 * q2('1.724').rättSvar), 2 * s(q2('1.724').rättSvar) ** 2, 1e-12, '1.724');
  assert.equal(q2('1.725').rättSvar, 4);
});

test('Fy2 relativistisk_energi: 6.358–6.365, svaren godtas med vanliga tabellvärden', () => {
  const FY2 = bank('uppgifter2.js', 'BANK2');
  const qf = (id) => FY2.find((x) => x.id === id);
  const g = (b) => 1 / Math.sqrt(1 - b * b);
  for (let n = 358; n <= 365; n++) {
    const q = qf(`6.${n}`);
    assert.equal(q.omr, 'relativistisk_energi', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    assert.ok(!/2,998|3,00\s*·\s*10|1,602|938,3|0,511/.test(q.t), `${q.id} konstant i texten`);
  }
  // Kunskapsgymmet rättar fysik med svarVardesiffror genom att avrunda facit till elevens antal värdesiffror.
  // Ett svar räknat med vilket tabellvärde som helst ska därför avrundas till samma tal som facit.
  const tva = (x) => Number(x.toPrecision(2));
  const ok = (id, v) => assert.equal(tva(qf(id).rättSvar), v, `${id}: ${v} mot ${qf(id).rättSvar}`);
  for (const c of [2.998e8, 3.0e8]) {
    ok('6.358', tva(3.6e4 / c ** 2));
    ok('6.359', tva(3.8e26 / c ** 2));
    ok('6.360', tva((3.13e-29 * c ** 2) / 1.602e-19 / 1e6));
  }
  for (const e0 of [938.3, 938]) {
    ok('6.361', tva(Math.sqrt(1 - (e0 / 1876) ** 2)));
    ok('6.362', tva(1500 - e0));
  }
  ok('6.363', tva((g(0.9) - 1) / (0.5 * 0.81)));
  assert.equal(Math.round((g(0.8) / g(0.4)) * 10) / 10, 1.5);
  assert.match(qf('6.364').alternativ.find((a) => a.ratt).txt, /1,5 gånger/);
  ok('6.365', 2);
});

const FY1 = require('./grundenheter.js')(bank('uppgifter.js', 'BANK'), 'fy1');
const qn = (id) => FY1.find((x) => x.id === id);
const FY2V = require('./grundenheter.js')(bank('uppgifter2.js', 'BANK2'), 'fy2');

test('Fy1 newton1: 4.1150–4.1159 räknas om från kraftjämvikten med g = 9,82 och tål g = 9,81', () => {
  for (let n = 1150; n <= 1159; n++) {
    const q = qn(`4.${n}`);
    assert.equal(q.omr, 'newton1', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    assert.ok(!/9,8/.test(q.t), `${q.id}: g ska inte stå i texten`);
  }
  const tva = (x) => Number(x.toPrecision(2));
  for (const g of [9.82, 9.81]) {
    const ok = (id, v) => assert.equal(tva(qn(id).rättSvar), tva(v), `${id} med g = ${g}`);
    ok('4.1150', 1250 - 1180);
    ok('4.1152', 1.2 * g);
    ok('4.1153', 48 - 30);
    ok('4.1154', (28 * g) / 2);
    ok('4.1155', 2 * 62 * g);
    ok('4.1156', Math.sqrt(36 ** 2 + 15 ** 2));
    ok('4.1157', 0.05e-3 * g * 1e3);
  }
  assert.equal(qn('4.1153').svarEnhet, 'kN');
  assert.equal(qn('4.1157').svarEnhet, 'mN');
  const ratt = (id) => qn(id).alternativ.find((a) => a.ratt).txt;
  assert.match(ratt('4.1151'), /Lika stor/);
  assert.match(ratt('4.1158'), /^Tyngdkraft och normalkraft\.$/);
  assert.match(ratt('4.1159'), /^Nej/);
  for (const id of ['4.1151', '4.1158', '4.1159']) {
    assert.equal(qn(id).rättSvar, ratt(id), id);
    for (const a of qn(id).alternativ.filter((x) => !x.ratt)) assert.ok(a.kommentar || a.forklaring || a.fel, `${id}: kommentar saknas`);
  }
});

test('Fy2 vaxelstrom: 3.603–3.612 räknas om, och antal rättas exakt utan värdesiffror', () => {
  const qf = (id) => FY2V.find((x) => x.id === id);
  for (let n = 603; n <= 612; n++) {
    const q = qf(`3.${n}`);
    assert.equal(q.omr, 'vaxelstrom', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
  }
  const tva = (x) => Number(x.toPrecision(2));
  const ok = (id, v) => assert.equal(tva(qf(id).rättSvar), tva(v), id);
  ok('3.603', 1 / 4.0e-3);
  ok('3.604', 15 / Math.SQRT2);
  ok('3.605', (1600 / 230) * Math.SQRT2);
  ok('3.607', 325 * Math.sin(100 * Math.PI * 2.5e-3));
  ok('3.609', (230 * 4.0) / 20);
  ok('3.612', 2 * 60);
  for (const [id, v] of [['3.608', 2300 * 5 / 230], ['3.611', 2 * 50]]) {
    assert.equal(qf(id).rättSvar, v, id);
    assert.equal(qf(id).tolerans, 0, id);
    assert.equal(qf(id).svarVardesiffror, undefined, `${id}: antal ska rättas exakt`);
  }
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  assert.match(ratt('3.606'), /170\\sin\(120\\pi t\)/);
  assert.equal(Math.round(Math.SQRT2 * 120), 170);
  assert.equal(ratt('3.610'), 'Båda fördubblas.');
});

test('Fy2 vagrorelser: 2.628–2.637 räknas om från vågekvationen, s = vt och superpositionen', () => {
  const qf = (id) => FY2V.find((x) => x.id === id);
  for (let n = 628; n <= 637; n++) {
    const q = qf(`2.${n}`);
    assert.equal(q.omr, 'vagrorelser', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    assert.ok(!/[Ll]odrät|[Vv]ågrät/.test(q.t), q.id);
  }
  const ok = (id, v, enhet) => { near(qf(id).rättSvar, v, 1e-9, id); assert.equal(qf(id).svarEnhet, enhet, id); };
  // Rutnätet i 2.630: pulserna går en ruta per sekund; efter 3 s täcker båda rutorna 3–5, där P (ruta 4) ligger.
  const vanster = (x, t) => (x >= 0 + t && x <= 2 + t ? 3.0 : 0);
  const hoger = (x, t) => (x >= 6 - t && x <= 8 - t ? -1.0 : 0);
  ok('2.630', vanster(4, 3) + hoger(4, 3), 'cm');
  ok('2.631', (0.6 * 5.0) / 2, 'm');
  ok('2.633', (0.25 / (0.40 / 0.080)) * 100, 'cm');
  ok('2.635', 30 / 2, 'cm');
  ok('2.636', 120 / 6.0, 'm/s');
  ok('2.637', 3.0 * 0.25, 'm/s');
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('2.628'), 'Linan är helt rak.');
  assert.match(ratt('2.629'), /^Som före mötet, och de fortsätter/);
  assert.match(ratt('2.632'), /Frekvensen är densamma och våglängden blir kortare/);
  assert.match(ratt('2.634'), /^Ljudets våglängd är mycket längre än ljusets/);
});

test('Ma4 areor_mellan_kurvor: 4.649–4.656 räknas om med numerisk integration', () => {
  const MATO2A = bank('uppgiftermato2.js', 'BANKMATO2');
  const qa = (id) => MATO2A.find((x) => x.id === id);
  const integ = (f, a, b, n = 20000) => { let s = 0; const h = (b - a) / n; for (let i = 0; i < n; i++) s += f(a + (i + 0.5) * h); return s * h; };
  const tal = (v) => (typeof v === 'string' && v.includes('/') ? v.split('/').reduce((p, q) => Number(p) / Number(q)) : Number(v));
  for (let n = 649; n <= 656; n++) {
    const q = qa(`4.${n}`);
    assert.equal(q.omr, 'areor_mellan_kurvor', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
  }
  const ok = (id, v, t = 1e-4) => near(tal(qa(id).rättSvar), v, t, id);
  ok('4.650', integ((x) => x * x + 2 - 1, 0, 3));
  ok('4.651', integ((x) => 6 - x - x, 0, 3));
  ok('4.652', integ((t) => 10 - 2 * t, 0, 5));
  ok('4.653', integ((t) => 8 - 2 * t, 0, 4));
  ok('4.654', integ((x) => Math.sqrt(x) - x / 2, 0, 4));
  ok('4.655', integ((x) => 4 * x - x ** 3, 0, 2));
  ok('4.656', integ((x) => 20 - 0.05 * x * x, -20, 20), 0.01);
  assert.equal(qa('4.653').svarEnhet, 'liter');
  // 4.649: rätt alternativ har gränserna −1 och 2 och linjen överst.
  near(integ((x) => x + 2 - x * x, -1, 2), 4.5, 1e-6, '4.649');
  assert.match(qa('4.649').alternativ.find((a) => a.ratt).txt, /\\int_\{-1\}\^\{2\}\\big\(x\+2-x\^2\\big\)/);
});

test('Fy2 atomstruktur: 4.549–4.558 ger samma två värdesiffror med vanliga tabellvärden', () => {
  const qf = (id) => FY2V.find((x) => x.id === id);
  for (let n = 549; n <= 558; n++) {
    const q = qf(`4.${n}`);
    assert.equal(q.omr, 'atomstruktur', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    assert.ok(!/6,626|2,998|3,00\s*·\s*10|1,602/.test(q.t), `${q.id}: konstant i texten`);
  }
  const tva = (x) => Number(Number(x).toPrecision(2));
  const ok = (id, v) => assert.equal(tva(qf(id).rättSvar), tva(v), id);
  for (const h of [6.626e-34, 6.63e-34]) for (const c of [2.998e8, 3.0e8]) for (const e of [1.602e-19, 1.60e-19]) {
    ok('4.549', ((h * c) / (2.10 * e)) * 1e9);
    ok('4.554', (h * c) / 405e-9 / e);
    ok('4.557', (h * c) / 640e-9);
  }
  ok('4.551', -1.51 - -13.6);
  ok('4.556', 4.9 - 2.3);
  ok('4.558', 11.0 - (-3.4 - -13.6));
  assert.equal(qf('4.550').rättSvar, 6);
  assert.equal(qf('4.550').svarVardesiffror, undefined);
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  assert.match(ratt('4.552'), /5,0 eV/);
  assert.match(ratt('4.553'), /mörka linjer/);
  assert.match(ratt('4.555'), /^Ultraviolett/);
  assert.ok((6.626e-34 * 2.998e8) / (10.2 * 1.602e-19) < 400e-9);
});

test('Fy2 pendlar: 2.638–2.645 räknas om med T = 2π√(L/g) och tål g = 9,81', () => {
  const qf = (id) => FY2V.find((x) => x.id === id);
  for (let n = 638; n <= 645; n++) {
    const q = qf(`2.${n}`);
    assert.equal(q.omr, 'pendlar', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    assert.ok(!/9,8/.test(q.t), `${q.id}: g ska inte stå i texten`);
  }
  const tva = (x) => Number(Number(x).toPrecision(2));
  const ok = (id, v) => assert.equal(tva(qf(id).rättSvar), tva(v), id);
  for (const g of [9.82, 9.81]) {
    const T = (L) => 2 * Math.PI * Math.sqrt(L / g);
    const L = (t) => (g * t * t) / (4 * Math.PI ** 2);
    ok('2.638', T(2.4));
    ok('2.639', L(1.2));
    ok('2.640', L(2 * 0.75));
    ok('2.641', 3.0 ** 2 / (2 * g));
    ok('2.643', T(12) / 2);
  }
  ok('2.644', (100 * (12 - 10)) / 12);
  assert.equal(qf('2.645').rättSvar, 10 * Math.sqrt(1.0 / 0.25));
  assert.equal(qf('2.645').svarVardesiffror, undefined);
  assert.equal(qf('2.642').alternativ.find((a) => a.ratt).txt, 'Den blir kortare.');
});

test('Fy2 elektriska fält: 3.613–3.622 utan kondensatorer, räknas om och tål avrundade konstanter', () => {
  const qf = (id) => FY2V.find((x) => x.id === id);
  for (let n = 613; n <= 622; n++) {
    const q = qf(`3.${n}`);
    assert.equal(q.omr, 'elektriska_falt', q.id);
    assert.equal(q.familj, 'Elektrisk kraft och fältstyrka', q.id);
    assert.notEqual(q.spel, false, q.id);
    assert.doesNotMatch(q.t + q.s, /kondensator|kapacitans/i, `${q.id}: kondensatorer är pausade i Kunskapsgymmet`);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    assert.doesNotMatch(q.t, /10\^\{-19\}|10\^\{-31\}|8\{,\}99/, `${q.id}: konstanter ska inte stå i texten`);
  }
  const tva = (x) => Number(Number(x).toPrecision(2));
  const ok = (id, v) => assert.equal(tva(qf(id).rättSvar), tva(v), id);
  ok('3.613', 150 * 1.8);
  ok('3.614', 2.0e-15 * (40e3 / 0.1));
  ok('3.618', (0.36 * 2) / 2 ** 2);
  ok('3.622', 4.0e-6 * 2.0e3 * 0.03);
  for (const e of [1.602e-19, 1.6e-19]) {
    ok('3.616', (8.99e9 * e * e) / 5.3e-11 ** 2);
    ok('3.619', 2 * e * 4.0e3);
    for (const m of [9.109e-31, 9.11e-31]) {
      ok('3.615', Math.sqrt((2 * e * 500) / m));
      ok('3.620', (m * 1.0e15) / e);
    }
  }
  assert.equal(qf('3.617').alternativ.find((a) => a.ratt).txt, 'Uppåt, mot den positiva plattan.');
  assert.equal(qf('3.621').alternativ.find((a) => a.ratt).txt, 'Punkten A');
});

test('Ma4 grafiska_metoder: 4.662–4.669 räknas om med areor och numerisk integration', () => {
  const integ = (f, a, b, n = 20000) => {
    const h = (b - a) / n;
    let s = 0;
    for (let i = 0; i < n; i++) s += f(a + (i + 0.5) * h);
    return s * h;
  };
  for (let n = 662; n <= 669; n++) {
    const q = q2(`4.${n}`);
    assert.equal(q.omr, 'grafiska_metoder', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
  }
  near(q2('4.662').rättSvar, integ((t) => (t <= 4 ? 30 : 30 - 5 * (t - 4)), 0, 10), 1e-6, '4.662');
  near(q2('4.663').rättSvar, 5 - 2, 0, '4.663');
  const sol = [0.4, 1.6, 3.0, 4.2, 5.0, 5.4];
  near(q2('4.664').rättSvar, sol.slice(1).reduce((s, p, i) => s + (sol[i] + p) / 2, 0), 1e-9, '4.664');
  assert.equal(q2('4.665').alternativ.find((a) => a.ratt).txt, 'Den blir för stor.');
  near(integ((x) => x, 0, q2('4.666').rättSvar), 12.5, 1e-9, '4.666');
  near(q2('4.667').rättSvar, 12 - 5, 0, '4.667');
  near(q2('4.669').rättSvar, integ((x) => Math.abs(2 - x), 0, 5), 1e-6, '4.669');
  const pts = [[0, 0], [2, 2], [8, 2], [10, 0], [11, 0], [12, -1.5], [15, -1.5], [16, 0]];
  const v = (t) => {
    for (let i = 1; i < pts.length; i++) {
      const [a, va] = pts[i - 1];
      const [b, vb] = pts[i];
      if (t <= b) return va + ((vb - va) * (t - a)) / (b - a);
    }
    return 0;
  };
  near(q2('4.668').rättSvar, integ(v, 0, 16, 64000), 1e-3, '4.668');
});

test('Ma4 avlasa_rita: 4.670–4.677 räknas om med avstånd i komplexa talplanet', () => {
  const abs = (a, b) => Math.hypot(a, b);
  for (let n = 670; n <= 677; n++) {
    const q = q2(`4.${n}`);
    assert.equal(q.omr, 'avlasa_rita', q.id);
    assert.equal(q.kap, 5, q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
  }
  const ratt = (id) => q2(id).alternativ.find((a) => a.ratt).txt;
  assert.match(ratt('4.670'), /\|z\|\\le4/);
  near(q2('4.671').rättSvar, abs(7 - 1, 10 - 2), 1e-12, '4.671');
  assert.ok(abs(1 - -1, 4 - 2) < 3);
  assert.match(ratt('4.672'), /^Ja, avståndet är ungefär 2,8 km/);
  near(q2('4.673').rättSvar, (2 + 6) / 2, 0, '4.673');
  near(q2('4.674').rättSvar, abs(3, -4), 1e-12, '4.674');
  assert.match(ratt('4.675'), /1\\le\|z-2i\|\\le3/);
  assert.deepEqual(sorterad(q2('4.676').rättSvar), [-4, 4]);
  for (const b of q2('4.676').rättSvar) near(abs(-3, b), 5, 1e-12, '4.676');
  assert.match(ratt('4.677'), /\|z\+1-3i\|=2/);
});

test('Ma3c derivatans_definition: 2.1292–2.1299 räknas om med differenskvoter och är nivå 1–2', () => {
  const kvot = (f, a, h) => (f(a + h) - f(a)) / h;
  for (let n = 1292; n <= 1299; n++) {
    const q = q1(`2.${n}`);
    assert.equal(q.omr, 'derivatans_definition', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
  }
  near(q1('2.1292').rättSvar, kvot((t) => 12 - 0.5 * t, 4, 1e-6), 1e-6, '2.1292');
  near(q1('2.1293').rättSvar, kvot((s) => s * s, 7, 1e-7), 1e-5, '2.1293');
  near(q1('2.1294').rättSvar, kvot((x) => x * x, -1, 4), 1e-12, '2.1294');
  near(q1('2.1295').rättSvar, kvot((x) => x ** 3, 2, 1e-7), 1e-5, '2.1295');
  near(q1('2.1296').rättSvar, kvot((t) => 4 * t * t, 3, 1e-7), 1e-5, '2.1296');
  near(q1('2.1298').rättSvar, kvot((t) => 5 * t * t, 2, 0.1), 1e-9, '2.1298');
  const ratt = (id) => q1(id).alternativ.find((a) => a.ratt).txt;
  assert.match(ratt('2.1297'), /\(-1\+h\)\^2-1\}\{h\}/);
  assert.match(ratt('2.1299'), /^Hela/);
});

test('Ma3c trig_ekvationer: 4.619–4.626 löser rätt ekvationer i grader', () => {
  const sin = (v) => Math.sin(rad(v));
  const cos = (v) => Math.cos(rad(v));
  for (let n = 619; n <= 626; n++) {
    const q = q1(`4.${n}`);
    assert.equal(q.omr, 'trig_ekvationer', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
  }
  near(sin(q1('4.619').rättSvar), 0.8, 5e-4, '4.619');
  near(q1('4.619').rättSvar, 180 - 53.1, 1e-9, '4.619');
  near(cos(q1('4.620').rättSvar), 0.3, 1e-3, '4.620');
  assert.equal(q1('4.621').rättSvar, [30, 150, 390, 510].filter((v) => v < 720 && Math.abs(sin(v) - 0.5) < 1e-9).length);
  for (const v of q1('4.622').rättSvar) near(35 - 30 * cos(v), 35, 1e-9, '4.622');
  for (const v of q1('4.623').rättSvar) near(sin(v), -0.6, 5e-4, '4.623');
  assert.deepEqual(sorterad(q1('4.624').rättSvar), [225, 315]);
  for (const v of q1('4.624').rättSvar) near(2 * sin(v), -Math.SQRT2, 1e-9, '4.624');
  assert.equal(q1('4.625').alternativ.find((a) => a.ratt).txt, 'I andra och tredje kvadranten');
  near(sin(q1('4.626').rättSvar), 0.5, 1e-9, '4.626');
  assert.ok(q1('4.626').rättSvar >= 90 && q1('4.626').rättSvar <= 270);
});

test('Fy2 cirkel: 1.138–1.145 räknas om med v = 2πr/T, a = v²/r och F = mv²/r', () => {
  const qf = (id) => FY2V.find((x) => x.id === id);
  for (let n = 138; n <= 145; n++) {
    const q = qf(`1.${n}`);
    assert.equal(q.omr, 'cirkel', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    assert.doesNotMatch(q.t, /9,8|[Vv]ågrät|[Ll]odrät/, q.id);
  }
  const tva = (x) => Number(Number(x).toPrecision(2));
  const ok = (id, v) => assert.equal(tva(qf(id).rättSvar), tva(v), id);
  ok('1.138', 2 * Math.PI * 0.25 * (1200 / 60));
  ok('1.139', (7.26 * 25 ** 2) / 1.8);
  const T = 27.3 * 24 * 3600;
  ok('1.140', (4 * Math.PI ** 2 * 3.84e8) / T ** 2);
  ok('1.141', (1200 * 8 ** 2) / 15);
  ok('1.142', ((2 * Math.PI * 0.12) / 3600) * 1000);
  ok('1.144', (210 * 12) / 8);
  ok('1.145', 4 * Math.PI ** 2 * 0.11 * 4 ** 2);
  assert.match(qf('1.143').alternativ.find((a) => a.ratt).txt, /^Pil A/);
  assert.match(qf('1.143').t, /medurs/);
});

test('Ma5 partiell_integration: 3.363–3.370 räknas om med numerisk integration och derivering', () => {
  const MATF1 = bank('uppgiftermatf1.js', 'BANKMATF1');
  const q5 = (id) => MATF1.find((x) => x.id === id);
  for (let n = 363; n <= 370; n++) {
    const q = q5(`3.${n}`);
    assert.equal(q.omr, 'partiell_integration', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
  }
  const integ = (f, a, b, n = 20000) => {
    const h = (b - a) / n;
    let s = 0;
    for (let i = 0; i < n; i++) s += f(a + (i + 0.5) * h);
    return s * h;
  };
  near(q5('3.366').rättSvar, integ((t) => 8 * t * Math.exp(-t), 0, 4), 1e-6, '3.366');
  near(q5('3.368').rättSvar, integ((t) => t * Math.sin(t), 0, Math.PI), 1e-6, '3.368');
  assert.equal(q5('3.369').rättSvar, 'e^2+1');
  near(Math.E ** 2 + 1, integ(Math.log, 1, Math.E ** 2), 1e-5, '3.369');
  assert.equal(q5('3.365').rättSvar, 'sin(x)');
  // (ax + b)e^x med a = 1, b = −1 ska ha derivatan x·e^x.
  const [a, b] = q5('3.370').rättSvar;
  for (const x of [0.3, 1.2, 2.5]) {
    const F = (t) => (a * t + b) * Math.exp(t);
    near((F(x + 1e-6) - F(x - 1e-6)) / 2e-6, x * Math.exp(x), 1e-5, '3.370');
  }
  assert.match(q5('3.367').alternativ.find((x) => x.ratt).txt, /dfrac x2\+\\dfrac14\\right\)e\^\{-2x\}/);
  assert.match(q5('3.363').alternativ.find((x) => x.ratt).txt, /u=x\\\)/);
  assert.match(q5('3.364').alternativ.find((x) => x.ratt).txt, /u=\\ln x/);
});

test('Ma4 andragradsekv_komplexa: 4.678–4.685 löser rätt ekvationer med komplexa rötter', () => {
  for (let n = 678; n <= 685; n++) {
    const q = q2(`4.${n}`);
    assert.equal(q.omr, 'andragradsekv_komplexa', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    assert.equal(q.miniräknare, false, q.id);
  }
  // pq-formeln: (p/2)² − q < 0 ger rötterna −p/2 ± i·√(q − (p/2)²).
  const rotter = (p, q) => [-p / 2, Math.sqrt(q - (p / 2) ** 2)];
  assert.equal(q2('4.678').alternativ.find((a) => a.ratt).txt, '\\(z^2+2z+5=0\\)');
  assert.equal(q2('4.679').rättSvar, '7*i');
  assert.match(q2('4.680').alternativ.find((a) => a.ratt).txt, /^Ja/);
  assert.deepEqual(sorterad(q2('4.681').rättSvar), ['3+4*i', '3-4*i']);
  assert.equal(q2('4.682').rättSvar, -rotter(-2, 17)[1]);
  assert.deepEqual(rotter(6, 13), [-3, 2]);
  assert.match(q2('4.683').alternativ.find((a) => a.ratt).kommentar, /-3\\pm2i/);
  assert.deepEqual(rotter(2, 10), [-1, 3]);
  assert.equal(q2('4.684').alternativ.find((a) => a.ratt).txt, 'A och C');
  assert.equal(rotter(2, q2('4.685').rättSvar)[1], 5);
});

test('Ma4 integraler_areor: 3.546–3.553 räknas om med numerisk integration', () => {
  for (let n = 546; n <= 553; n++) {
    const q = q2(`3.${n}`);
    assert.equal(q.omr, 'integraler_areor', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
  }
  const integ = (f, a, b, n = 20000) => {
    const h = (b - a) / n;
    let s = 0;
    for (let i = 0; i < n; i++) s += f(a + (i + 0.5) * h);
    return s * h;
  };
  assert.match(q2('3.546').alternativ.find((a) => a.ratt).txt, /int_1\^4 f\(x\)/);
  near(q2('3.547').rättSvar, integ((x) => x * x + 1, 0, 3), 1e-6, '3.547');
  near(q2('3.548').rättSvar, -integ((x) => (4 / 3) * (x - 1) * (x - 4), 1, 4), 1e-6, '3.548');
  const [i549, a549] = q2('3.549').rättSvar;
  near(i549, integ((x) => 6 - 2 * x, 0, 5), 1e-6, '3.549 integral');
  near(a549, integ((x) => Math.abs(6 - 2 * x), 0, 5), 1e-4, '3.549 area');
  near(q2('3.550').rättSvar, integ((x) => 0.5 * (6 * x - x * x), 0, 6), 1e-6, '3.550');
  near(integ((x) => 3 * x * x, 0, q2('3.551').rättSvar), 125, 1e-5, '3.551');
  assert.equal(q2('3.552').rättSvar, '2*ln(5)');
  near(2 * Math.log(5), integ((x) => 2 / x, 1, 5), 1e-6, '3.552');
  assert.equal(q2('3.553').rättSvar, 'pi+2');
  near(Math.PI + 2, integ((x) => Math.sin(x) + 1, 0, Math.PI), 1e-6, '3.553');
});

test('Ma4 sneda_asymptoter: 2.744–2.751 räknas om med polynomdivision', () => {
  for (let n = 744; n <= 751; n++) {
    const q = q2(`2.${n}`);
    assert.equal(q.omr, 'sneda_asymptoter', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
  }
  // Division med (x − a): kvot och rest med Hornerschemat.
  const div = (t, a) => {
    const k = [t[0]];
    for (const c of t.slice(1)) k.push(c + a * k[k.length - 1]);
    return [k.slice(0, -1), k[k.length - 1]];
  };
  assert.deepEqual([...q2('2.744').rättSvar], ['y=3x-2', 'x=-4']);
  assert.equal(q2('2.745').rättSvar, 'x=-5');
  assert.equal(q2('2.746').rättSvar, 'y=4x-3');
  assert.deepEqual(div([1, -5, 9], 2), [[1, -3], 3]);
  assert.equal(q2('2.747').rättSvar, 'y=x-3');
  assert.deepEqual(div([-2, 0, 3], -1), [[-2, 2], 1]);
  assert.equal(q2('2.748').rättSvar, 'y=-2x+2');
  assert.equal(q2('2.749').rättSvar, div([2, 3, 6], -1)[1]);
  assert.equal(q2('2.750').rättSvar, 'y=2x');
  assert.deepEqual(div([1, 0, 0, 1], 1), [[1, 1, 1], 2]);
  assert.match(q2('2.751').alternativ.find((a) => a.ratt).txt, /^Nej\. Grafen närmar sig en parabel/);
});

test('Fy2 tidsdilatation: 6.366–6.373 räknas om med Δt = Δt0/√(1 − v²/c²) och tål c = 3,00·10⁸', () => {
  const qf = (id) => FY2V.find((x) => x.id === id);
  for (let n = 366; n <= 373; n++) {
    const q = qf(`6.${n}`);
    assert.equal(q.omr, 'tidsdilatation', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    assert.doesNotMatch(q.t, /2,99|3,00\s*·|10\^8|10⁸/, q.id);
  }
  const g = (b) => 1 / Math.sqrt(1 - b * b);
  const ok = (id, v, t) => near(qf(id).rättSvar, v, t, id);
  ok('6.366', 4.0 * g(0.5), 0.01);
  assert.equal(qf('6.367').alternativ.find((a) => a.ratt).txt, '12 minuter');
  ok('6.368', 2.2 * 29.3, 0.01);
  ok('6.369', Math.sqrt(1 - (60 / 90) ** 2), 1e-6);
  const [jord, ombord] = qf('6.370').rättSvar;
  near(jord, 4.2 / 0.9, 1e-6, '6.370 jorden');
  near(ombord, (4.2 / 0.9) * Math.sqrt(1 - 0.81), 1e-6, '6.370 ombord');
  for (const c of [2.998e8, 3.0e8]) near(qf('6.371').rättSvar, 0.95 * c * 26e-9 * g(0.95), qf('6.371').tolerans, '6.371');
  ok('6.372', 60 * Math.sqrt(1 - 0.64), 1e-9);
  ok('6.373', 3600 * (g(0.1) - 1), 1e-6);
});

test('Ma5 riktningsfalt_euler: 4.678–4.685 räknas om med Eulers metod och lutningar', () => {
  const MATF1 = bank('uppgiftermatf1.js', 'BANKMATF1');
  const q5 = (id) => MATF1.find((x) => x.id === id);
  for (let n = 678; n <= 685; n++) {
    const q = q5(`4.${n}`);
    assert.equal(q.omr, 'riktningsfalt_euler', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
  }
  const euler = (f, x, y, h, n) => {
    for (let i = 0; i < n; i++) {
      y += h * f(x, y);
      x += h;
    }
    return y;
  };
  const lut = { A: [1, 2], B: [2, 1], C: [0, 1], D: [2, 3] };
  const noll = Object.keys(lut).filter((k) => lut[k][1] - 2 * lut[k][0] === 0);
  assert.deepEqual(noll, [q5('4.678').alternativ.find((a) => a.ratt).txt]);
  near(q5('4.679').rättSvar, -0.1 * (80 - 20), 1e-9, '4.679');
  near(q5('4.680').rättSvar, euler((t, p) => 0.02 * p, 0, 500, 1, 1), 1e-9, '4.680');
  near(q5('4.681').rättSvar, euler((t, v) => 20 - 0.1 * v, 0, 100, 2, 2), 1e-9, '4.681');
  assert.equal(q5('4.682').rättSvar, (3 - 1) / 0.25);
  assert.match(q5('4.683').alternativ.find((a) => a.ratt).txt, /^För liten/);
  assert.ok(euler((x, y) => y, 0, 1, 1, 1) < Math.E);
  near(q5('4.684').rättSvar, euler((x, y) => x + y, 1, 3, 0.2, 1), 1e-9, '4.684');
  near(q5('4.685').rättSvar, 10 / 0.2, 1e-9, '4.685');
});

test('Fy2 induktion: 3.623–3.630 räknas om med Φ = BA och |e| = NΔΦ/Δt', () => {
  const qf = (id) => FY2V.find((x) => x.id === id);
  for (let n = 623; n <= 630; n++) {
    const q = qf(`3.${n}`);
    assert.equal(q.omr, 'induktion', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    assert.doesNotMatch(q.t, /[Vv]ågrät|[Ll]odrät/, q.id);
  }
  const ok = (id, v) => near(qf(id).rättSvar, v, qf(id).tolerans, id);
  ok('3.623', 0.05 * Math.PI * 0.04 ** 2);
  ok('3.624', ((1 * 9.0e-3) / 0.3) * 1000);
  ok('3.625', (20 * 0.5 * 0.1 ** 2) / 0.4);
  ok('3.626', (10 * 0.4e-3 * 8.0e-4) / 2.5e-6);
  ok('3.627', ((400 * 2.5e-4) / 4.0) * 1000);
  assert.match(qf('3.628').alternativ.find((a) => a.ratt).txt, /^Magneten bromsas/);
  ok('3.629', (50 * 4.0e-4) / 0.1 / 2.0);
  ok('3.630', ((0.8 * 30e-4) / 0.25) * 1000);
  assert.equal(qf('3.624').svarEnhet, 'mV');
  assert.equal(qf('3.627').svarEnhet, 'ms');
});

test('Ma4 derivatan_sin_cos: 2.752–2.759 räknas om med derivatorna av sin och cos', () => {
  for (let n = 752; n <= 759; n++) {
    const q = q2(`2.${n}`);
    assert.equal(q.omr, 'derivatan_sin_cos', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
  }
  const P = Math.PI;
  const pkt = { A: P / 4, B: P / 2, C: (3 * P) / 4, D: (7 * P) / 4 };
  assert.deepEqual(Object.keys(pkt).filter((k) => Math.cos(pkt[k]) < -1e-9), [q2('2.752').alternativ.find((a) => a.ratt).txt]);
  near(q2('2.753').rättSvar, -3 * Math.sin(P / 2), 1e-12, '2.753');
  assert.equal(q2('2.754').alternativ.find((a) => a.ratt).txt, '\\(f(x)=\\sin x+\\cos x\\)');
  near(q2('2.755').rättSvar, 1.2 * 0.5 * Math.cos(0), 1e-12, '2.755');
  assert.equal(q2('2.756').rättSvar, 'y=-x+pi');
  assert.equal(q2('2.757').rättSvar, '-sqrt(3)');
  near(3 * Math.cos(P / 2) - 2 * Math.sin(P / 3), -Math.sqrt(3), 1e-12, '2.757');
  assert.deepEqual([...q2('2.758').rättSvar].sort(), ['5*pi/6', 'pi/6']);
  for (const x of [P / 6, (5 * P) / 6]) near(1 - 2 * Math.sin(x), 0, 1e-12, '2.758');
  near(q2('2.759').rättSvar, 3.6 * Math.sin(1), 1e-9, '2.759');
});

test('Ma3c numerisk_derivering: 2.1300–2.1307 räknas om med symmetrisk differenskvot', () => {
  for (let n = 1300; n <= 1307; n++) {
    const q = q1(`2.${n}`);
    assert.equal(q.omr, 'numerisk_derivering', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
  }
  near(q1('2.1300').rättSvar, (189 - 180) / (10.5 - 9.5), 1e-12, '2.1300');
  assert.equal(q1('2.1301').alternativ.find((a) => a.ratt).txt, '\\(\\dfrac{f(3{,}01)-f(2{,}99)}{0{,}02}\\)');
  near(q1('2.1302').rättSvar, (5 - 0) / (4.5 - 2.5), 1e-12, '2.1302');
  near(q1('2.1303').rättSvar, (2.1 ** 3 - 1.9 ** 3) / 0.2, 1e-9, '2.1303');
  near(q1('2.1304').rättSvar, 3 * Math.log(1.2) * 1.2 ** 4, 1e-9, '2.1304');
  near(q1('2.1305').rättSvar, (3.1 ** 2 - 2.9 ** 2) / 0.2, 1e-9, '2.1305');
  near(q1('2.1306').rättSvar, 50 * 0.82 ** 5 * Math.log(0.82), 1e-9, '2.1306'); /* 2026-12-17: inget e före talet_e (tools/mato1-kap2-forkunskaper-2026-12-17.py) */
  assert.ok(q1('2.1307').alternativ.find((a) => a.ratt).txt.includes('-0{,}75'));
  assert.equal(q1('2.1304').geogebra, true);
  assert.equal(q1('2.1306').geogebra, true);
});

test('Ma4 imaginara_tal: 4.686–4.696 talmängder, realdel/imaginärdel och potenser av i', () => {
  for (let n = 686; n <= 696; n++) {
    const q = q2(`4.${n}`);
    assert.equal(q.omr, 'imaginara_tal', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    assert.equal(q.miniräknare, false, q.id);
  }
  for (let n = 686; n <= 693; n++) assert.equal(q2(`4.${n}`).familj, 'Talmängder, realdel och imaginärdel');
  assert.equal(q2('4.686').alternativ.find((a) => a.ratt).txt, '\\(\\sqrt{20}\\)');
  assert.equal(q2('4.687').alternativ.find((a) => a.ratt).txt, 'Heltalen, Z');
  assert.equal(q2('4.688').rättSvar, '-2+5*i');
  assert.deepEqual([...q2('4.689').rättSvar].sort(), ['-6*i', '6*i']);
  assert.equal(q2('4.690').alternativ.find((a) => a.ratt).txt, '\\((2i)^2\\)');
  assert.equal(q2('4.691').rättSvar, 3);
  assert.deepEqual([...q2('4.692').rättSvar], [4, 2]);
  assert.equal(q2('4.694').rättSvar, '27*i'); // (−3i)³ = −27·i³ = 27i
  assert.equal(q2('4.695').alternativ.find((a) => a.ratt).txt, 'Punkten D'); // i^15 = i^3 = −i
  assert.equal(q2('4.696').rättSvar, 'i'); // i^(−3) = 1/(−i) = i
});

test('Ma5 repetition_derivator: 3.371–3.380 räknas om med deriveringsreglerna', () => {
  const MATF1 = bank('uppgiftermatf1.js', 'BANKMATF1');
  const q5 = (id) => MATF1.find((x) => x.id === id);
  for (let n = 371; n <= 380; n++) {
    const q = q5(`3.${n}`);
    assert.equal(q.omr, 'repetition_derivator', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
  }
  near(q5('3.371').rättSvar, -3.5 * Math.exp(-0.5), 1e-9, '3.371');
  near(q5('3.372').rättSvar, Math.log(Math.E) + 1, 1e-12, '3.372');
  assert.equal(q5('3.373').rättSvar, 'y=x/4+1');
  near(q5('3.374').rättSvar, (40 - 10) / 25, 1e-12, '3.374');
  assert.equal(q5('3.375').rättSvar, 4);
  assert.equal(q5('3.376').alternativ.find((a) => a.ratt).txt, '\\((1+2x)e^{2x}\\)');
  assert.equal(q5('3.377').rättSvar, -4 * 2);
  const V = (x) => -0.01 * x ** 3 + 0.6 * x ** 2 + 63 * x - 500;
  assert.equal(q5('3.378').rättSvar, 70);
  assert.ok(V(70) > V(69.9) && V(70) > V(70.1));
  const t = q5('3.379').rättSvar;
  near(Math.exp(0.5 * t), t + 3, 1e-9, '3.379');
  const h = (x) => 25 / (1 + 9 * Math.exp(-0.3 * x));
  near(q5('3.380').rättSvar, (h(5 + 1e-6) - h(5 - 1e-6)) / 2e-6, 1e-6, '3.380');
  for (const id of ['3.378', '3.379', '3.380']) assert.equal(q5(id).geogebra, true, id);
});

test('Ma4 eulers_formel: 4.697–4.704 räknas om med Eulers formel', () => {
  for (let n = 697; n <= 704; n++) {
    const q = q2(`4.${n}`);
    assert.equal(q.omr, 'eulers_formel', q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    assert.equal(q.miniräknare, false, q.id);
  }
  const P = Math.PI;
  const ex = (r, v) => [r * Math.cos(v), r * Math.sin(v)];
  assert.deepEqual([...q2('4.697').rättSvar], [2, '3*pi/4']);
  let [a, b] = ex(3, 5 * P / 6 - P / 3); // 6e^{i5π/6} / 2e^{iπ/3}
  near(a, 0, 1e-12, '4.698'); near(b, 3, 1e-12, '4.698');
  assert.equal(q2('4.698').rättSvar, '3*i');
  [a, b] = ex(4, P / 3);
  near(a, 2, 1e-12, '4.699'); near(b, 2 * Math.sqrt(3), 1e-12, '4.699');
  assert.equal(q2('4.699').rättSvar, '2+2*sqrt(3)*i');
  near(13 * P / 6 - 2 * P, P / 6, 1e-12, '4.700');
  assert.equal(q2('4.700').rättSvar, 'pi/6');
  assert.equal(q2('4.701').alternativ.find((x) => x.ratt).txt, '\\(e^{5i}\\)');
  assert.equal(q2('4.702').rättSvar, '-1+i');
  assert.equal(q2('4.703').rättSvar, 4);
  [a, b] = ex(10, P / 2 - (P * 20) / 30);
  near(a, 5 * Math.sqrt(3), 1e-12, '4.704'); near(b, -5, 1e-12, '4.704');
  assert.equal(q2('4.704').rättSvar, '5*sqrt(3)-5*i');
});

test('Ma5 verifiering: 4.686–4.695 prövas mot differentialekvationerna', () => {
  const MATF1 = bank('uppgiftermatf1.js', 'BANKMATF1');
  const q = (id) => MATF1.find((x) => x.id === id);
  for (let n = 686; n <= 695; n++) {
    const u = q(`4.${n}`);
    assert.equal(u.omr, 'verifiering', u.id);
    assert.equal(u.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(u.traningsniva), u.id);
  }
  const d = (f, x, h = 1e-5) => (f(x + h) - f(x - h)) / (2 * h);
  const d2 = (f, x, h = 1e-4) => (f(x + h) - 2 * f(x) + f(x - h)) / h ** 2;
  // 4.686: bara x = 2 bryter mot y' = 0,5y i tabellen
  const Y = [4, 6, 10, 14], D = [2, 3, 6, 7];
  assert.deepEqual([0, 1, 2, 3].filter((i) => D[i] !== 0.5 * Y[i]), [q('4.686').rättSvar]);
  // 4.687: y = e^{x²} löser y' = 2xy
  const e2 = (x) => Math.exp(x * x);
  for (const x of [0.3, 1.1]) near(d(e2, x), 2 * x * e2(x), 1e-5, '4.687');
  // 4.688: T' = k(T − 22) och T(0)
  const T = (t) => 22 + 68 * Math.exp(-0.04 * t);
  const [k, T0] = q('4.688').rättSvar;
  for (const t of [0, 12]) near(d(T, t), k * (T(t) - 22), 1e-8, '4.688');
  assert.equal(T0, T(0));
  assert.deepEqual([...q('4.688').svarEnhet], [null, '°C']);
  // 4.689: m x'' = −c x med m = 0,50 kg
  const x = (t) => 4 * Math.cos(5 * t);
  near(0.5 * d2(x, 0.3) / -x(0.3), q('4.689').rättSvar, 1e-3, '4.689');
  // 4.690: lutningen i (0, 1) ska vara 0 + 1 = 1, vilket bara kurva A har
  const A = (t) => 2 * Math.exp(t) - t - 1;
  near(d(A, 0), 1, 1e-8, '4.690');
  for (const t of [0.4, 1]) near(d(A, t), t + A(t), 1e-6, '4.690');
  assert.equal(q('4.690').alternativ.find((a) => a.ratt).txt, 'Kurva A');
  // 4.691–4.693
  near(q('4.691').rättSvar, 0.1 * 200 * (1 - 200 / 500), 1e-12, '4.691');
  assert.equal(q('4.692').rättSvar, 4 / 2 ** 3);
  const c = (t) => 8 * (1 - Math.exp(-0.5 * t));
  for (const t of [0, 2]) near(d(c, t), q('4.693').rättSvar - 0.5 * c(t), 1e-8, '4.693');
  // 4.694: y = sin 3x + 2 ger y'' + 9y = 18
  const s = (t) => Math.sin(3 * t) + 2;
  for (const t of [0.2, 1.3]) near(d2(s, t) + 9 * s(t), 18, 1e-3, '4.694');
  assert.ok(q('4.694').alternativ.find((a) => a.ratt).txt.startsWith('Ja'));
  // 4.695: tangentens lutning (6 − 3)/(4 − 2) = 1,5 = 0,5 · 3
  assert.equal((6 - 3) / (4 - 2), 0.5 * 3);
  assert.equal(q('4.695').alternativ.find((a) => a.ratt).txt, "\\(y'=0{,}5y\\)");
});

test('flerdelssvar med enhet har svarEnhet per fält (6.370, 3.1284; rättat 2026-12-05)', () => {
  const FY2 = bank('uppgifter2.js', 'BANK2');
  const MATO1 = bank('uppgiftermato1.js', 'BANKMATO1');
  assert.deepEqual([...FY2.find((x) => x.id === '6.370').svarEnhet], ['år', 'år']);
  assert.deepEqual([...MATO1.find((x) => x.id === '3.1284').svarEnhet], ['m/s', 'm/s']);
});

test('Ma4 olika_grafer: 2.760–2.769 räknas om', () => {
  const MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
  const q = (id) => MATO2.find((x) => x.id === id);
  for (let n = 760; n <= 769; n++) {
    const u = q(`2.${n}`);
    assert.equal(u.omr, 'olika_grafer', u.id);
    assert.equal(u.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(u.traningsniva), u.id);
  }
  const c = (t) => 20 * t * Math.exp(-0.5 * t);
  let best = 0;
  for (let i = 0; i <= 1000; i++) if (c(i / 100) > c(best)) best = i / 100;
  near(best, q('2.760').rättSvar, 1e-9, '2.760');
  const N = (t) => 800 / (1 + 7 * Math.exp(-0.4 * t));
  assert.deepEqual([...q('2.761').rättSvar], [N(0), 800]);
  const [antal, grans] = q('2.762').rättSvar;
  assert.equal(80 + 4000 / antal, 100);
  assert.equal(grans, 80);
  const f = (x) => 2 + 1 / (x + 1);
  assert.equal(f(0), 3);
  assert.equal(q('2.763').alternativ.find((a) => a.ratt).txt, '\\(f(x)=2+\\dfrac{1}{x+1}\\)');
  const [a, b] = q('2.764').rättSvar;
  near(a * Math.exp(2 * b), 12, 1e-9, '2.764');
  assert.equal(a, 3);
  near(q('2.765').rättSvar[1], Math.log(3), 1e-12, '2.765');
  assert.equal(q('2.765').rättSvar[0], -3);
  for (const x of q('2.766').rättSvar) assert.ok(Math.abs((x * x - 4) / (x - 1)) < 1e-12, String(x));
  assert.ok(q('2.767').alternativ.find((a2) => a2.ratt).txt.startsWith('\\(y=5e^{-0{,}2t}\\)'));
  const K = (v) => v / 10 + 250 / v;
  let vb = 30;
  for (let v = 30; v <= 90; v += 0.01) if (K(v) < K(vb)) vb = v;
  near(vb, q('2.768').rättSvar, 0.01, '2.768');
  const [x9, y9] = q('2.769').rättSvar;
  near(Math.log(x9), y9, 1e-3, '2.769');
});

test('Ma4 asinx_bcosx: 2.770–2.779 räknas om', () => {
  const MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
  const q = (id) => MATO2.find((x) => x.id === id);
  for (let n = 770; n <= 779; n++) {
    const u = q(`2.${n}`);
    assert.equal(u.omr, 'asinx_bcosx', u.id);
    assert.equal(u.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(u.traningsniva), u.id);
  }
  const s = (v) => Math.sin(rad(v));
  const c = (v) => Math.cos(rad(v));
  assert.equal(q('2.770').rättSvar, 2 * Math.hypot(12, -5));
  near(q('2.771').rättSvar, 90 - deg(Math.atan2(5, 12)), 0.05, '2.771');
  const [a, b] = q('2.772').rättSvar;
  near(a, 10 * c(36.87), 0.01, '2.772'); near(b, 10 * s(36.87), 0.01, '2.772');
  near(5 * s(53.1), 3 * 0 + 4 * 1, 0.01, '2.773');
  assert.equal(q('2.773').alternativ.find((x) => x.ratt).txt, '\\(5\\sin(x+53{,}1^\\circ)\\)');
  for (const x of q('2.774').rättSvar) near(Math.sqrt(3) * s(x) + c(x), 1, 1e-12, '2.774');
  assert.deepEqual([...q('2.775').rättSvar], [Math.hypot(3, 4), 360 / 2]);
  let m = Infinity;
  for (let i = 0; i < 3600; i++) m = Math.min(m, 1.2 + 0.3 * s(i / 10) - 0.4 * c(i / 10));
  near(m, q('2.776').rättSvar, 1e-4, '2.776');
  assert.deepEqual([...q('2.777').rättSvar], [22 + 4, 22 - 4]);
  near(2 * s(60 + q('2.778').rättSvar), 2, 1e-12, '2.778');
  near(s(15) + c(15), Math.sqrt(6) / 2, 1e-12, '2.779');
  assert.equal(q('2.779').rättSvar, 'sqrt(6)/2');
});

test('Språk och figurer i alla mängduppgifter (kontroll 2026-12-05)', () => {
  const banker = [['uppgifter.js', 'BANK'], ['uppgifter2.js', 'BANK2'], ['uppgiftermatf1.js', 'BANKMATF1'],
    ['uppgiftermato1.js', 'BANKMATO1'], ['uppgiftermato2.js', 'BANKMATO2']];
  let n = 0;
  for (const [fil, namn] of banker) {
    const B = bank(fil, namn);
    assert.ok(Array.isArray(B), fil);
    for (const q of B.filter((x) => x.tillagd === 'mängdträning 2026-12-04')) {
      n++;
      for (const f of ['En elev', 'digitalt verktyg', 'Svara ', 'Avrunda', 'decimal', 'värdesiffr', 'Sätt in']) {
        assert.ok(!q.t.includes(f), `${fil} ${q.id}: ”${f}” i uppgiftstexten`);
      }
      if (fil.startsWith('uppgifter.') || fil === 'uppgifter2.js') assert.ok(!/från vila/.test(q.t), `${q.id} från vila`);
      const enh = Array.isArray(q.svarEnhet) ? q.svarEnhet.some(Boolean) : Boolean(q.svarEnhet);
      // Kunskapsgymmet skriver redan ”Svara i <enhet>” vid svarsrutan.
      if (enh) assert.ok(!/Svara i|Ange temperaturen i/.test(q.kgInstruktion || ''), `${fil} ${q.id}: ${q.kgInstruktion}`);
      for (const k of ['t', 's', 'ledtrad']) {
        for (const m of (q[k] || '').matchAll(/\\\((.+?)\\\)|\\\[(.+?)\\\]/gs)) assert.ok(!/<[A-Za-z]/.test(m[0]), `${q.id} ${k} ${m[0]}`);
      }
    }
  }
  assert.ok(n >= 300, `mängduppgifter: ${n}`);
  const MATO1 = bank('uppgiftermato1.js', 'BANKMATO1');
  const MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
  const MATF1 = bank('uppgiftermatf1.js', 'BANKMATF1');
  const hit = (B, id) => B.find((x) => x.id === id && x.tillagd === 'mängdträning 2026-12-04');
  // Ny text efter språkkontrollen.
  assert.match(hit(MATF1, '3.379').t, /Använd GeoGebra\./);
  assert.equal(hit(MATF1, '3.379').kgInstruktion, 'Avrunda till två decimaler.');
  assert.ok(!('kgInstruktion' in hit(MATF1, '4.688')));
  assert.ok(!hit(MATO2, '2.773').t.includes('Sätt in'));
  // y-axeln ritas vid x = 0 när intervallet går över noll (gamla figurer hade den vid vänsterkanten).
  assert.match(hit(MATO1, '3.1285').t, /<text x="169\.2" y="166\.6"[^>]*>−2<\/text>/);
  assert.match(hit(MATO2, '1.718').s, /<text x="85\.6" y="161\.5"[^>]*>−1<\/text>/);
  // Etiketter som krockade (granska-svg): 20 på y-axeln togs bort, gången fick ”y = 20”.
  assert.match(hit(MATO2, '4.656').t, /gång y = 20/);
  assert.match(hit(MATF1, '2.732').s, /Svar:<\/strong> 10 nya handskakningar/);
});

test('Ma4 trig_identiteter: 1.726–1.735 räknas om', () => {
  const MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
  const q = (id) => MATO2.find((x) => x.id === id && x.tillagd === 'mängdträning 2026-12-04');
  for (let n = 726; n <= 735; n++) {
    const u = q(`1.${n}`);
    assert.ok(u, `1.${n}`);
    assert.equal(u.omr, 'trig_identiteter', u.id);
    assert.ok([1, 2].includes(u.traningsniva), u.id);
  }
  const s = (v) => Math.sin(rad(v));
  const c = (v) => Math.cos(rad(v));
  assert.equal(q('1.726').alternativ.find((x) => x.ratt).txt, '\\(1-\\sin^2x\\)');
  near(0.5 ** 2 + 0.8 ** 2, 0.89, 1e-12, '1.727');
  assert.match(q('1.727').alternativ.find((x) => x.ratt).txt, /^Nej/);
  assert.equal(q('1.728').rättSvar, '1/2');
  near(s(45) ** 2, c(45) ** 2, 1e-12, '1.728');
  const v = deg(Math.acos(7 / 25));
  near(2.5 * s(v), q('1.729').rättSvar, 1e-9, '1.729');
  near(c(180 - deg(Math.asin(0.28))), q('1.730').rättSvar, 1e-9, '1.730');
  assert.equal(q('1.731').rättSvar, 'sin(x)^2');
  assert.equal(q('1.732').rättSvar, 'sin(x)');
  for (const x of [10, 100, 200]) near((s(x) + c(x)) ** 2 + (s(x) - c(x)) ** 2, q('1.733').rättSvar, 1e-12, '1.733');
  near(6 / Math.tan(Math.asin(0.8)), q('1.734').rättSvar, 1e-9, '1.734');
  near(s(deg(Math.acos(-0.4))) ** 2, q('1.735').rättSvar, 1e-12, '1.735');
  assert.ok(!q('1.734').t.includes('vågrät'));
});

test('Ma4 polynomekv_hogre: 4.705–4.714 räknas om', () => {
  const MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
  const q = (id) => MATO2.find((x) => x.id === id && x.tillagd === 'mängdträning 2026-12-04');
  for (let n = 705; n <= 714; n++) {
    const u = q(`4.${n}`);
    assert.ok(u, `4.${n}`);
    assert.equal(u.omr, 'polynomekv_hogre', u.id);
    assert.equal(u.kap, 5, u.id);
    assert.ok([1, 2].includes(u.traningsniva), u.id);
  }
  // Komplexa tal som [re, im]; p(z) med Horners metod.
  const mul = ([a, b], [c, d]) => [a * c - b * d, a * d + b * c];
  const p = (k, z) => k.reduce((acc, c) => { const m = mul(acc, z); return [m[0] + c, m[1]]; }, [0, 0]);
  const noll = (k, z, m) => { const v = p(k, z); assert.ok(Math.hypot(v[0], v[1]) < 1e-9, `${m}: ${z}`); };
  for (const z of [[3, 0], [0, 3], [0, -3]]) noll([1, -3, 9, -27], z, '4.705');
  assert.deepEqual([...q('4.705').rättSvar], ['3', '3*i', '-3*i']);
  for (const z of [[1, 0], [0, 2], [0, -2]]) noll([1, -1, 4, -4], z, '4.706');
  for (const z of [[4, 0], [-1, Math.sqrt(7)], [-1, -Math.sqrt(7)]]) noll([1, -2, 0, -32], z, '4.707');
  assert.equal(q('4.708').rättSvar, 5 - 4);
  for (const z of [[1, 0], [-1, 0], [0, 2], [0, -2]]) noll([1, 0, 3, 0, -4], z, '4.709');
  assert.equal(q('4.710').alternativ.find((x) => x.ratt).txt, '\\(x^3-x^2+x-1\\)');
  for (const z of [[1, 0], [0, 1], [0, -1]]) noll([1, -1, 1, -1], z, '4.710');
  assert.deepEqual([...q('4.711').rättSvar], [2, 2]);
  let x = 1;
  for (let i = 0; i < 60; i++) x -= (x ** 3 + x ** 2 + x + 1 - 4.2) / (3 * x ** 2 + 2 * x + 1);
  near((x - 1) * 100, q('4.712').rättSvar, 0.05, '4.712');
  assert.equal(q('4.712').svarEnhet, '%');
  for (const z of [[0, 0], [1, 1], [1, -1]]) noll([1, -2, 2, 0], z, '4.713');
  assert.equal(p([1, -3, 4, -12], [2, 0])[0], -8);
  assert.match(q('4.714').alternativ.find((x) => x.ratt).txt, /^Nej/);
});

test('Ma4 grafer_derivator: 2.780–2.789 räknas om', () => {
  const MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
  const q = (id) => MATO2.find((x) => x.id === id && x.tillagd === 'mängdträning 2026-12-04');
  for (let n = 780; n <= 789; n++) {
    const u = q(`2.${n}`);
    assert.ok(u, `2.${n}`);
    assert.equal(u.omr, 'grafer_derivator', u.id);
    assert.equal(u.kap, 3, u.id);
    assert.ok([1, 2].includes(u.traningsniva), u.id);
  }
  const ratt = (id) => q(id).alternativ.find((x) => x.ratt).txt;
  assert.equal(ratt('2.780'), 'En minimipunkt');
  const h = (t) => t ** 3 - 12 * t + 20;
  let tmin = 0;
  for (let i = 0; i <= 400; i++) if (h(i / 100) < h(tmin)) tmin = i / 100;
  assert.deepEqual([...q('2.781').rättSvar], [tmin, h(tmin)]);
  // f(x) = x³ − 3x: f' = 3x² − 3 < 0 och f'' = 6x > 0 bara i C (x = 0,5).
  const ok = [['A', -1.5], ['B', -0.5], ['C', 0.5], ['D', 1.5]].filter(([, x]) => 3 * x * x - 3 < 0 && 6 * x > 0).map(([k]) => k);
  assert.deepEqual(ok, ['C']);
  assert.equal(ratt('2.782'), 'Punkten C');
  assert.deepEqual([...q('2.783').rättSvar], [1, 1 - 3 + 3 + 1]);
  let tmax = 0;
  const dN = (t) => -3 * t * t + 24 * t;
  for (let i = 0; i <= 800; i++) if (dN(i / 100) > dN(tmax)) tmax = i / 100;
  assert.equal(q('2.784').rättSvar, tmax);
  const fp = (x) => (x + 2) ** 2 * (x - 3);
  const extrem = [-2, 3].filter((x) => Math.sign(fp(x - 0.1)) !== Math.sign(fp(x + 0.1)));
  assert.deepEqual(extrem, [q('2.785').rättSvar]);
  assert.equal(ratt('2.786'), '\\(f(-1)\\)');
  let Vmax = 0;
  for (let i = 1; i < 600; i++) Vmax = Math.max(Vmax, (i / 100) * (12 - 2 * i / 100) ** 2);
  near(Vmax, q('2.787').rättSvar, 1e-9, '2.787');
  assert.equal(ratt('2.788'), 'En maximipunkt');
  const f = (x) => x ** 3 - 3 * x ** 2;
  let lo = Infinity; let hi = -Infinity;
  for (let i = 0; i <= 5000; i++) { const y = f(-1 + i / 1000); lo = Math.min(lo, y); hi = Math.max(hi, y); }
  near(hi, q('2.789').rättSvar[0], 1e-9, '2.789'); near(lo, q('2.789').rättSvar[1], 1e-9, '2.789');
});

test('Ma4 de_moivre: 4.715–4.724 räknas om', () => {
  const MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
  const q = (id) => MATO2.find((x) => x.id === id && x.tillagd === 'mängdträning 2026-12-04');
  for (let n = 715; n <= 724; n++) {
    const u = q(`4.${n}`);
    assert.ok(u, `4.${n}`);
    assert.equal(u.omr, 'de_moivre', u.id);
    assert.equal(u.kap, 5, u.id);
    assert.ok([1, 2].includes(u.traningsniva), u.id);
  }
  // de Moivre: (r(cos v + i sin v))^n med v i grader → [re, im]
  const pot = (r, v, n) => [r ** n * Math.cos(n * v * Math.PI / 180), r ** n * Math.sin(n * v * Math.PI / 180)];
  // rättSvar på formen a + b*i: uttrycket är linjärt i i, så a = f(0) och b = f(1) − f(0)
  const abi = (s) => { const f = new Function('i', 'sqrt', `return ${s};`); return [f(0, Math.sqrt), f(1, Math.sqrt) - f(0, Math.sqrt)]; };
  const lika = (a, b, id) => { near(a[0], b[0], 1e-9, id); near(a[1], b[1], 1e-9, id); };
  assert.deepEqual([...q('4.715').rättSvar], [3 ** 2, 2 * 25]);
  lika(abi(q('4.716').rättSvar), pot(Math.SQRT2, 180 / 8, 4), '4.716');
  lika([q('4.717').rättSvar, 0], pot(1, 90, 50), '4.717');
  const ratt = (id) => q(id).alternativ.find((x) => x.ratt).txt;
  const v718 = (5 * 50) % 360;
  assert.ok(v718 > 180 && v718 < 270);
  assert.equal(ratt('4.718'), 'Tredje kvadranten');
  assert.ok(ratt('4.719').startsWith('Hon har multiplicerat absolutbeloppet'));
  lika(abi(q('4.720').rättSvar), pot(2, 30, 4), '4.720');
  lika(abi(q('4.721').rättSvar), pot(Math.SQRT2, 45, 4), '4.721');
  lika(abi(q('4.722').rättSvar), pot(2, 20, 6), '4.722');
  const [r, v] = q('4.723').rättSvar;
  lika(pot(r, v, 3), pot(8, 120, 1), '4.723');
  assert.ok(v > 0 && v < 90);
  assert.equal(ratt('4.724'), 'De går runt origo och kommer allt närmare origo.');
});

test('Ma4 dubbla_vinkeln: 1.736–1.745 räknas om', () => {
  const MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
  const q = (id) => MATO2.find((x) => x.id === id && x.tillagd === 'mängdträning 2026-12-04');
  for (let n = 736; n <= 745; n++) {
    const u = q(`1.${n}`);
    assert.ok(u, `1.${n}`);
    assert.equal(u.omr, 'dubbla_vinkeln', u.id);
    assert.equal(u.kap, 1, u.id);
    assert.ok([1, 2].includes(u.traningsniva), u.id);
  }
  const rad = (g) => (g * Math.PI) / 180;
  const sin = (g) => Math.sin(rad(g));
  const cos = (g) => Math.cos(rad(g));
  const ratt = (id) => q(id).alternativ.find((x) => x.ratt).txt;
  assert.equal(ratt('1.736'), '\\(1-2\\sin^2x\\)');
  for (const x of [0, 17, 90, 200]) near(cos(2 * x), 1 - 2 * sin(x) ** 2, 1e-12, '1.736');
  assert.deepEqual([0, 90, 180, 360].filter((x) => Math.abs(sin(2 * x) - 2 * sin(x)) > 1e-9), [90]);
  assert.equal(ratt('1.737'), '\\(x=90^\\circ\\)');
  near(sin(80) / sin(40), 2 * cos(40), 1e-12, '1.738');
  assert.equal(ratt('1.738'), '\\(2\\cos40^\\circ\\)');
  const vR = Math.atan2(3, 4); // halva vinkeln i romben med diagonalerna 8 och 6
  near(Math.cos(2 * vR), Function(`return ${q('1.739').rättSvar}`)(), 1e-12, '1.739');
  const vP = Math.atan2(0.8, 0.6);
  near(q('1.740').rättSvar[0], Math.cos(2 * vP), 1e-12, '1.740');
  near(q('1.740').rättSvar[1], Math.sin(2 * vP), 1e-12, '1.740');
  let vBast = 1;
  for (let v = 1; v < 90; v++) if (20 * sin(v) * cos(v) > 20 * sin(vBast) * cos(vBast)) vBast = v;
  assert.deepEqual([...q('1.741').rättSvar], [vBast, 20 * sin(45) * cos(45)].map((x) => Math.round(x * 1e9) / 1e9));
  near(q('1.742').rättSvar, (4 * sin(15) * 2 * cos(15)) / 2, 1e-12, '1.742');
  assert.equal(ratt('1.743'), 'Graf C');
  near(1 - 2 * sin(90) ** 2, cos(180), 1e-12, '1.743');
  assert.equal(q('1.744').rättSvar, 2 * 0.2);
  for (const x of [0, 30, 111]) near((sin(x) - cos(x)) ** 2, 1 - sin(2 * x), 1e-12, '1.745');
  assert.equal(q('1.745').rättSvar, '1-sin(2x)');
});

test('Ma4 kort_om_derivator: 2.790–2.799 räknas om', () => {
  const MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
  const q = (id) => MATO2.find((x) => x.id === id && x.tillagd === 'mängdträning 2026-12-04');
  for (let n = 790; n <= 799; n++) {
    const u = q(`2.${n}`);
    assert.ok(u, `2.${n}`);
    assert.equal(u.omr, 'kort_om_derivator', u.id);
    assert.equal(u.kap, 3, u.id);
    assert.ok([1, 2].includes(u.traningsniva), u.id);
  }
  const d = (f, x, h = 1e-6) => (f(x + h) - f(x - h)) / (2 * h);
  const ratt = (id) => q(id).alternativ.filter((x) => x.ratt).map((x) => x.txt);
  near(q('2.790').rättSvar, d((x) => x ** 2 - 4 * x + 5, 3), 1e-6, '2.790');
  near(q('2.791').rättSvar, d((t) => 20 + 15 * t - 0.5 * t ** 2, 4), 1e-6, '2.791');
  assert.deepEqual([...ratt('2.792')], ['\\(f(x)=2x^3\\)', '\\(f(x)=2x^3+5\\)']);
  near(q('2.793').rättSvar, d((t) => 500 * Math.exp(0.2 * t), 0), 1e-5, '2.793');
  near(q('2.794').rättSvar, d((t) => 0.3 * Math.sin(2 * t), 0), 1e-6, '2.794');
  const [k, m] = q('2.795').rättSvar;
  near(k, d(Math.sqrt, 4), 1e-6, '2.795');
  near(k * 4 + m, Math.sqrt(4), 1e-12, '2.795');
  const f796 = (x) => (x ** 2 + 3) / x;
  for (const x of [0.5, 2, -3]) near(d(f796, x), 1 - 3 / x ** 2, 1e-5, '2.796');
  assert.equal(q('2.796').rättSvar, '1-3/x^2');
  assert.deepEqual([...q('2.797').rättSvar].sort((a, b) => a - b), [-2, 2].filter((x) => 3 * x * x === 12));
  assert.ok(ratt('2.798')[0].startsWith('Hon har glömt att multiplicera med 2'));
  near(q('2.799').rättSvar, d((x) => 4 * Math.cos(x), Math.PI / 2), 1e-6, '2.799');
});

test('Ma4 komplexa_vektorer: 4.725–4.734 räknas om', () => {
  const MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
  const q = (id) => MATO2.find((x) => x.id === id && x.tillagd === 'mängdträning 2026-12-04');
  for (let n = 725; n <= 734; n++) {
    const u = q(`4.${n}`);
    assert.ok(u, `4.${n}`);
    assert.equal(u.omr, 'komplexa_vektorer', u.id);
    assert.equal(u.kap, 5, u.id);
    assert.ok([1, 2].includes(u.traningsniva), u.id);
  }
  // komplexa tal som [re, im]
  const add = (...zs) => zs.reduce((s, z) => [s[0] + z[0], s[1] + z[1]], [0, 0]);
  const mul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];
  const abs = (z) => Math.hypot(z[0], z[1]);
  // rättSvar a + b*i är linjärt i i
  const abi = (s) => { const f = new Function('i', `return ${s.replace(/(\d)i/g, '$1*i')};`); return [f(0), f(1) - f(0)]; };
  const ratt = (id) => [...q(id).alternativ.filter((x) => x.ratt).map((x) => x.txt)];
  assert.ok(ratt('4.725')[0].includes('180'));
  assert.deepEqual(abi(q('4.726').rättSvar), mul([0, -1], [3, 1]));
  assert.deepEqual(abi(q('4.727').rättSvar), add([5, 2], [-2, 1]));
  const lika5 = [['\\(5i\\)', [0, 5]], ['\\(-4+3i\\)', [-4, 3]], ['\\(1+7i\\)', [1, 7]], ['\\(3+3i\\)', [3, 3]]]
    .filter(([, z]) => abs(z) === abs([3, 4])).map(([t]) => t);
  assert.deepEqual(ratt('4.728'), lika5);
  assert.deepEqual(abi(q('4.729').rättSvar), add([4, 1], [-1, -3]));
  assert.deepEqual(abi(q('4.730').rättSvar), [1, 2]);
  const z = [3, 1];
  assert.deepEqual(abi(q('4.731').rättSvar), add(z, mul([0, 1], z)));
  assert.deepEqual(abi(q('4.732').rättSvar), add([1, 1], [3, 2], [-1, 4], [-2, -3]));
  const svar733 = [...q('4.733').rättSvar].map(abi);
  for (const w of svar733) { assert.equal(w[0], 3); assert.equal(abs(w), 5); }
  assert.notDeepEqual(svar733[0], svar733[1]);
  assert.deepEqual(ratt('4.734'), ['\\(4+2i\\)']);
});

test('Ma4 additionsformler: 1.746–1.755 räknas om', () => {
  const MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
  const q = (id) => MATO2.find((x) => x.id === id && x.tillagd === 'mängdträning 2026-12-04');
  for (let n = 746; n <= 755; n++) {
    const u = q(`1.${n}`);
    assert.ok(u, `1.${n}`);
    assert.equal(u.omr, 'additionsformler', u.id);
    assert.equal(u.kap, 1, u.id);
    assert.ok([1, 2].includes(u.traningsniva), u.id);
  }
  const r = Math.PI / 180;
  const sin = (v) => Math.sin(v * r);
  const cos = (v) => Math.cos(v * r);
  const ev = (s, x = 0) => new Function('x', `const sqrt=Math.sqrt, sin=(v)=>Math.sin(v);return ${s};`)(x);
  const ratt = (id) => [...q(id).alternativ.filter((x) => x.ratt).map((x) => x.txt)];
  assert.deepEqual(ratt('1.746'), ['\\(\\sin x\\cos y+\\cos x\\sin y\\)']);
  // 1.747: u ur 3-4-5, v ur 8-15-17
  const u = Math.atan2(3, 4) / r;
  const v = Math.atan2(8, 15) / r;
  near(ev(q('1.747').rättSvar), sin(u + v), 1e-12, '1.747');
  // 1.748: arm (8, 6) vrids 45°
  const [x748, y748] = q('1.748').rättSvar.map((s) => ev(s));
  near(x748, 10 * cos(u + 45), 1e-12, '1.748 x');
  near(y748, 10 * sin(u + 45), 1e-12, '1.748 y');
  near(q('1.749').rättSvar, cos(50) * cos(10) - sin(50) * sin(10), 1e-12, '1.749');
  const a = Math.atan2(5, 12) / r;
  near(ev(q('1.750').rättSvar), cos(a - u), 1e-12, '1.750');
  assert.deepEqual(ratt('1.751'), ['\\(\\sin(x+60^\\circ)\\)']);
  near(sin(30 + 60), 1, 1e-12, '1.751 max i 30°');
  for (const x of [0.3, 1.2, 4]) near(ev(q('1.752').rättSvar, x), Math.sin(x + Math.PI / 4) + Math.sin(x - Math.PI / 4), 1e-12, '1.752');
  assert.deepEqual(ratt('1.753'), ['Det ska vara minus mellan termerna.']);
  assert.notEqual(cos(180), cos(90) * cos(90) + sin(90) * sin(90));
  const losn = []; for (let x = 0; x < 360; x++) if (Math.abs(sin(x) * cos(20) + cos(x) * sin(20) - 1) < 1e-12) losn.push(x);
  assert.deepEqual(losn, [q('1.754').rättSvar]);
  // 1.755: sin u = 0,6 och v = 90° − u
  near(q('1.755').rättSvar, cos(90 - Math.asin(0.6) / r), 1e-12, '1.755');
});

test('Ma4 derivata_problemlosning: 2.800–2.809 räknas om', () => {
  const MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
  const q = (id) => MATO2.find((x) => x.id === id && x.tillagd === 'mängdträning 2026-12-04');
  for (let n = 800; n <= 809; n++) {
    const u = q(`2.${n}`);
    assert.ok(u, `2.${n}`);
    assert.equal(u.omr, 'derivata_problemlosning', u.id);
    assert.equal(u.kap, 3, u.id);
    assert.ok([1, 2].includes(u.traningsniva), u.id);
  }
  const d = (f, x, h = 1e-6) => (f(x + h) - f(x - h)) / (2 * h);
  const argmax = (f, a, b, n = 100000) => { let bx = a; for (let i = 0; i <= n; i++) { const x = a + (b - a) * i / n; if (f(x) > f(bx)) bx = x; } return bx; };
  // 2.800: tangent till x³/4 i (2, 2)
  const k800 = d((x) => x ** 3 / 4, 2);
  near(k800, 3, 1e-6, '2.800');
  assert.equal(q('2.800').rättSvar, `y=${Math.round(k800)}*x-${Math.round(k800 * 2 - 2)}`);
  near(q('2.801').rättSvar, Math.atan(d((x) => 0.25 * x * x, 4)) * 180 / Math.PI, 0.05, '2.801');
  assert.deepEqual([...q('2.802').alternativ.filter((a) => a.ratt).map((a) => a.txt)], [`Linje B, som har lutningen ${Math.round(d(Math.log, 1))}`]);
  const [x803, y803] = q('2.803').rättSvar;
  near(d(Math.exp, Math.log(3)), 3, 1e-6, '2.803');
  assert.equal(x803, 'ln(3)');
  assert.equal(y803, 3);
  const Vp = [[10, 6], [20, 3], [30, 0], [40, -2], [50, -5]];
  const byte = Vp.filter(([, v], i) => v === 0 && Vp[i - 1][1] > 0 && Vp[i + 1][1] < 0).map(([x]) => x);
  assert.deepEqual(byte, [q('2.804').rättSvar]);
  near(argmax((p) => p * (120 - 2 * p), 0, 60), q('2.805').rättSvar, 1e-3, '2.805');
  near(argmax((v) => -(0.5 * v + 2450 / v), 30, 90), q('2.806').rättSvar, 1e-3, '2.806');
  near(argmax((x) => 300 * Math.log(x) - 6 * x, 1, 100), q('2.807').rättSvar, 1e-3, '2.807');
  const A808 = (x) => x * (8 - 4 * x / 3);
  near(A808(argmax(A808, 0, 6)), q('2.808').rättSvar, 1e-6, '2.808');
  const A809 = (v) => 0.5 * 5 * 8 * Math.sin(v * Math.PI / 180);
  const v809 = argmax(A809, 0, 180, 18000);
  assert.deepEqual([...q('2.809').rättSvar], [Math.round(v809), Math.round(A809(v809))]);
});

test('Ma4 trig_ekv_formler, andra omgången: 1.756–1.765 räknas om', () => {
  const MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
  const q = (id) => MATO2.find((x) => x.id === id && x.tillagd === 'mängdträning 2026-12-04');
  for (let n = 756; n <= 765; n++) {
    const u = q(`1.${n}`);
    assert.ok(u, `1.${n}`);
    assert.equal(u.omr, 'trig_ekv_formler', u.id);
    assert.equal(u.kap, 1, u.id);
    assert.ok([1, 2].includes(u.traningsniva), u.id);
  }
  const r = Math.PI / 180;
  const sin = (v) => Math.sin(v * r);
  const cos = (v) => Math.cos(v * r);
  const los = (f, xs = [...Array(360).keys()]) => xs.filter((x) => Math.abs(f(x)) < 1e-9);
  const svar = (id) => [...q(id).rättSvar].sort((a, b) => a - b);
  const ratt = (id) => [...q(id).alternativ.filter((a) => a.ratt).map((a) => a.txt)];
  assert.deepEqual(svar('1.756'), los((x) => (cos(x) - 0.5) * (cos(x) + 1)));
  assert.deepEqual(svar('1.757'), los((x) => sin(x) + 0.5));
  assert.deepEqual(svar('1.758'), los((x) => sin(x) ** 2 - 3 * cos(x) ** 2)); // tan²x = 3 ⇔ sin²x = 3cos²x
  assert.deepEqual(ratt('1.759'), ['\\(2\\sin^2x+\\sin x=1\\)', '\\(\\cos^2x+\\sin x=1\\)']);
  assert.deepEqual(svar('1.760'), los((x) => 2 * sin(x) ** 2 - sin(x) - 1, [0, 90, 150, 210, 270, 330]));
  // 1.761: sin x cos x = sin x har 0° och 180°, cos x = 1 bara 0°
  const alla = los((x) => sin(x) * cos(x) - sin(x));
  const kvar = los((x) => cos(x) - 1);
  assert.deepEqual(alla.filter((x) => !kvar.includes(x)), [q('1.761').rättSvar]);
  assert.deepEqual(svar('1.762'), los((x) => 0.5 * 10 * cos(x) * 10 * sin(x) - 12.5, [...Array(89).keys()].map((x) => x + 1)));
  assert.deepEqual(svar('1.763'), los((x) => cos(2 * x) - 0.5));
  assert.ok(Math.abs(cos(60) + sin(30) - 1) < 1e-12);
  assert.ok(ratt('1.764')[0].startsWith('Ja'));
  assert.deepEqual(svar('1.765'), los((x) => cos(x) ** 2 - sin(x) ** 2 - 0.5));
});

test('Ma4 forandringshastigheter, andra omgången: 3.554–3.563 räknas om', () => {
  const MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
  const q = (id) => MATO2.find((x) => x.id === id && x.tillagd === 'mängdträning 2026-12-04');
  for (let n = 554; n <= 563; n++) {
    const u = q(`3.${n}`);
    assert.ok(u, `3.${n}`);
    assert.equal(u.omr, 'forandringshastigheter', u.id);
    assert.equal(u.kap, 3, u.id);
    assert.ok([1, 2].includes(u.traningsniva), u.id);
    assert.ok(u.svarEnhet || u.alternativ, u.id);
  }
  const d = (f, x, h = 1e-6) => (f(x + h) - f(x - h)) / (2 * h);
  const r = (id) => q(id).rättSvar;
  near(r('3.554'), 0.06 * 90, 1e-12, '3.554');
  near(r('3.555'), ((301 - 101) / 20) * 0.4, 1e-12, '3.555');
  near(r('3.556'), d((h) => 1.2 * h, 1) * 0.15, 1e-9, '3.556');
  near(r('3.557'), ((8.5 - 0.5) / 5) * 0.3, 1e-12, '3.557');
  assert.deepEqual([...q('3.558').alternativ.filter((a) => a.ratt).map((a) => a.txt)], ['\\(\\dfrac{dV}{dt}=\\dfrac{dV}{dh}\\cdot\\dfrac{dh}{dt}\\)']);
  near(r('3.559'), d((L) => 2 * Math.sqrt(L), 4) * 0.6, 1e-6, '3.559');
  near(r('3.560'), -d((h) => 101 * Math.exp(-0.00012 * h), 3000) * 8, 0.0005, '3.560');
  // produktregeln: A(t) = b(t)h(t) med b = 8 + 0,5t och h = 5 − 0,2t
  near(r('3.561'), d((t) => (8 + 0.5 * t) * (5 - 0.2 * t), 0), 1e-6, '3.561');
  near(r('3.562'), d((v) => 20 - 18 * Math.cos(v), Math.PI / 6) * 0.1, 1e-6, '3.562');
  near(r('3.563'), d((v) => 40 * v * v, 6) * 0.5, 1e-6, '3.563');
});

test('Ma4 kvotregeln: 2.810–2.819 räknas om', () => {
  const MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
  const q = (id) => MATO2.find((x) => x.id === id && x.tillagd === 'mängdträning 2026-12-04');
  for (let n = 810; n <= 819; n++) {
    const u = q(`2.${n}`);
    assert.ok(u, `2.${n}`);
    assert.equal(u.omr, 'kvotregeln', u.id);
    assert.equal(u.kap, 3, u.id);
    assert.ok([1, 2].includes(u.traningsniva), u.id);
  }
  const d = (f, x, h = 1e-6) => (f(x + h) - f(x - h)) / (2 * h);
  const r = (id) => q(id).rättSvar;
  const ratt = (id) => [...q(id).alternativ.filter((a) => a.ratt).map((a) => a.txt)];
  assert.equal(r('2.810'), '2/3');
  near((4 * 3 - 6 * 1) / 3 ** 2, 2 / 3, 1e-12, '2.810');
  assert.deepEqual(ratt('2.811'), ['Det ska vara minus i täljaren.']);
  near(r('2.812'), d((x) => (4 * x) / (x * x + 1), 0), 1e-6, '2.812');
  near(r('2.813'), d((x) => 200 / (x * x + 4), 2), 1e-6, '2.813');
  near(r('2.814'), d((t) => (20 * t) / (t * t + 4), 1), 1e-6, '2.814');
  near(r('2.815'), d((a) => (10 * a) / (a - 10), 20), 1e-6, '2.815');
  near(parseFloat(r('2.816')), 2, 1e-12, '2.816');
  near(d((R) => (144 * R) / (R + 2) ** 2, 2), 0, 1e-6, '2.816 derivatan');
  // 2.817: tangenten till (x+3)/(x−1) i (3, 3) är y = −x + 6
  const g = (x) => (x + 3) / (x - 1);
  near(d(g, 3), -1, 1e-6, '2.817 lutning');
  assert.equal(r('2.817'), 'y=-x+6');
  near(parseFloat(r('2.818')), d((t) => (600 * t) / (t + 2), 2), 1e-6, '2.818');
  assert.ok(ratt('2.819')[0].startsWith('Ja'));
  for (const x of [-2.9, -1, 0, 5, 100]) assert.ok(d((t) => t / (t + 3), x) > 0);
});

test('Ma4 tan_kurvan: 2.820–2.829 räknas om', () => {
  const MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
  const q = (id) => MATO2.find((x) => x.id === id && x.tillagd === 'mängdträning 2026-12-04');
  for (let n = 820; n <= 829; n++) {
    const u = q(`2.${n}`);
    assert.ok(u, `2.${n}`);
    assert.equal(u.omr, 'tan_kurvan', u.id);
    assert.equal(u.kap, 2, u.id);
    assert.ok([1, 2].includes(u.traningsniva), u.id);
  }
  const tan = (v) => Math.tan((v * Math.PI) / 180);
  const atan = (x) => (Math.atan(x) * 180) / Math.PI;
  const r = (id) => q(id).rättSvar;
  const ratt = (id) => [...q(id).alternativ.filter((a) => a.ratt).map((a) => a.txt)];
  near(r('2.820'), tan(220), 0.0005, '2.820');
  assert.ok(ratt('2.821')[0].includes('\\cos90^\\circ=0'));
  near(r('2.822'), atan(6 / 8), 0.05, '2.822');
  near(r('2.823'), tan(35), 0.005, '2.823');
  assert.deepEqual([...r('2.824')], ['pi/2', '3*pi/2']);
  const l = [...r('2.825')];
  assert.equal(l.length, 4);
  l.forEach((x, i) => near(x, atan(3) + 180 * i, 0.05, `2.825 ${i}`));
  assert.ok(atan(3) + 720 > 720);
  assert.ok(ratt('2.826')[0].startsWith('Den hamnar allt längre bort'));
  near(r('2.827'), atan(-2), 0.05, '2.827');
  near(tan(r('2.827')) + 2, 0, 0.01, '2.827 nollställe');
  assert.equal(r('2.828'), 'pi/2');
  assert.deepEqual(ratt('2.829'), ['\\(y=\\tan\\dfrac x2\\)']);
  near(tan(90 / 2), 1, 1e-12, '2.829 punkten');
});

test('Ma4 sinusformad_kurva: 2.830–2.839 räknas om', () => {
  const MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
  const q = (id) => MATO2.find((x) => x.id === id && x.tillagd === 'mängdträning 2026-12-04');
  for (let n = 830; n <= 839; n++) {
    const u = q(`2.${n}`);
    assert.ok(u, `2.${n}`);
    assert.equal(u.omr, 'sinusformad_kurva', u.id);
    assert.equal(u.kap, 2, u.id);
    assert.ok([1, 2].includes(u.traningsniva), u.id);
  }
  const sin = (v) => Math.sin((v * Math.PI) / 180);
  const r = (id) => q(id).rättSvar;
  const ratt = (id) => [...q(id).alternativ.filter((a) => a.ratt).map((a) => a.txt)];
  // 2.830: tabellen är f(x) = 2 sin 2x + 1, och perioden är 180°
  const f = (x) => 2 * sin(2 * x) + 1;
  for (let x = 0; x <= 180; x += 45) near(f(x), f(x + r('2.830')), 1e-9, `2.830 ${x}`);
  assert.ok(Math.abs(f(45) - f(135)) > 1);
  assert.deepEqual(ratt('2.831'), ['\\(y=3\\sin x-1\\)']);
  near(0.4 * sin(90 * r('2.832')), 0.4, 1e-12, '2.832');
  assert.equal(r('2.833'), 32 - 17);
  near(r('2.834'), 360 / 0.5, 1e-12, '2.834');
  assert.equal(r('2.835'), 60 / (360 / 72));
  assert.equal(r('2.836'), 1 / (360 / 18000));
  near(2 * sin(3 * r('2.837')) + 1, 3, 1e-12, '2.837');
  const max = [...Array(720).keys()].map((x) => x / 2).filter((x) => Math.abs(sin(4 * x) - 1) < 1e-12);
  assert.deepEqual(max, [22.5, 112.5, 202.5, 292.5]);
  assert.equal(r('2.838'), max.length);
  assert.ok(ratt('2.839')[0].startsWith('Största värdet är 5'));
});

test('Ma4 forskjutna_kurvor: 2.840–2.849 räknas om', () => {
  const MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
  const q = (id) => MATO2.find((x) => x.id === id && x.tillagd === 'mängdträning 2026-12-04');
  for (let n = 840; n <= 849; n++) {
    const u = q(`2.${n}`);
    assert.ok(u, `2.${n}`);
    assert.equal(u.omr, 'forskjutna_kurvor', u.id);
    assert.equal(u.kap, 2, u.id);
    assert.ok([1, 2].includes(u.traningsniva), u.id);
  }
  const sin = (v) => Math.sin((v * Math.PI) / 180);
  const cos = (v) => Math.cos((v * Math.PI) / 180);
  const r = (id) => q(id).rättSvar;
  const ratt = (id) => [...q(id).alternativ.filter((a) => a.ratt).map((a) => a.txt)];
  const varv = [...Array(360).keys()];
  assert.deepEqual(ratt('2.840'), ['\\(y=\\cos(x-60^\\circ)+2\\)']);
  near(sin(75 - r('2.841')), 0, 1e-12, '2.841');
  assert.deepEqual(varv.filter((x) => Math.abs(sin(x + 50) + 1) < 1e-12), [r('2.842')]);
  assert.equal(r('2.843'), 75 - 40);
  assert.equal(r('2.844'), 1 - 4);
  const L = (t) => 12 + 7.5 * sin(0.986 * (t - 80));
  const best = [...Array(365).keys()].map((t) => t + 1).reduce((a, b) => (L(b) > L(a) ? b : a));
  near(r('2.845'), best, 0.5, '2.845');
  assert.deepEqual([...r('2.846')], [20, 3 * 1 - 1]);
  assert.deepEqual(ratt('2.847').sort(), ['\\(y=\\cos(x-60^\\circ)\\)', '\\(y=\\sin(x+30^\\circ)\\)']);
  near(sin(60 + 30), 1, 1e-12, '2.847 sin');
  near(cos(60 - 60), 1, 1e-12, '2.847 cos');
  const P = (t) => 500 + 150 * sin(15 * (t - 8));
  assert.equal([...Array(24).keys()].reduce((a, b) => (P(b) > P(a) ? b : a)), r('2.848'));
  assert.deepEqual([...r('2.849')], varv.filter((x) => Math.abs(sin(x) - sin(x - 90)) < 1e-12));
});

test('Ma4 trig_problemlosning_1, andra omgången: 1.766–1.775 räknas om', () => {
  const MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
  const q = (id) => MATO2.find((x) => x.id === id && x.tillagd === 'mängdträning 2026-12-04');
  for (let n = 766; n <= 775; n++) {
    const u = q(`1.${n}`);
    assert.ok(u, `1.${n}`);
    assert.equal(u.omr, 'trig_problemlosning_1', u.id);
    assert.ok([1, 2].includes(u.traningsniva), u.id);
  }
  const sin = (v) => Math.sin((v * Math.PI) / 180);
  const cos = (v) => Math.cos((v * Math.PI) / 180);
  const r = (id) => q(id).rättSvar;
  const ratt = (id) => [...q(id).alternativ.filter((a) => a.ratt).map((a) => a.txt)];
  assert.equal(r('1.766'), [...Array(1080).keys()].filter((x) => Math.abs(sin(x) - 0.5) < 1e-12).length);
  assert.deepEqual(ratt('1.767'), ['\\(\\sin x\\) är aldrig större än 1.']);
  assert.ok(ratt('1.768')[0].startsWith('Två lösningar, för alla'));
  assert.deepEqual([...r('1.769')], [-4, 4]);
  // 1.770: sin x = a har exakt en lösning i 0 ≤ x < 180° för a = 0 och a = 1
  const halv = [...Array(1800).keys()].map((x) => x / 10);
  const antal = (a) => halv.filter((x) => Math.abs(sin(x) - a) < 1e-9).length;
  assert.deepEqual([antal(0), antal(1), antal(0.5), antal(-0.5)], [1, 1, 2, 0]);
  assert.deepEqual([...r('1.770')], [0, 1]);
  near(r('1.771'), 0.5 * 5 * 8 * sin(30), 1e-12, '1.771');
  near(r('1.772'), 0.8 ** 2 - 0.6 ** 2, 1e-12, '1.772');
  near(300 * cos(r('1.773')), 150, 1e-9, '1.773');
  near(9 + 25 - 30 * cos(r('1.774')), 49, 1e-9, '1.774');
  const v = Math.atan(0.75);
  assert.deepEqual([...r('1.775')], [Math.round(Math.sin(v) * 1e9) / 1e9, Math.round(Math.cos(v) * 1e9) / 1e9]);
});

test('Ma4 areor_mellan_kurvor, nivå 3: 4.735–4.744 räknas om med numerisk integration', () => {
  const MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
  const q = (id) => MATO2.find((x) => x.id === id && x.tillagd === 'mängdträning 2026-12-04');
  const ids = [...Array(10).keys()].map((k) => `4.${735 + k}`);
  for (const id of ids) {
    const u = q(id);
    assert.ok(u, id);
    assert.equal(u.omr, 'areor_mellan_kurvor', id);
    assert.equal(u.traningsniva, 3, id);
    assert.equal(u.niva, 'C', id);
    assert.ok(u.t.includes('<svg'), `${id} har figur`);
  }
  const varde = (x) => (typeof x === 'number' ? x
    : Function(`return ${String(x).replace(/ln\(/g, 'Math.log(').replace(/pi/g, 'Math.PI')}`)());
  const integral = (f, a, b, n = 20000) => {
    const h = (b - a) / n;
    let s = 0;
    for (let i = 0; i < n; i++) s += f(a + (i + 0.5) * h);
    return s * h;
  };
  const facit = {
    '4.735': integral((x) => Math.min(Math.sqrt(x), 2 - x), 0, 2),
    '4.736': integral((t) => 6 - (t * t) / 6, 0, 6),
    '4.737': integral((x) => x * x + 1 - 2 * x, 0, 1),
    '4.738': integral((x) => Math.exp(x) - Math.exp(-x), 0, 1),
    '4.739': integral((x) => 5 - x - 4 / x, 1, 4),
    '4.740': integral((t) => 5 - 0.2 * (t - 12) ** 2 - 3.2, 9, 15),
    '4.741': 50 * integral((x) => -1.5 - ((x * x) / 6 - 3), -3, 3),
    '4.743': integral((x) => Math.sin(x) - (2 * x) / Math.PI, 0, Math.PI / 2),
    '4.744': integral((x) => Math.abs(4 * x - x * x), 0, 6),
  };
  for (const [id, f] of Object.entries(facit)) {
    const u = q(id);
    near(varde(u.rättSvar), f, 1e-4, id);
    // Ett svar avrundat till två decimaler ska godtas av toleransen.
    assert.ok(Math.abs(Math.round(f * 100) / 100 - f) <= u.tolerans, `${id} tolerans`);
  }
  // 4.736: försprånget är störst när farterna är lika, t = 6 s
  assert.ok((6 * 6) / 6 === 6);
  // 4.742: arean mellan y = x² och y = a är 36 för a = 9
  const a = q('4.742').rättSvar;
  near(integral((x) => a - x * x, -Math.sqrt(a), Math.sqrt(a)), 36, 1e-4, '4.742');
  // 4.744: Elsas integral är 0
  near(integral((x) => 4 * x - x * x, 0, 6), 0, 1e-6, '4.744 Elsa');
  assert.equal(q('4.736').svarEnhet, 'm');
  assert.equal(q('4.740').svarEnhet, 'kWh');
  assert.equal(q('4.741').svarEnhet, 'm³');
});

test('Ma4 grafiska_metoder, andra omgången: 4.745–4.754 räknas om med numerisk integration', () => {
  const MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
  const q = (id) => MATO2.find((x) => x.id === id && x.tillagd === 'mängdträning 2026-12-04');
  for (let n = 745; n <= 754; n++) {
    const u = q(`4.${n}`);
    assert.ok(u, `4.${n}`);
    assert.equal(u.omr, 'grafiska_metoder', u.id);
    assert.ok([1, 2].includes(u.traningsniva), u.id);
    assert.ok(u.t.includes('<svg'), `${u.id} har figur`);
  }
  const integral = (f, a, b, n = 20000) => {
    const h = (b - a) / n;
    let s = 0;
    for (let i = 0; i < n; i++) s += f(a + (i + 0.5) * h);
    return s * h;
  };
  const varde = (x) => (typeof x === 'number' ? x : Function(`return ${String(x).replace(/pi/g, 'Math.PI')}`)());
  const r = (id) => varde(q(id).rättSvar);
  near(r('4.745'), integral((t) => (t < 2 ? 3 : t < 3.5 ? 1.2 : 0.4), 0, 4.5), 1e-3, '4.745');
  near(r('4.746'), integral((x) => x - 3, 0, 3), 1e-6, '4.746');
  near(r('4.747'), integral((x) => (x <= 2 ? 2 : Math.sqrt(Math.max(4 - (x - 2) ** 2, 0))), 0, 4), 1e-3, '4.747');
  near(r('4.748'), integral((x) => 0.5 * x + 1, 0, 3), 1e-6, '4.748');
  near(r('4.749'), 5 + integral((t) => (t <= 4 ? 2 : 2 - (2 * (t - 4)) / 3), 0, 7), 1e-6, '4.749');
  // 4.750: rutuppskattningen 10 och det exakta värdet 28/3 ska båda godtas
  const u50 = q('4.750');
  for (const svar of [28 / 3, 9, 10]) assert.ok(Math.abs(svar - u50.rättSvar) <= u50.tolerans, `4.750 ${svar}`);
  near(integral((x) => 0.25 * x * x + 1, 0, 4), 28 / 3, 1e-6, '4.750 exakt');
  near(r('4.751'), 2 * integral((x) => 2 - 0.2 * x * x, 0, 3), 1e-6, '4.751');
  assert.ok(q('4.752').alternativ.find((a) => a.ratt).txt.includes('\\int_0^3'));
  near(r('4.753'), integral((t) => (t <= 3 ? 2 : 2 - (t - 3)), 0, 8), 1e-6, '4.753');
  near(r('4.754'), integral((t) => (t <= 1.5 ? 120 : Math.max(120 - 480 * (t - 1.5), 0)), 0, 1.75), 1e-2, '4.754');
  assert.deepEqual(['4.745', '4.749', '4.753', '4.754'].map((id) => q(id).svarEnhet), ['kWh', 'm/s', 'cm', 'km']);
});

test('Fy2 kast_elfalt: 3.631–3.640 räknas om och tål avrundade konstanter', () => {
  const qf = (id) => FY2V.find((x) => x.id === id && x.omr === 'kast_elfalt');
  const fam = {
    acc: 'Laddningar som accelereras och böjs av i elektriska fält',
    bana: 'Banor och samband i elektriska fält',
  };
  for (let n = 631; n <= 640; n++) {
    const q = qf(`3.${n}`);
    assert.ok(q, `3.${n}`);
    assert.ok([fam.acc, fam.bana].includes(q.familj), q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    assert.ok(/<svg/.test(q.t), `${q.id}: figur saknas`);
    assert.doesNotMatch(q.t, /10\^\{-19\}|10\^\{-31\}|10\^\{-27\}|9\{,\}8[12]/, `${q.id}: konstanter ska inte stå i texten`);
    assert.doesNotMatch(q.t + q.s, /kondensator|vågrät|lodrät/i, q.id);
  }
  const tva = (x) => Number(Number(x).toPrecision(2));
  const ok = (id, v) => assert.equal(tva(qf(id).rättSvar), tva(v), id);
  ok('3.631', 3 * 800);
  ok('3.637', 5.0e14 * 3.0e-9);
  ok('3.638', (Math.atan(4.0e6 / 2.0e7) * 180) / Math.PI);
  for (const e of [1.602e-19, 1.6e-19]) {
    for (const mp of [1.673e-27, 1.67e-27]) ok('3.632', (e * (200 / 0.02)) / mp);
    for (const m of [9.109e-31, 9.11e-31]) {
      ok('3.633', (m * 5.0e6 ** 2) / (2 * e));
      ok('3.634', Math.sqrt((2 * e * 5.0e3 * 0.02) / m));
    }
    for (const g of [9.81, 9.82]) assert.equal(Math.round((4.9e-15 * g) / 1.5e5 / e), qf('3.640').rättSvar);
  }
  assert.equal(qf('3.640').rättSvar, 2);
  assert.equal(qf('3.640').svarVardesiffror, undefined);
  assert.equal(qf('3.635').alternativ.find((a) => a.ratt).txt, 'Den undre plattan');
  assert.equal(qf('3.636').alternativ.find((a) => a.ratt).txt, 'Farten parallellt med plattorna');
  assert.equal(qf('3.639').alternativ.find((a) => a.ratt).txt, 'De får lika stor rörelseenergi, men elektronen får störst fart.');
});

test('Fy2 vaxelstrom_spole_kondensator: spoleuppgifterna 3.641–3.650 räknas om, inga kondensatorer', () => {
  const qf = (id) => FY2V.find((x) => x.id === id && x.omr === 'vaxelstrom_spole_kondensator');
  for (let n = 641; n <= 650; n++) {
    const q = qf(`3.${n}`);
    assert.ok(q, `3.${n}`);
    assert.ok(['Induktiv och kapacitiv reaktans', 'Reaktans och frekvens i grafer och kretsar'].includes(q.familj), q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    assert.notEqual(q.spel, false, q.id);
    assert.ok(/<svg/.test(q.t), `${q.id}: figur saknas`);
    assert.doesNotMatch(q.t + q.s + JSON.stringify(q.alternativ || []), /kondensator|kapacit/i, `${q.id}: inga kondensatoruppgifter`);
  }
  const tva = (x) => Number(Number(x).toPrecision(2));
  const ok = (id, v) => assert.equal(tva(qf(id).rättSvar), tva(v), id);
  const XL = (f, L) => 2 * Math.PI * f * L;
  ok('3.641', 50 * (320 / 200));
  ok('3.642', 50 / (2 * Math.PI * 400));
  ok('3.645', XL(2000, 0.8e-3));
  ok('3.646', 160 / XL(50, 1.2));
  ok('3.647', 100 / (2 * Math.PI * 0.025));
  ok('3.649', 3.0 / 0.025);
  ok('3.650', 12 / 0.05 / (2 * Math.PI * 0.15));
  assert.equal(qf('3.643').alternativ.find((a) => a.ratt).txt, 'Strömmen halveras.');
  assert.equal(qf('3.644').alternativ.find((a) => a.ratt).txt, 'Graf A');
  assert.equal(qf('3.648').alternativ.find((a) => a.ratt).txt, 'I kretsen med batteriet');
});

test('Fy2 induktion_ledare: 3.651–3.660 räknas om, fallet tål g = 9,81 och 9,82', () => {
  const qf = (id) => FY2V.find((x) => x.id === id && x.omr === 'induktion_ledare');
  for (let n = 651; n <= 660; n++) {
    const q = qf(`3.${n}`);
    assert.ok(q, `3.${n}`);
    assert.ok(['Inducerad spänning i en rörlig ledare', 'Induktion i grafer, riktningar och tillämpningar'].includes(q.familj), q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    assert.ok(/<svg/.test(q.t), `${q.id}: figur saknas`);
    assert.doesNotMatch(q.t + q.s, /vågrät|lodrät/i, q.id);
    assert.doesNotMatch(q.t, /från vila|9\{?,\}?8[12]/, `${q.id}: konstanter och ”från vila” hör inte hemma i texten`);
  }
  const tva = (x) => Number(Number(x).toPrecision(2));
  const ok = (id, v) => assert.equal(tva(qf(id).rättSvar), tva(v), id);
  ok('3.651', 0.4 * 0.5 * 0.3);
  ok('3.653', 0.4 * (1 / 2) * 2);
  ok('3.654', 0.25 * 0.8 * 6.0);
  for (const g of [9.81, 9.82]) ok('3.655', 0.3 * 0.5 * Math.sqrt(2 * g * 1.8));
  ok('3.656', 0.6 / 2.0);
  ok('3.657', 0.8 / (1.5 + 0.5));
  ok('3.658', 15e-6 * 0.8 * 20);
  ok('3.660', (0.9 ** 2 / 4.5) * 10);
  assert.equal(qf('3.652').alternativ.find((a) => a.ratt).txt, 'Åt vänster, mot rörelsen');
  assert.equal(qf('3.659').alternativ.find((a) => a.ratt).txt, 'Staven A');
});

test('Fy1 multimeter: 8.856–8.865 räknas om och har figurer', () => {
  const qf = (id) => FY1.find((x) => x.id === id && x.omr === 'multimeter');
  for (let n = 856; n <= 865; n++) {
    const q = qf(`8.${n}`);
    assert.ok(q, `8.${n}`);
    assert.ok(['Välja funktion och mätområde', 'Koppla in multimetern i kretsen'].includes(q.familj), q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    assert.ok(/<svg/.test(q.t), `${q.id}: figur saknas`);
  }
  const ok = (id, v, enh) => {
    assert.ok(Math.abs(qf(id).rättSvar - v) < 1e-9, id);
    assert.equal(qf(id).svarEnhet, enh, id);
  };
  ok('8.856', 32, 'mA');
  ok('8.858', 0.3 + 0.45, 'A');
  ok('8.859', 4.5, 'V');
  ok('8.860', 6.0 / 0.25, 'Ω');
  ok('8.862', (12 / 3) * 2, 'V');
  ok('8.863', 87.0e-3, 'A');
  ok('8.865', 0.9 - 0.35, 'A');
  assert.equal(qf('8.857').alternativ.find((a) => a.ratt).txt, 'Så att nästan ingen ström går genom voltmetern och kretsen inte påverkas');
  assert.equal(qf('8.861').alternativ.find((a) => a.ratt).txt, 'Glödtråden är av, så det går ingen ström genom lampan.');
  assert.equal(qf('8.864').alternativ.find((a) => a.ratt).txt, 'M₁');
});

test('Fy1 seriekoppling: 8.866–8.875 räknas om och har figurer', () => {
  const qf = (id) => FY1.find((x) => x.id === id && x.omr === 'seriekoppling');
  for (let n = 866; n <= 875; n++) {
    const q = qf(`8.${n}`);
    assert.ok(q, `8.${n}`);
    assert.ok(['Ersättningsresistans och ström i serie', 'Spänningsdelning i seriekoppling'].includes(q.familj), q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    assert.ok(/<svg/.test(q.t), `${q.id}: figur saknas`);
    assert.equal(q.miniräknare, true, q.id);
  }
  const ok = (id, v, enh) => {
    assert.ok(Math.abs(qf(id).rättSvar - v) < 1e-9, id);
    assert.equal(qf(id).svarEnhet, enh, id);
  };
  ok('8.866', 16 * 15, 'Ω');
  ok('8.867', 9.0 - 5.5, 'V');
  ok('8.869', 9.0 - 6.0, 'V');
  ok('8.870', 7.2 / (1.6 + 2.4), 'A');
  ok('8.871', 30 * 0.2 + 20 * 0.2, 'V');
  ok('8.872', (5.0 / 10000) * 4000, 'V');
  ok('8.873', 4.0 / (1.6 / 100), 'Ω');
  ok('8.874', 12 / 0.05 - 60, 'Ω');
  assert.equal(qf('8.868').alternativ.find((a) => a.ratt).txt, 'Över R₃, som har störst resistans');
  assert.equal(qf('8.875').alternativ.find((a) => a.ratt).txt, 'Strömmen minskar och spänningen över R₁ minskar.');
});

test('Fy1 kretsar: 8.876–8.885 räknas om, har figurer och tabellvärden bara i kgInstruktion', () => {
  const qf = (id) => FY1.find((x) => x.id === id && x.omr === 'kretsar');
  for (let n = 876; n <= 885; n++) {
    const q = qf(`8.${n}`);
    assert.ok(q, `8.${n}`);
    assert.ok(['Resistivitet och ledarresistans', 'Ohms lag'].includes(q.familj), q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    assert.ok(/<svg/.test(q.t), `${q.id}: figur saknas`);
    assert.doesNotMatch(q.t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /10⁻⁸|10⁻⁷|resistiviteten är/i, `${q.id}: tabellvärde i uppgiftstexten`);
  }
  const ok = (id, v, enh) => {
    assert.ok(Math.abs(qf(id).rättSvar - v) <= 1e-9 * Math.max(1, Math.abs(v)), id);
    assert.equal(qf(id).svarEnhet, enh, id);
  };
  ok('8.876', 12 / 0.40, 'Ω');
  ok('8.877', 12 / 1.5, 'A');
  ok('8.878', 6.0 / (2.0 / 0.050), 'A');
  ok('8.879', 10 * 0.30, 'V');
  ok('8.880', 0.80 / 50 * 20, 'Ω');
  ok('8.882', 1.7e-8 * 1.2 / 0.050e-6, 'Ω');
  ok('8.885', 10 * 0.10e-6 / 2.0, 'Ωm');
  // Svaret med 1,72·10⁻⁸ Ωm avrundas till samma två värdesiffror.
  assert.equal((1.72e-8 * 1.2 / 0.050e-6).toFixed(2), (1.7e-8 * 1.2 / 0.050e-6).toFixed(2));
  assert.match(qf('8.882').kgInstruktion, /koppar/i);
  assert.match(qf('8.883').kgInstruktion, /volfram/);
  assert.equal(qf('8.881').alternativ.find((a) => a.ratt).txt, 'Tråd B');
  assert.equal(qf('8.883').alternativ.find((a) => a.ratt).txt, 'Volfram');
  assert.equal(qf('8.884').alternativ.find((a) => a.ratt).txt, 'B, eftersom den ger minst ström vid samma spänning');
});

test('Fy1 elektriskt fält: 8.886–8.895 räknas om, har figurer och mest nivå 1', () => {
  const qf = (id) => FY1.find((x) => x.id === id && x.omr === 'falt');
  const fam = ['Fältstyrka och kraft (E = F/q)', 'Punktladdningens fält', 'Homogent fält mellan plattor (E = U/d)', 'Laddade partiklar i elektriska fält'];
  let n1 = 0;
  for (let n = 886; n <= 895; n++) {
    const q = qf(`8.${n}`);
    assert.ok(q, `8.${n}`);
    assert.ok(fam.includes(q.familj), q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok(/<svg/.test(q.t), `${q.id}: figur saknas`);
    if (q.traningsniva === 1) n1++;
  }
  assert.equal(n1, 9);
  const ok = (id, v, enh) => {
    assert.ok(Math.abs(qf(id).rättSvar - v) <= 1e-9 * Math.max(1, Math.abs(v)), id);
    assert.equal(qf(id).svarEnhet, enh, id);
  };
  ok('8.886', 4000 * 2, 'V/m');
  ok('8.887', 3.0 * 2, 'mN');
  ok('8.890', 1200 / 2 ** 2, 'N/C');
  ok('8.894', 6.0e-6 / 2.0e-9, 'N/C');
  ok('8.895', 50e6 / 1000, 'V/m');
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('8.888'), 'I punkten A');
  assert.equal(ratt('8.889'), 'Kula A');
  assert.equal(ratt('8.891'), 'Uppåt, mot den positiva plattan');
  assert.equal(ratt('8.892'), 'Lika stor men motsatt riktad');
  assert.equal(ratt('8.893'), 'Figur B');
});

test('Fy1 de fyra fundamentala krafterna: 9.755–9.764 räknas om, fem på nivå 1 och fem på nivå 2', () => {
  const qf = (id) => FY1.find((x) => x.id === id && x.omr === 'fyra_krafterna');
  const niva = { 1: 0, 2: 0 };
  for (let n = 755; n <= 764; n++) {
    const q = qf(`9.${n}`);
    assert.ok(q, `9.${n}`);
    assert.equal(q.familj, 'De fyra fundamentala krafterna');
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    niva[q.traningsniva]++;
  }
  assert.deepEqual(niva, { 1: 5, 2: 5 });
  const ok = (id, v, enh) => {
    assert.ok(Math.abs(qf(id).rättSvar - v) <= 1e-9 * Math.abs(v), id);
    assert.equal(qf(id).svarEnhet ?? null, enh, id);
  };
  ok('9.757', 1e-15 / 1e-18, null);
  ok('9.759', 8.2e-8 / 2.3e39, 'N');
  ok('9.764', 58 * (2.0 / 1.0) ** 2, 'N');
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('9.755'), 'Gravitationen');
  assert.equal(ratt('9.756'), 'Gravitationen');
  assert.equal(ratt('9.758'), 'Den elektromagnetiska kraften');
  assert.equal(ratt('9.760'), 'Den starka – den elektromagnetiska – den svaga – gravitationen');
  assert.match(ratt('9.761'), /atomkärna/);
  assert.equal(ratt('9.762'), 'Den elektriska kraften');
  assert.equal(ratt('9.763'), 'Den elektromagnetiska kraften');
  for (const id of ['9.755', '9.756', '9.758', '9.759', '9.762', '9.763', '9.764']) assert.ok(/<svg/.test(qf(id).t), `${id}: figur saknas`);
  assert.ok(/<table/.test(qf('9.757').t));
});

test('Fy1 strålning och materia: 9.765–9.774 räknas om, fem på nivå 1 och fem på nivå 2', () => {
  const qf = (id) => FY1.find((x) => x.id === id && x.omr === 'stralning_materia');
  const niva = { 1: 0, 2: 0 };
  for (let n = 765; n <= 774; n++) {
    const q = qf(`9.${n}`);
    assert.ok(q, `9.${n}`);
    assert.ok(['Skärmning och halveringstjocklek', 'Joniserande strålning och genomträngning'].includes(q.familj), q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    niva[q.traningsniva]++;
  }
  assert.deepEqual(niva, { 1: 5, 2: 5 });
  const ok = (id, v, enh) => {
    assert.ok(Math.abs(qf(id).rättSvar - v) <= 1e-9 * Math.abs(v), id);
    assert.equal(qf(id).svarEnhet ?? null, enh, id);
  };
  ok('9.770', 1.5, 'cm');
  ok('9.771', 800 / 2 ** (12 / 4), null);
  ok('9.772', 640 / 2 ** 3, null);
  ok('9.773', (4.8 / 1.2) * 11, 'cm');
  ok('9.774', 0.5 / 2, 'mm');
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  assert.match(ratt('9.765'), /luft/);
  assert.equal(ratt('9.766'), 'Betastrålning');
  assert.equal(ratt('9.767'), 'Gammastrålning');
  assert.equal(ratt('9.768'), 'Pil 2');
  assert.equal(ratt('9.769'), 'Synligt ljus');
  for (const id of ['9.765', '9.766', '9.768', '9.770', '9.771', '9.772', '9.774']) assert.ok(/<svg/.test(qf(id).t), `${id}: figur saknas`);
  for (const id of ['9.767', '9.773']) assert.ok(/<table/.test(qf(id).t), id);
  for (const id of ['9.770', '9.771', '9.772']) assert.doesNotMatch(qf(id).t, /#e3e9f0/, `${id}: ljust rutnät`);
});

test('Fy1 standardmodellen: 9.775–9.784 på nivå 1–2, laddningar bara i facit', () => {
  const qf = (id) => FY1.find((x) => x.id === id && x.omr === 'standardmodellen');
  const niva = { 1: 0, 2: 0 };
  for (let n = 775; n <= 784; n++) {
    const q = qf(`9.${n}`);
    assert.ok(q, `9.${n}`);
    assert.ok(['Elementarpartiklar och kvarkar', 'Kvarkarnas laddning'].includes(q.familj), q.id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.doesNotMatch(q.t, /2\/3|1\/3|\\tfrac|\\[dt]?frac/, `${q.id}: kvarkladdning i frågan`);
    niva[q.traningsniva]++;
  }
  assert.deepEqual(niva, { 1: 4, 2: 6 });
  const u = 2 / 3, d = -1 / 3;
  assert.equal(qf('9.779').rättSvar, 2 * 2 + 2 * 1);
  assert.equal(qf('9.781').rättSvar, ['elektron', 'myon', 'neutrino'].length);
  assert.ok(Math.abs(qf('9.783').rättSvar - (d - u)) < 1e-12);
  assert.equal(qf('9.783').tolerans, 0);
  assert.equal(qf('9.784').rättSvar, 3 + 1);
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('9.775'), 'Antiprotonen');
  assert.match(ratt('9.776'), /förintar/);
  assert.equal(ratt('9.777'), 'Neutrinon');
  assert.equal(ratt('9.778'), 'Kraftförmedlande partiklar');
  assert.equal(ratt('9.780'), 'u och anti-d');
  assert.equal(ratt('9.782'), 'ddd');
  assert.ok(Math.abs(3 * d + 1) < 1e-12);
});

test('Fy1 fission: tio kort med reaktorbild, kedjereaktion, bindningsenergikurva och energiflöde (2026-12-07)', () => {
  const qf = (id) => FY1.find((x) => x.id === id && x.omr === 'fission');
  const niva = { 1: 0, 2: 0 };
  for (let n = 785; n <= 794; n++) {
    const q = qf(`9.${n}`);
    assert.ok(q, `9.${n}`);
    assert.equal(q.familj, 'Fission och energiutvinning');
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.doesNotMatch(q.t, /931|1,602|Svara |Avrunda/, `${q.id}: konstant eller svarsinstruktion i frågan`);
    niva[q.traningsniva]++;
  }
  assert.deepEqual(niva, { 1: 5, 2: 5 });
  for (const id of ['9.785', '9.786', '9.787', '9.791']) assert.match(qf(id).t, /<svg/, id);
  assert.ok(Math.abs(qf('9.787').rättSvar - 235 * 0.9) < 1e-9);
  assert.ok(Math.abs(qf('9.790').rättSvar - 1320) < 1e-9);
  assert.ok(Math.abs(qf('9.791').rättSvar - 100000 / 2900) < 1e-9);
  assert.match(qf('9.792').kgInstruktion, /931,5/);
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('9.785'), 'Del B');
  assert.match(ratt('9.786'), /konstant/);
  assert.equal(ratt('9.789'), 'Rubidium (Rb)');
  assert.equal(ratt('9.793'), 'Massan');
  assert.match(ratt('9.794'), /för många neutroner/);
  assert.equal(92 - 55, 37);
});

test('Fy1 blandat kraft: 4.1367–4.1376 med grafer, tabeller och figurer, fem på nivå 1 och fem på nivå 2 (2026-12-07)', () => {
  const g = 9.82;
  const qb = (id) => FY1.find((x) => x.id === id && x.omr === 'blandat_kraft');
  const niva = { 1: 0, 2: 0 };
  for (let n = 1367; n <= 1376; n++) {
    const q = qb(`4.${n}`);
    assert.ok(q, `4.${n}`);
    assert.equal(q.familj, 'Blandat – rörelse och kraft');
    assert.doesNotMatch(q.t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /9,82|positiv riktning|från vila|Svara |Avrunda/, q.id);
    niva[q.traningsniva]++;
  }
  assert.deepEqual(niva, { 1: 5, 2: 5 });
  for (const id of ['4.1367', '4.1368', '4.1369', '4.1371', '4.1372', '4.1373', '4.1375']) assert.match(qb(id).t, /<svg/, id);
  for (const id of ['4.1370', '4.1376']) assert.match(qb(id).t, /<table class="data">/, id);
  // 4.1376 ersatte en fallskärmsuppgift som var samma som 4.1286 (nivå 3).
  assert.doesNotMatch(qb('4.1376').t, /fallskärm/);
  const near = (id, v) => assert.ok(Math.abs(qb(id).rättSvar - v) < 1e-9, id);
  near('4.1367', 80 * 6.0 / 4.0); near('4.1369', 500 * (g + 1.5)); near('4.1370', 0.80); near('4.1371', 3.0);
  near('4.1374', 19 * 4.0 / 14); near('4.1375', 600); near('4.1376', 4800);
  const ratt = (id) => qb(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('4.1368'), 'Mellan 2 s och 6 s');
  assert.equal(ratt('4.1372'), 'Farten minskar');
  assert.equal(ratt('4.1373'), 'Bara tyngdkraften, riktad nedåt');
});

test('Fy1 blandat energi: 5.818–5.827 med figurer och grafer, fem på nivå 1 och fem på nivå 2 (2026-12-07)', () => {
  const qe = (id) => FY1.find((x) => x.id === id && x.omr === 'blandat_energi');
  const niva = { 1: 0, 2: 0 };
  for (let n = 818; n <= 827; n++) {
    const q = qe(`5.${n}`);
    assert.ok(q, `5.${n}`);
    assert.equal(q.familj, 'Blandat – energi och rörelsemängd');
    assert.doesNotMatch(q.t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /9,82|positiv riktning|Svara |Avrunda|en elev/, q.id);
    niva[q.traningsniva]++;
  }
  assert.deepEqual(niva, { 1: 5, 2: 5 });
  for (const id of ['5.818', '5.819', '5.820', '5.821', '5.824', '5.825', '5.826', '5.827']) assert.match(qe(id).t, /<svg/, id);
  // 5.818 får inte vara samma fall som äpplet i 5.745 (2,0 m).
  assert.match(qe('5.818').t, /ramp/);
  assert.ok(Math.abs(qe('5.825').rättSvar - 2.0) < 1e-9);
  assert.ok(Math.abs(qe('5.827').rättSvar - 8.0) < 1e-9);
  const ratt = (id) => qe(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('5.819'), 'I B');
  assert.equal(ratt('5.822'), 'Den totala rörelsemängden');
});

test('Fy1 s–t-diagram: 3.879–3.888, sex på nivå 1 och fyra på nivå 2, nya frågeformer (2026-12-07)', () => {
  const qs = (id) => FY1.find((x) => x.id === id && x.omr === 'st_diagram');
  const niva = { 1: 0, 2: 0 };
  for (let n = 879; n <= 888; n++) {
    const q = qs(`3.${n}`);
    assert.ok(q, `3.${n}`);
    assert.equal(q.miniräknare, true, q.id);
    niva[q.traningsniva]++;
  }
  assert.deepEqual(niva, { 1: 6, 2: 4 });
  for (let n = 879; n <= 888; n++) if (n !== 880) assert.match(qs(`3.${n}`).t, /<svg/, `3.${n}`);
  assert.match(qs('3.880').t, /<table class="data">/);
  // 3.887 har både ett s–t-diagram och fyra v–t-diagram att välja bland.
  assert.equal((qs('3.887').t.match(/<svg/g) || []).length, 2);
  assert.match(qs('3.887').t, /−3/);
  assert.equal(qs('3.885').svarEnhet, 'km/h');
  assert.ok(Math.abs(qs('3.886').rättSvar - (100 - 6 * 12.5)) < 1e-9);
  const ratt = (id) => qs(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('3.879'), 'Diagram B');
  assert.equal(ratt('3.883'), 'Diagram C');
  assert.equal(ratt('3.887'), 'Diagram B');
  assert.match(ratt('3.888'), /medelhastigheten/);
});

test('Fy1 de fyra fundamentala krafterna, andra omgången: 9.795–9.804, fem på nivå 1 och fem på nivå 2 (2026-12-08)', () => {
  const qf = (id) => FY1.find((x) => x.id === id && x.omr === 'fyra_krafterna');
  const niva = { 1: 0, 2: 0 };
  for (let n = 795; n <= 804; n++) {
    const q = qf(`9.${n}`);
    assert.ok(q, `9.${n}`);
    assert.equal(q.familj, 'De fyra fundamentala krafterna');
    niva[q.traningsniva]++;
  }
  assert.deepEqual(niva, { 1: 5, 2: 5 });
  assert.equal(qf('9.797').rättSvar, 2.0e20);
  assert.equal(qf('9.797').svarEnhet, 'N');
  assert.ok(Math.abs(qf('9.802').rättSvar - 6.674e-11 * 70 * 60) < 1e-15);
  // G står inte i frågan eller ledtråden, eleven slår upp den.
  assert.doesNotMatch(qf('9.802').t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /6[,.]67/);
  assert.match(qf('9.801').t, /\\mathrm C\\rightarrow/);
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('9.795'), 'Den elektromagnetiska kraften');
  assert.match(ratt('9.796'), /^Pil 1: den starka kraften/);
  assert.equal(ratt('9.798'), 'Kraften som får stenen att falla');
  assert.equal(ratt('9.799'), 'Gravitationen och den elektromagnetiska kraften');
  assert.equal(ratt('9.800'), 'Den elektromagnetiska kraften');
  assert.equal(ratt('9.801'), 'Den svaga kraften');
  assert.equal(ratt('9.803'), 'En elektron och en proton');
  assert.match(ratt('9.804'), /faller fritt/);
  for (const id of ['9.795', '9.796', '9.797', '9.802', '9.804']) assert.match(qf(id).t, /<svg/, id);
});

test('Fy1 strålning i medicin: 9.805–9.814, bara nivå 1–2 enligt lärarens beslut (2026-12-08)', () => {
  const qm = (id) => FY1.find((x) => x.id === id && x.omr === 'medicinska_metoder');
  const niva = { 1: 0, 2: 0 };
  for (let n = 805; n <= 814; n++) {
    const q = qm(`9.${n}`);
    assert.ok(q, `9.${n}`);
    assert.equal(q.familj, 'Strålning i medicin');
    niva[q.traningsniva]++;
  }
  assert.deepEqual(niva, { 1: 5, 2: 5 });
  assert.equal(qm('9.807').rättSvar, 100);
  assert.match(qm('9.807').t, /<table class="data">/);
  assert.equal(qm('9.810').svarEnhet, '%');
  assert.match(qm('9.810').t, /Hur många procent/);
  assert.equal(qm('9.811').svarEnhet, 'mSv');
  // Viktningsfaktorn är ett tabellvärde och står bara i kgInstruktion.
  assert.doesNotMatch(qm('9.811').t, /viktningsfaktor/i);
  assert.match(qm('9.811').kgInstruktion, /gammastrålning är 1/);
  assert.equal(qm('9.813').rättSvar, 9);
  const ratt = (id) => qm(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('9.805'), 'Område A');
  assert.match(ratt('9.806'), /^Blyet absorberar/);
  assert.match(ratt('9.808'), /^Barium absorberar/);
  assert.match(ratt('9.812'), /rakt underifrån/);
  assert.equal(ratt('9.814'), 'Röntgen, CT och PET');
  for (const id of ['9.805', '9.812', '9.813']) assert.match(qm(id).t, /<svg/, id);
});

test('Fy1 elektromagnetisk strålning: 9.815–9.824 med figurer, tabell och grafer, fem på nivå 1 och fem på nivå 2 (2026-12-08)', () => {
  const qe = (id) => FY1.find((x) => x.id === id && x.omr === 'em_stralning');
  const niva = { 1: 0, 2: 0 };
  for (let n = 815; n <= 824; n++) {
    const q = qe(`9.${n}`);
    assert.ok(q, `9.${n}`);
    assert.ok(['Det elektromagnetiska spektrumet', 'Fotonenergi'].includes(q.familj), q.id);
    niva[q.traningsniva]++;
  }
  assert.deepEqual(niva, { 1: 5, 2: 5 });
  for (const id of ['9.815', '9.816', '9.819', '9.821', '9.823']) assert.match(qe(id).t, /<svg/, id);
  assert.match(qe('9.817').t, /<table class="data">/);
  assert.equal(qe('9.815').rättSvar, 2.0);
  assert.equal(qe('9.818').svarEnhet, 'min');
  assert.equal(qe('9.821').svarEnhet, 'GHz');
  assert.ok(Math.abs(qe('9.822').rättSvar - 3.5 / 2.4) < 1e-12);
  // Konstanterna slås upp i formelsamlingen och står inte i frågorna.
  for (let n = 815; n <= 824; n++) assert.doesNotMatch(qe(`9.${n}`).t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /6[,.]6[23]|2[,.]998|3[,.]00\s*·/, `9.${n}`);
  // Ledtråden i 9.823 ger inte den färdiga formeln.
  assert.doesNotMatch(qe('9.823').ledtrad, /hc/);
  const ratt = (id) => qe(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('9.816'), 'Våg B');
  assert.equal(ratt('9.817'), 'Mikrovågor');
  assert.match(ratt('9.820'), /mycket mindre än mikrovågornas våglängd/);
});

test('Fy1 acceleration: 3.889–3.898, sju på nivå 1 och tre på nivå 2 (2026-12-08)', () => {
  const qa = (id) => FY1.find((x) => x.id === id && x.omr === 'acceleration');
  const niva = { 1: 0, 2: 0 };
  for (let n = 889; n <= 898; n++) {
    const q = qa(`3.${n}`);
    assert.ok(q, `3.${n}`);
    niva[q.traningsniva]++;
  }
  assert.deepEqual(niva, { 1: 7, 2: 3 });
  for (const id of ['3.890', '3.892', '3.895', '3.896']) assert.match(qa(id).t, /<svg/, id);
  for (const id of ['3.889', '3.891']) assert.match(qa(id).t, /<table class="data">/, id);
  assert.equal(qa('3.889').rättSvar, 2.5);
  assert.equal(qa('3.897').svarEnhet, 'km/h');
  // Tecknet tränas i 3.896, så riktningen står kvar men utan mallfrasen ”positiv riktning”.
  assert.match(qa('3.896').t, /Hastigheter åt höger räknas som positiva/);
  assert.doesNotMatch(qa('3.896').t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /[Pp]ositiva? riktning/);
  const ratt = (id) => qa(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('3.891'), 'Bilen');
  assert.equal(ratt('3.895'), 'Farten minskar');
  assert.equal(ratt('3.896'), 'Positivt');
});

test('Fy1 medelhastighet: 2.381–2.390, sju på nivå 1 och tre på nivå 2 (2026-12-08)', () => {
  const qm = (id) => FY1.find((x) => x.id === id && x.omr === 'medelhastighet');
  const niva = { 1: 0, 2: 0 };
  for (let n = 381; n <= 390; n++) {
    const q = qm(`2.${n}`);
    assert.ok(q, `2.${n}`);
    assert.equal(q.miniräknare, true, q.id);
    niva[q.traningsniva]++;
  }
  assert.deepEqual(niva, { 1: 7, 2: 3 });
  for (const id of ['2.381', '2.386', '2.388', '2.389', '2.390']) assert.match(qm(id).t, /<svg/, id);
  assert.match(qm('2.383').t, /<table/);
  // Ljudets fart är ett tabellvärde och står bara i Kunskapsgymmets instruktion.
  assert.doesNotMatch(qm('2.384').t, /340/);
  assert.match(qm('2.384').kgInstruktion, /340 m\/s/);
  assert.equal(qm('2.389').rättSvar, 30);
  assert.ok(Math.abs(qm('2.390').rättSvar - 4 / 6) < 1e-9);
  const ratt = (id) => qm(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('2.383'), 'Cleo');
  assert.equal(ratt('2.387'), 'Cyklisten');
});

test('Fy1 gravitation: 4.1377–4.1386, sju på nivå 1 och tre på nivå 2 (2026-12-08)', () => {
  const qg = (id) => FY1.find((x) => x.id === id && x.omr === 'gravitation');
  const niva = { 1: 0, 2: 0 };
  for (let n = 1377; n <= 1386; n++) {
    const q = qg(`4.${n}`);
    assert.ok(q, `4.${n}`);
    niva[q.traningsniva]++;
  }
  assert.deepEqual(niva, { 1: 7, 2: 3 });
  for (const id of ['4.1377', '4.1379', '4.1382', '4.1383', '4.1384']) assert.match(qg(id).t, /<svg/, id);
  for (const id of ['4.1378', '4.1381']) assert.match(qg(id).t, /<table class="data">/, id);
  // Jordens massa och radie är tabellvärden och står bara i Kunskapsgymmets instruktion.
  for (const id of ['4.1385', '4.1386']) {
    assert.doesNotMatch(qg(id).t, /6 371|5,97/, id);
    assert.match(qg(id).kgInstruktion, /6 371 km/, id);
  }
  assert.equal(qg('4.1377').rättSvar, 15);
  assert.equal(qg('4.1378').svarEnhet, 'nN');
  assert.ok(Math.abs(qg('4.1384').rättSvar - 2) < 1e-9);
  // Grafens rutnät får inte vara ljust (felrapport 2026-12-01).
  assert.doesNotMatch(qg('4.1379').t, /#e3e9f0/i);
  const ratt = (id) => qg(id).alternativ.find((a) => a.ratt).txt;
  assert.match(ratt('4.1380'), /^Massan är 80 kg/);
  assert.equal(ratt('4.1381'), 'Par 3');
  assert.equal(ratt('4.1383'), 'I punkt A');
});

test('Fy1 fusion: 9.825–9.834, sju på nivå 1 och tre på nivå 2 (2026-12-08)', () => {
  const qf = (id) => FY1.find((x) => x.id === id && x.omr === 'fusion');
  const niva = { 1: 0, 2: 0 };
  for (let n = 825; n <= 834; n++) {
    const q = qf(`9.${n}`);
    assert.ok(q, `9.${n}`);
    niva[q.traningsniva]++;
  }
  assert.deepEqual(niva, { 1: 7, 2: 3 });
  // Området hade ingen figur och ingen tabell på nivå 1–2.
  for (const id of ['9.825', '9.827']) assert.match(qf(id).t, /<svg/, id);
  for (const id of ['9.828', '9.832']) assert.match(qf(id).t, /<table class="data">/, id);
  assert.doesNotMatch(qf('9.825').t, /#e3e9f0/i);
  // Elementarladdningen slås upp i formelsamlingen och står inte i frågan.
  assert.doesNotMatch(qf('9.833').t, /1,602/);
  assert.equal(qf('9.829').svarEnhet, 'MW');
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  assert.match(ratt('9.825'), /^De lätta kärnorna/);
  assert.match(ratt('9.826'), /^Gravitationen/);
  assert.match(ratt('9.827'), /^Väggarna skulle kyla plasmat/);
});

test('Fy1 enheter: 2.391–2.400, sju på nivå 1 och tre på nivå 2 (2026-12-08)', () => {
  const qe = (id) => FY1.find((x) => x.id === id && x.omr === 'enheter');
  const niva = { 1: 0, 2: 0 };
  for (let n = 391; n <= 400; n++) {
    const q = qe(`2.${n}`);
    assert.ok(q, `2.${n}`);
    // Området har miniräknare på alla kort och en formel i minst en facitrubrik (fysik1-kap23-facit).
    assert.equal(q.miniräknare, true, q.id);
    assert.match(q.s, /<p class="facit-rubrik">[^<]*\\\([^<]*\\\)[^<]*<\/p>/, q.id);
    niva[q.traningsniva]++;
  }
  assert.deepEqual(niva, { 1: 7, 2: 3 });
  for (const id of ['2.391', '2.394', '2.398', '2.399']) assert.match(qe(id).t, /<svg/, id);
  assert.equal(qe('2.392').rättSvar, 7235);
  assert.equal(qe('2.395').svarEnhet, 'pm');
  assert.equal(qe('2.398').rättSvar, 300);
  const ratt = (id) => qe(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('2.396'), '1,4 m/s');
  assert.equal(ratt('2.397'), '0,1 mm');
  assert.match(ratt('2.400'), /at\^2/);
});

test('Fy1 karnreaktioner: 9.835–9.844, sju på nivå 1 och tre på nivå 2 (2026-12-08)', () => {
  const qk = (id) => FY1.find((x) => x.id === id && x.omr === 'karnreaktioner');
  const niva = { 1: 0, 2: 0 };
  for (let n = 835; n <= 844; n++) {
    const q = qk(`9.${n}`);
    assert.ok(q, `9.${n}`);
    niva[q.traningsniva]++;
  }
  assert.deepEqual(niva, { 1: 7, 2: 3 });
  for (const id of ['9.835', '9.836']) assert.match(qk(id).t, /<svg/, id);
  assert.equal(qk('9.836').rättSvar, 91);
  assert.deepEqual([...qk('9.842').rättSvar], [7, 4]);
  // Atommassor är uppgiftens egna data, men 931,5 MeV/u slås upp och står inte i frågan.
  for (const id of ['9.839', '9.843', '9.844']) assert.doesNotMatch(qk(id).t, /931/, id);
  const ratt = (id) => qk(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('9.835'), 'Alfasönderfall');
  assert.equal(ratt('9.838'), 'Reaktion 4');
});

test('Fy1 fission, andra omgången: 9.845–9.854, sju på nivå 1 och tre på nivå 2 (2026-12-08)', () => {
  const qf = (id) => FY1.find((x) => x.id === id && x.omr === 'fission');
  const niva = { 1: 0, 2: 0 };
  for (let n = 845; n <= 854; n++) {
    const q = qf(`9.${n}`);
    assert.ok(q, `9.${n}`);
    assert.equal(q.familj, 'Fission och energiutvinning', q.id);
    niva[q.traningsniva]++;
  }
  assert.deepEqual(niva, { 1: 7, 2: 3 });
  assert.match(qf('9.846').t, /<svg/);
  assert.match(qf('9.854').t, /<table/);
  assert.equal(qf('9.845').rättSvar, 103);
  assert.equal(qf('9.850').svarEnhet, 'GWh');
  // Ljusets fart slås upp i formelsamlingen och står inte i frågan.
  assert.doesNotMatch(qf('9.853').t, /10\^\{?8/);
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('9.846'), 'Reaktor B');
  assert.match(ratt('9.847'), /^Andelen uran-235/);
  assert.match(ratt('9.851'), /^kärnenergi → värme/);
});

test('Fy1 standardmodellen, andra omgången: 9.855–9.864, sju på nivå 1 och tre på nivå 2 (2026-12-08)', () => {
  const qs = (id) => FY1.find((x) => x.id === id && x.omr === 'standardmodellen');
  const niva = { 1: 0, 2: 0 };
  for (let n = 855; n <= 864; n++) {
    const q = qs(`9.${n}`);
    assert.ok(q, `9.${n}`);
    niva[q.traningsniva]++;
  }
  // Läraren vill inte ha nivå 3 i standardmodellen.
  assert.deepEqual(niva, { 1: 7, 2: 3 });
  for (const id of ['9.855', '9.856']) assert.match(qs(id).t, /<svg/, id);
  assert.match(qs('9.863').t, /<table/);
  // Kvarkarnas laddningar slås upp och står inte i frågorna.
  for (const id of ['9.860', '9.862']) assert.doesNotMatch(qs(id).t, /tfrac|⅓|⅔/, id);
  assert.equal(qs('9.860').rättSvar, 0);
  assert.equal(qs('9.864').rättSvar, 54);
  const ratt = (id) => qs(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('9.855'), 'Gluoner');
  assert.equal(ratt('9.859'), 'En antiproton och en positron');
  assert.equal(ratt('9.862'), 'Två uppkvarkar');
  assert.equal(ratt('9.863'), 'Reaktion 4');
});

test('Fy1 strålning möter materia, andra omgången: 9.865–9.874, sju på nivå 1 och tre på nivå 2 (2026-12-08)', () => {
  const qs = (id) => FY1.find((x) => x.id === id && x.omr === 'stralning_materia');
  const niva = { 1: 0, 2: 0 };
  for (let n = 865; n <= 874; n++) {
    const q = qs(`9.${n}`);
    assert.ok(q, `9.${n}`);
    // Omgången räknar inte med halveringstjocklek i flera steg; läraren vill inte ha nivå 3 här.
    niva[q.traningsniva]++;
  }
  assert.deepEqual(niva, { 1: 7, 2: 3 });
  assert.match(qs('9.865').t, /<svg/);
  assert.equal(qs('9.872').rättSvar, 1.5);
  assert.equal(qs('9.873').rättSvar, 430);
  const ratt = (id) => qs(id).alternativ.find((a) => a.ratt).txt;
  assert.match(ratt('9.866'), /^Metall absorberar/);
  assert.match(ratt('9.867'), /när avståndet är större/);
  assert.match(ratt('9.870'), /^Den joniserar gasen/);
});

test('Fy1 medicinska metoder, andra omgången: 9.875–9.884, sju på nivå 1 och tre på nivå 2 (2026-12-08)', () => {
  const qm = (id) => FY1.find((x) => x.id === id && x.omr === 'medicinska_metoder');
  const niva = { 1: 0, 2: 0 };
  for (let n = 875; n <= 884; n++) {
    const q = qm(`9.${n}`);
    assert.ok(q, `9.${n}`);
    niva[q.traningsniva]++;
  }
  // Läraren vill inte ha nivå 3 i medicinska metoder.
  assert.deepEqual(niva, { 1: 7, 2: 3 });
  assert.match(qm('9.878').t, /<svg/);
  assert.equal(qm('9.882').rättSvar, 8);
  assert.equal(qm('9.883').svarEnhet, 'dygn');
  assert.equal(qm('9.884').svarEnhet, 'mGy');
  // Elementarladdningen slås upp i formelsamlingen och står inte i frågan.
  assert.doesNotMatch(qm('9.884').t, /1,602/);
  const ratt = (id) => qm(id).alternativ.find((a) => a.ratt).txt;
  assert.match(ratt('9.877'), /^Frisk vävnad hinner reparera/);
  assert.match(ratt('9.878'), /^Elektronerna bromsas in/);
  assert.match(ratt('9.879'), /^Sköldkörteln tar upp jod/);
});

test('Fy1 fyra krafterna, tredje omgången: 9.885–9.894, sex på nivå 1 och fyra på nivå 2 (2026-12-08)', () => {
  const qk = (id) => FY1.find((x) => x.id === id && x.omr === 'fyra_krafterna');
  const niva = { 1: 0, 2: 0 };
  for (let n = 885; n <= 894; n++) {
    const q = qk(`9.${n}`);
    assert.ok(q, `9.${n}`);
    niva[q.traningsniva]++;
  }
  assert.deepEqual(niva, { 1: 6, 2: 4 });
  assert.match(qk('9.888').t, /<svg/);
  assert.deepEqual([...qk('9.893').rättSvar], [4, 3]);
  const ratt = (id) => qk(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('9.885'), 'Den elektromagnetiska kraften');
  assert.equal(ratt('9.887'), 'Gravitationen');
  assert.match(ratt('9.888'), /F_1\\\) är elektromagnetisk/);
  assert.equal(ratt('9.891'), 'Den elektromagnetiska kraften');
  assert.match(ratt('9.894'), /^Fortfarande/);
});

test('Fy1 blandat energi, andra omgången: 5.828–5.837, sex på nivå 1 och fyra på nivå 2 (2026-12-08)', () => {
  const qb = (id) => FY1.find((x) => x.id === id && x.omr === 'blandat_energi');
  const niva = { 1: 0, 2: 0 };
  for (let n = 828; n <= 837; n++) {
    const q = qb(`5.${n}`);
    assert.ok(q, `5.${n}`);
    niva[q.traningsniva]++;
  }
  assert.deepEqual(niva, { 1: 6, 2: 4 });
  for (const id of ['5.831', '5.837']) assert.match(qb(id).t, /<svg/, id);
  assert.match(qb('5.829').t, /<table/);
  assert.equal(qb('5.830').svarEnhet, 'MJ');
  assert.equal(qb('5.835').rättSvar, 56);
  const ratt = (id) => qb(id).alternativ.find((a) => a.ratt).txt;
  assert.match(ratt('5.828'), /^rörelseenergi → elastisk/);
  assert.equal(ratt('5.829'), 'kg·m/s');
  assert.match(ratt('5.832'), /^Kraften på föraren/);
  assert.equal(ratt('5.834'), '0 J');
});

test('Fy1 blandat kraft, andra omgången: 4.1387–4.1396, sex på nivå 1 och fyra på nivå 2 (2026-12-08)', () => {
  const qb = (id) => FY1.find((x) => x.id === id && x.omr === 'blandat_kraft');
  const niva = { 1: 0, 2: 0 };
  for (let n = 1387; n <= 1396; n++) {
    const q = qb(`4.${n}`);
    assert.ok(q, `4.${n}`);
    niva[q.traningsniva]++;
  }
  assert.deepEqual(niva, { 1: 6, 2: 4 });
  for (const id of ['4.1387', '4.1389', '4.1396']) assert.match(qb(id).t, /<svg/, id);
  assert.equal(qb('4.1387').rättSvar, 1.0);
  assert.equal(qb('4.1394').rättSvar, 120);
  assert.deepEqual([...qb('4.1396').rättSvar], [2400, 400]);
  const ratt = (id) => qb(id).alternativ.find((a) => a.ratt).txt;
  assert.match(ratt('4.1388'), /^Drivkraften är lika stor/);
  assert.equal(ratt('4.1389'), 'Del B och del D');
  assert.match(ratt('4.1391'), /^Klara trycker båten bakåt/);
  assert.equal(ratt('4.1392'), 'De når marken samtidigt');
});

test('Fy1 sönderfall: 9.895–9.904, sex på nivå 1 och fyra på nivå 2 (2026-12-08)', () => {
  const qb = (id) => FY1.find((x) => x.id === id && x.omr === 'sonderfall');
  const niva = { 1: 0, 2: 0 };
  for (let n = 895; n <= 904; n++) {
    const q = qb(`9.${n}`);
    assert.ok(q, `9.${n}`);
    niva[q.traningsniva]++;
    assert.doesNotMatch(q.t, /931,5|1,602|0,511|9,109/, `9.${n}`);
  }
  assert.deepEqual(niva, { 1: 6, 2: 4 });
  for (const id of ['9.896', '9.901', '9.902', '9.903']) assert.match(qb(id).t, /<svg/, id);
  assert.equal(qb('9.896').rättSvar, 0.662);
  assert.equal(qb('9.902').rättSvar, 1.2);
  assert.deepEqual([...qb('9.903').rättSvar], [2.75, 1.37]);
  const ratt = (id) => qb(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('9.895'), 'kol-14');
  assert.match(ratt('9.897'), /\{\}\^\{90\}_\{39\}\\mathrm\{Y\}\+e\^-\+\\bar\\nu/);
  assert.match(ratt('9.898'), /två gammafotoner bildas/);
  assert.equal(ratt('9.899'), 'Med beta-plus');
  assert.match(ratt('9.901'), /antineutrino/);
});

test('Fy1 Coulombs lag: 8.896–8.905, åtta på nivå 1 och två på nivå 2 (2026-12-08)', () => {
  const qb = (id) => FY1.find((x) => x.id === id && x.omr === 'coulomb');
  const niva = { 1: 0, 2: 0 };
  for (let n = 896; n <= 905; n++) {
    const q = qb(`8.${n}`);
    assert.ok(q, `8.${n}`);
    niva[q.traningsniva]++;
    assert.doesNotMatch(q.t, /8,99|1,602|9,82|kondensator/, `8.${n}`);
  }
  assert.deepEqual(niva, { 1: 8, 2: 2 });
  for (const id of ['8.896', '8.897', '8.898', '8.902', '8.903', '8.904', '8.905']) assert.match(qb(id).t, /<svg/, id);
  // Oberoende beräkningar, både med k = 8,99·10⁹ och 9,0·10⁹ samt g = 9,81 och 9,82.
  const near = (id, v) => { const q = qb(id); assert.ok(Math.abs(q.rättSvar - v) <= q.tolerans, `${id}: ${v} / ${q.rättSvar}`); };
  for (const k of [8.99e9, 9.0e9]) {
    near('8.902', k * 2.0e-6 * 5.0e-6 / 0.30 ** 2);
    near('8.904', k * (4.0e-9 + 2.0e-9) * 1.0e-9 / 0.03 ** 2);
    for (const g of [9.81, 9.82]) near('8.905', 0.05 * Math.sqrt(1.0e-3 * g / k));
  }
  for (const e of [1.602e-19, 1.6e-19]) near('8.900', 3.2e-9 / e);
  near('8.901', 0.36 / 9);
  near('8.903', 3.0 - 1.0);
  const ratt = (id) => qb(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('8.896'), 'Par 1 och par 3');
  assert.equal(ratt('8.897'), 'Bild 1');
  assert.match(ratt('8.898'), /^Båda bladen blir negativa/);
  assert.match(ratt('8.899'), /elektroner hoppar mellan dig och handtaget/);
});

test('Fy1 kollisioner: 5.838–5.847, sex på nivå 1 och fyra på nivå 2 (2026-12-08)', () => {
  const qb = (id) => FY1.find((x) => x.id === id && x.omr === 'kollisioner');
  const niva = { 1: 0, 2: 0 };
  for (let n = 838; n <= 847; n++) {
    const q = qb(`5.${n}`);
    assert.ok(q, `5.${n}`);
    niva[q.traningsniva]++;
  }
  assert.deepEqual(niva, { 1: 6, 2: 4 });
  for (const id of ['5.839', '5.845', '5.847']) assert.match(qb(id).t, /<svg/, id);
  assert.match(qb('5.838').t, /<table/);
  assert.equal(qb('5.839').svarEnhet, 'kg·m/s');
  assert.equal(qb('5.844').rättSvar, 2.4);
  assert.equal(qb('5.846').rättSvar, 1.5);
  const ratt = (id) => qb(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('5.838'), 'personbilen');
  assert.match(ratt('5.843'), /^Stålkulans stöt är nästan elastisk/);
  assert.match(ratt('5.845'), /^Ja, rörelseenergin är 6,0 J/);
});

test('Fy1 v–t-diagram: 3.899–3.908, sju på nivå 1 och tre på nivå 2, alla med figur (2026-12-08)', () => {
  const qb = (id) => FY1.find((x) => x.id === id && x.omr === 'vt_diagram');
  const niva = { 1: 0, 2: 0 };
  for (let n = 899; n <= 908; n++) {
    const id = `3.${n}`;
    const q = qb(id);
    assert.ok(q, id);
    niva[q.traningsniva]++;
    assert.match(q.t, /<svg/, id);
  }
  assert.deepEqual(niva, { 1: 7, 2: 3 });
  assert.equal(qb('3.901').rättSvar, 30);
  assert.equal(qb('3.906').rättSvar, 637.5);
  assert.equal(qb('3.908').rättSvar, 0.5);
  const ratt = (id) => qb(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('3.899'), 'B');
  assert.equal(ratt('3.900'), 'A');
  assert.equal(ratt('3.905'), 'A');
});

test('Fy1 blandat energi, tredje omgången: 5.848–5.857, sex på nivå 1 och fyra på nivå 2 (2026-12-08)', () => {
  const qb = (id) => FY1.find((x) => x.id === id && x.omr === 'blandat_energi');
  const niva = { 1: 0, 2: 0 };
  for (let n = 848; n <= 857; n++) {
    const id = `5.${n}`;
    const q = qb(id);
    assert.ok(q, id);
    niva[q.traningsniva]++;
    assert.doesNotMatch(q.t, /Svara i|9,82/, id);
  }
  assert.deepEqual(niva, { 1: 6, 2: 4 });
  for (const id of ['5.854', '5.855', '5.856']) assert.match(qb(id).t, /<svg/, id);
  assert.equal(qb('5.848').rättSvar, 420);
  assert.equal(qb('5.849').rättSvar, 40);
  assert.equal(qb('5.852').svarEnhet, 'Ns');
  assert.equal(qb('5.855').rättSvar, 2);
  const ratt = (id) => qb(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('5.850'), 'Lastbilen');
  assert.match(ratt('5.853'), /^Inre energi/);
});

test('Fy1 potential: 8.906–8.915, sju på nivå 1 och tre på nivå 2 (2026-12-08)', () => {
  const qb = (id) => FY1.find((x) => x.id === id && x.omr === 'potential');
  const niva = { 1: 0, 2: 0 };
  for (let n = 906; n <= 915; n++) {
    const id = `8.${n}`;
    const q = qb(id);
    assert.ok(q, id);
    niva[q.traningsniva]++;
    assert.doesNotMatch(q.t, /Svara i|kondensator/i, id);
  }
  assert.deepEqual(niva, { 1: 7, 2: 3 });
  for (const id of ['8.906', '8.907', '8.908', '8.909', '8.913', '8.914', '8.915']) assert.match(qb(id).t, /<svg/, id);
  assert.equal(qb('8.906').rättSvar, 6);
  assert.equal(qb('8.914').rättSvar, -4.5);
  assert.equal(qb('8.915').rättSvar, 40);
  const ratt = (id) => qb(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('8.908'), 'Punkten C');
  assert.match(ratt('8.910'), /^Punkten har valts som nollnivå/);
  assert.match(ratt('8.911'), /^Nej/);
  assert.equal(ratt('8.912'), 'Resistorn mellan B och C');
});

test('Fy1 newton1, andra omgången: 4.1397–4.1406, sex på nivå 1 och fyra på nivå 2 (2026-12-08)', () => {
  const qb = (id) => FY1.find((x) => x.id === id && x.omr === 'newton1');
  const niva = { 1: 0, 2: 0 };
  for (let n = 1397; n <= 1406; n++) {
    const id = `4.${n}`;
    const q = qb(id);
    assert.ok(q, id);
    niva[q.traningsniva]++;
    assert.doesNotMatch(q.t, /Svara i|9,82/, id);
  }
  assert.deepEqual(niva, { 1: 6, 2: 4 });
  for (const id of ['4.1397', '4.1398', '4.1403', '4.1404', '4.1406']) assert.match(qb(id).t, /<svg/, id);
  // 4.1403: 120° mellan vajrarna ger 60° mot lodlinjen, alltså mg/(2 cos 60°) och inte mg/(2 cos 30°).
  assert.ok(Math.abs(qb('4.1403').rättSvar - 4.0 * 9.82) < 1e-9);
  assert.deepEqual([...qb('4.1406').rättSvar], [700, 300]);
  const ratt = (id) => qb(id).alternativ.find((a) => a.ratt).txt;
  assert.match(ratt('4.1399'), /^Farten är 15 km\/s/);
  assert.match(ratt('4.1400'), /^Elias fortsätter framåt/);
  assert.equal(ratt('4.1402'), 'Bilen och segelbåten');
});

test('Fy1 fjädrar: 4.1407–4.1416, sex på nivå 1 och fyra på nivå 2 (2026-12-08)', () => {
  const qb = (id) => FY1.find((x) => x.id === id && x.omr === 'fjadrar');
  const niva = { 1: 0, 2: 0 };
  for (let n = 1407; n <= 1416; n++) {
    const id = `4.${n}`;
    const q = qb(id);
    assert.ok(q, id);
    niva[q.traningsniva]++;
    assert.doesNotMatch(q.t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /Svara i|Svara med|9,82/, id);
  }
  assert.deepEqual(niva, { 1: 6, 2: 4 });
  for (const id of ['4.1408', '4.1410', '4.1415']) assert.match(qb(id).t, /<svg/, id);
  assert.equal(qb('4.1407').rättSvar, 10);
  assert.equal(qb('4.1414').rättSvar, 400);
  assert.deepEqual([...qb('4.1415').rättSvar], [12, 50]);
  assert.equal(qb('4.1412').kgInstruktion, 'Svara med ett tal.');
  assert.equal(qb('4.1410').alternativ.find((a) => a.ratt).txt, 'Fjäder A');
});

test('Fy1 konstacc: 3.909–3.918, nio på nivå 1 och ett på nivå 2 (2026-12-08)', () => {
  const qb = (id) => FY1.find((x) => x.id === id && x.omr === 'konstacc');
  const niva = { 1: 0, 2: 0 };
  for (let n = 909; n <= 918; n++) {
    const id = `3.${n}`;
    const q = qb(id);
    assert.ok(q, id);
    niva[q.traningsniva]++;
    assert.doesNotMatch(q.t, /Svara i|9,82|likformig/, id);
    // Facitmallen för konstacc: givet och sökt, formel i en rubrik och svarsrad.
    assert.match(q.s, /Givet och sökt|Sträckformeln/, id);
    assert.match(q.s, /<p class="facit-rubrik">[^<]*\\\([^<]*\\\)[^<]*<\/p>/, id);
    assert.match(q.s, /facit-svar/, id);
  }
  assert.deepEqual(niva, { 1: 9, 2: 1 });
  assert.equal(qb('3.909').rättSvar, 6);
  assert.equal(qb('3.917').rättSvar, 1225);
  assert.ok(Math.abs(qb('3.918').rättSvar - 400 / 12) < 1e-9);
  assert.equal(qb('3.916').alternativ.find((a) => a.ratt).txt, 'Fyra gånger så lång');
});

test('Fy1 elektriskt fält: 8.916–8.926, nio på nivå 1 och två på nivå 2 (2026-12-08)', () => {
  const qf = (id) => FY1.find((x) => x.id === id && x.omr === 'falt');
  const niva = { 1: 0, 2: 0 };
  for (let n = 916; n <= 926; n++) {
    const id = `8.${n}`;
    const q = qf(id);
    assert.ok(q, id);
    niva[q.traningsniva]++;
    const t = q.t.replace(/<svg[\s\S]*?<\/svg>/g, '');
    // Inga konstanter i frågan: elektronens laddning slås upp i formelsamlingen.
    assert.doesNotMatch(t, /Svara i|1,602|1,60|8,99|kondensator/, id);
    if (id !== '8.917') assert.match(q.t, /<svg/, id);
  }
  assert.deepEqual(niva, { 1: 9, 2: 2 });
  const ok = (id, v, enh) => {
    assert.ok(Math.abs(qf(id).rättSvar - v) <= 1e-9 * Math.abs(v), id);
    assert.equal(qf(id).svarEnhet, enh, id);
  };
  ok('8.916', 400 / 2.0e-3, 'V/m');
  ok('8.917', 60 / 1500, 'm');
  ok('8.918', 12e-6 / 4.0e-9, 'N/C');
  ok('8.919', 2.0e-9 * 120, 'N');
  ok('8.922', 2 * 4.0e-15, 'N');
  ok('8.924', 1.602e-19 * 2.0e6, 'N');
  ok('8.925', 70e-3 / 7.0e-9, 'V/m');
  // Små svar får en tolerans som är liten jämfört med svaret, inte 1e-6.
  for (const id of ['8.919', '8.922', '8.924']) assert.ok(qf(id).tolerans < 0.02 * qf(id).rättSvar, id);
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('8.920'), 'Pil A');
  assert.equal(ratt('8.921'), 'Fältet är noll');
  assert.equal(ratt('8.923'), 'Negativt laddad');
  assert.equal(ratt('8.926'), 'Fältet är oförändrat');
});

test('Fy1 densitet: 2.401–2.411, nio på nivå 1 och två på nivå 2 (2026-12-08)', () => {
  const qd = (id) => FY1.find((x) => x.id === id && x.omr === 'densitet');
  const niva = { 1: 0, 2: 0 };
  for (let n = 401; n <= 411; n++) {
    const id = `2.${n}`;
    const q = qd(id);
    assert.ok(q, id);
    niva[q.traningsniva]++;
    const t = q.t.replace(/<svg[\s\S]*?<\/svg>/g, '');
    // Tabellvärden som vattnets densitet står bara i kgInstruktion.
    assert.doesNotMatch(t, /Svara i|1000 kg\/m³|1,00 g\/cm³/, id);
    if (id !== '2.405') assert.match(q.t, /<svg/, id);
    assert.match(q.s, /<p class="facit-rubrik">[^<]*\\\([^<]*\\\)/, id);
  }
  assert.deepEqual(niva, { 1: 9, 2: 2 });
  const ok = (id, v, enh) => {
    assert.ok(Math.abs(qd(id).rättSvar - v) <= 1e-9 * Math.abs(v), id);
    assert.equal(qd(id).svarEnhet, enh, id);
  };
  ok('2.401', 1000 / 52, 'g/cm³');
  ok('2.402', 18.4 / 20, 'g/cm³');
  ok('2.405', 104 / 100, 'g/cm³');
  ok('2.406', 4.8 / (2.0 * 1.5 * 1.0), 'g/cm³');
  ok('2.408', (600 + 150) / (76 + 250), 'g/cm³');
  ok('2.409', 1200 / 0.5, 'kg/m³');
  ok('2.410', 60, 'kg');
  assert.match(qd('2.410').kgInstruktion, /1,00 g\/cm³/);
  const ratt = (id) => qd(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('2.403'), 'Vätskan C, som ligger längst ned');
  assert.equal(ratt('2.404'), 'Material A');
  assert.match(ratt('2.407'), /fyllt med luft/);
  assert.equal(ratt('2.411'), 'Densiteten minskar');
});

test('Fy1 kretsar: 8.927–8.935, sex på nivå 1 och tre på nivå 2 (2026-12-08)', () => {
  const qk = (id) => FY1.find((x) => x.id === id && x.omr === 'kretsar');
  const niva = { 1: 0, 2: 0 };
  for (let n = 927; n <= 935; n++) {
    const id = `8.${n}`;
    const q = qk(id);
    assert.ok(q, id);
    niva[q.traningsniva]++;
    const t = q.t.replace(/<svg[\s\S]*?<\/svg>/g, '');
    // Resistiviteter är tabellvärden och står bara i kgInstruktion.
    assert.doesNotMatch(t, /Svara i|Ωm|resistiviteten är|kondensator/i, id);
    if (!['8.928', '8.935'].includes(id)) assert.match(q.t, /<svg/, id);
  }
  assert.deepEqual(niva, { 1: 6, 2: 3 });
  const ok = (id, v, enh) => {
    assert.ok(Math.abs(qk(id).rättSvar - v) <= 1e-9 * Math.abs(v), id);
    assert.equal(qk(id).svarEnhet, enh, id);
  };
  ok('8.927', 28 * 8.2, 'V');
  ok('8.928', 12 / 0.5, 'Ω');
  ok('8.930', 230 / 0.22, 'Ω');
  ok('8.932', 3 * 2.0, 'Ω');
  ok('8.933', 8.0 / 4, 'Ω');
  ok('8.934', 1.7e-8 * 12 / 2.5e-6, 'Ω');
  assert.match(qk('8.934').kgInstruktion, /1,7·10⁻⁸ Ωm/);
  assert.match(qk('8.935').kgInstruktion, /järn/);
  const ratt = (id) => qk(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('8.929'), 'Strömmen blir tre gånger så stor');
  assert.equal(ratt('8.931'), 'Resistansen ökar');
  assert.match(ratt('8.935'), /lägre resistivitet/);
});

test('Fy1 Coulombs lag: 8.936–8.944, sju på nivå 1 och två på nivå 2 (2026-12-08)', () => {
  const qc = (id) => FY1.find((x) => x.id === id && x.omr === 'coulomb');
  const niva = { 1: 0, 2: 0 };
  for (let n = 936; n <= 944; n++) {
    const id = `8.${n}`;
    const q = qc(id);
    assert.ok(q, id);
    niva[q.traningsniva]++;
    const t = q.t.replace(/<svg[\s\S]*?<\/svg>/g, '');
    // k och e slås upp i formelsamlingen.
    assert.doesNotMatch(t, /Svara i|8,99|1,602|1,60·|kondensator/, id);
  }
  assert.deepEqual(niva, { 1: 7, 2: 2 });
  const ok = (id, v, enh) => {
    assert.ok(Math.abs(qc(id).rättSvar - v) <= 1e-9 * Math.abs(v), id);
    assert.equal(qc(id).svarEnhet, enh, id);
  };
  ok('8.936', 2 * 0.24, 'N');
  ok('8.941', (8.0 - 2.0) / 2, 'nC');
  ok('8.943', 1.2 / 4, 'N');
  // Väteatomen: facit lagras avrundat så att både e = 1,602·10⁻¹⁹ och 1,60·10⁻¹⁹ C godtas.
  const vate = (e) => 8.99e9 * e ** 2 / 5.3e-11 ** 2;
  assert.equal(qc('8.938').rättSvar, 8.2e-8);
  for (const e of [1.602e-19, 1.6e-19]) assert.ok(Math.abs(vate(e) - 8.2e-8) < 0.05e-8);
  const ratt = (id) => qc(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('8.937'), 'En fjärdedel så stor');
  assert.match(ratt('8.939'), /leder bort laddningen/);
  assert.match(ratt('8.940'), /^Positiv laddning i väggens yta hamnar närmast/);
  assert.equal(ratt('8.942'), 'Åt höger');
  assert.equal(ratt('8.944'), 'Kulornas massor');
});

test('Fy1 rörelseenergi: 5.858–5.866, sju på nivå 1 och två på nivå 2 (2026-12-08)', () => {
  const qe = (id) => FY1.find((x) => x.id === id && x.omr === 'rorelseenergi');
  const niva = { 1: 0, 2: 0 };
  const fam = new Set();
  for (let n = 858; n <= 866; n++) {
    const id = `5.${n}`;
    const q = qe(id);
    assert.ok(q, id);
    niva[q.traningsniva]++;
    fam.add(q.familj);
    assert.doesNotMatch(q.t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /Svara i|9,82|9,81/, id);
    assert.match(q.s, /<p class="facit-rubrik">[^<]*\\\([^<]*\\\)/, id);
  }
  assert.deepEqual(niva, { 1: 7, 2: 2 });
  // Alla tre delmomenten får kort, inte bara insättning i Ek = mv²/2.
  assert.equal(fam.size, 3);
  assert.equal(qe('5.858').rättSvar, 500);
  assert.equal(qe('5.864').rättSvar, 300);
  assert.equal(qe('5.861').alternativ.find((a) => a.ratt).txt, 'En fotboll');
  assert.equal(qe('5.866').alternativ.find((a) => a.ratt).txt, 'Graf B');
  // Fotbollen har störst rörelseenergi, men katten ligger nära: eleven måste räkna.
  const ek = [[0.43, 25], [4.0, 8.0], [0.058, 50], [70, 1.5]].map(([m, v]) => m * v * v / 2);
  assert.equal(ek.indexOf(Math.max(...ek)), 0);
  assert.ok(ek[0] - ek[1] < 10);
});

test('Fy1 acceleration: 3.919–3.927, sju på nivå 1 och två på nivå 2 (2026-12-08)', () => {
  const qa = (id) => FY1.find((x) => x.id === id && x.omr === 'acceleration');
  const niva = { 1: 0, 2: 0 };
  for (let n = 919; n <= 927; n++) {
    const id = `3.${n}`;
    const q = qa(id);
    assert.ok(q, id);
    niva[q.traningsniva]++;
    assert.doesNotMatch(q.t, /9,82|[Pp]ositiva? riktning|från vila|Svara |Avrunda|likformig/, id);
    assert.match(q.s, /Givet och sökt|Medelacceleration/, id);
    assert.match(q.s, /<p class="facit-rubrik">[^<]*\\\([^<]*\\\)/, id);
  }
  assert.deepEqual(niva, { 1: 7, 2: 2 });
  for (const id of ['3.919', '3.924', '3.926', '3.927']) assert.match(qa(id).t, /<svg/, id);
  // Negativt svar: frågan säger vilket håll som räknas positivt och frågar inte ”Hur stor”.
  assert.equal(qa('3.927').rättSvar, -2);
  assert.match(qa('3.927').t, /Hastigheter uppför backen räknas som positiva/);
  assert.doesNotMatch(qa('3.927').t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /Hur stor/);
  // Stenen lagras med tre värdesiffror så att både g = 9,82 och 9,81 godtas.
  assert.equal(qa('3.926').rättSvar, 1.53);
  for (const g of [9.82, 9.81]) assert.ok(Math.abs(15 / g - 1.53) < 0.005);
  const ratt = (id) => qa(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('3.923'), 'Bilen kör med samma fart hela tiden');
  assert.equal(ratt('3.924'), 'Föremålet B');
});

test('Fy1 Newtons andra lag: 4.1417–4.1424, sex på nivå 1 och två på nivå 2 (2026-12-08)', () => {
  const qn = (id) => FY1.find((x) => x.id === id && x.omr === 'newton2');
  const niva = { 1: 0, 2: 0 };
  for (let n = 1417; n <= 1424; n++) {
    const id = `4.${n}`;
    const q = qn(id);
    assert.ok(q, id);
    assert.match(q.t, /<svg/, id);
    niva[q.traningsniva]++;
    assert.doesNotMatch(q.t.replace(/points="[^"]*"/g, ''), /9,82|[Pp]ositiva? riktning|från vila|Svara |Avrunda/, id);
    assert.match(q.s, /<p class="facit-rubrik">[^<]*\\\([^<]*\\\)/, id);
  }
  assert.deepEqual(niva, { 1: 6, 2: 2 });
  assert.equal(qn('4.1419').rättSvar, 2000);
  assert.equal(qn('4.1422').familj, 'Kopplade klossar med snören och trissor');
  assert.equal(qn('4.1421').familj, 'Rita krafter vid acceleration');
  const ratt = (id) => qn(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('4.1420'), 'Hopparen faller med konstant fart');
  assert.equal(ratt('4.1421'), 'Kraften från linan är större än tyngdkraften');
});

test('Fy1 s–t-diagram: 3.928–3.936, sex på nivå 1 och tre på nivå 2 (2026-12-08)', () => {
  const qs = (id) => FY1.find((x) => x.id === id && x.omr === 'st_diagram');
  const niva = { 1: 0, 2: 0 };
  for (let n = 928; n <= 936; n++) {
    const id = `3.${n}`;
    const q = qs(id);
    assert.ok(q, id);
    assert.match(q.t, /<svg/, id);
    niva[q.traningsniva]++;
    assert.doesNotMatch(q.t.replace(/points="[^"]*"/g, ''), /[Pp]ositiva? riktning|Svara |Avrunda|likformig/, id);
    assert.match(q.s, /<p class="facit-rubrik">[^<]*\\\([^<]*\\\)/, id);
  }
  assert.deepEqual(niva, { 1: 6, 2: 3 });
  // Sträckan som arean under en v–t-graf (delmomentet hade bara åtta kort).
  assert.equal(qs('3.935').familj, 'Lutning och area i rörelsediagram');
  assert.equal(qs('3.935').rättSvar, 100);
  assert.equal(qs('3.936').rättSvar, 36);
  // Vandraren startar 2 km från parkeringen: svaret är 6 km / 1,5 h, inte 8 km / 1,5 h.
  assert.equal(qs('3.931').rättSvar, 4);
  assert.ok(Math.abs(qs('3.934').rättSvar - 500 / 140) < 1e-9);
  assert.equal(qs('3.933').alternativ.find((a) => a.ratt).txt, 'Diagram B');
});

test('Fy1 kraftmoment: 4.1425–4.1433, sex på nivå 1 och tre på nivå 2 (2026-12-08)', () => {
  const qm = (id) => FY1.find((x) => x.id === id && x.omr === 'moment');
  const niva = { 1: 0, 2: 0 };
  for (let n = 1425; n <= 1433; n++) {
    const id = `4.${n}`;
    const q = qm(id);
    assert.ok(q, id);
    assert.match(q.t, /<svg/, id);
    niva[q.traningsniva]++;
    assert.doesNotMatch(q.t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /9,82|[Ss]ammanlagd|[Vv]ågrät|en vikt på|Svara |Avrunda/, id);
    assert.match(q.s, /<p class="facit-rubrik">[^<]*\\\([^<]*\\\)/, id);
  }
  assert.deepEqual(niva, { 1: 6, 2: 3 });
  // Delmomenten med minst kort på nivå 1 får nya kort.
  assert.equal(['4.1425', '4.1426', '4.1433'].filter((id) => qm(id).familj === 'Stödkrafter och balkar').length, 3);
  assert.equal(qm('4.1427').familj, 'Tyngdpunkt och tippning');
  // Momentarmen är det vinkelräta avståndet (0,20 m), inte nyckelns längd (0,30 m).
  assert.equal(qm('4.1431').rättSvar, 10);
  assert.equal(qm('4.1433').rättSvar, 100);
  const ratt = (id) => qm(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('4.1426'), 'Den vänstra stolen');
  assert.equal(ratt('4.1427'), 'Punkten C');
});

test('Fy1 konstant acceleration: 3.937–3.945, sju på nivå 1 och två på nivå 2 (2026-12-08)', () => {
  const qk = (id) => FY1.find((x) => x.id === id && x.omr === 'konstacc');
  const niva = { 1: 0, 2: 0 };
  for (let n = 937; n <= 945; n++) {
    const id = `3.${n}`;
    const q = qk(id);
    assert.ok(q, id);
    niva[q.traningsniva]++;
    assert.doesNotMatch(q.t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /9,82|[Pp]ositiva? riktning|från vila|Svara |Avrunda|likformig/, id);
    assert.match(q.s, /<p class="facit-rubrik">[^<]*\\\([^<]*\\\)/, id);
    assert.doesNotMatch(q.s, /<p\b[^>]*>(?:(?!<\/p>)[\s\S])*<(?:div|svg)\b/, id);
  }
  assert.deepEqual(niva, { 1: 7, 2: 2 });
  for (const id of ['3.937', '3.943', '3.945']) assert.match(qk(id).t, /<svg/, id);
  // Ikappkörningen är en andragradsekvation: grafisk lösning i facit (figur i en egen div) och pq-formeln som alternativ.
  const ikapp = qk('3.945');
  assert.equal(ikapp.familj, 'Möte och ikapp');
  assert.equal(ikapp.geogebra, true);
  assert.match(ikapp.s, /<div class="facit-figur"><svg/);
  assert.match(ikapp.s, /pq-formeln/);
  assert.equal(ikapp.rättSvar, 10);
  // Tidlösa formeln och bromssträckan fick kort på nivå 1.
  assert.equal(['3.937', '3.938'].filter((id) => qk(id).familj === 'Tidlösa formeln' && qk(id).traningsniva === 1).length, 2);
  assert.equal(qk('3.943').alternativ.find((a) => a.ratt).txt, 'Båda slår i golvet samtidigt');
});

test('Fy1 effekt: 5.867–5.875, sju på nivå 1 och två på nivå 2 (2026-12-08)', () => {
  const qe = (id) => FY1.find((x) => x.id === id && x.omr === 'effekt');
  const niva = { 1: 0, 2: 0 };
  for (let n = 867; n <= 875; n++) {
    const id = `5.${n}`;
    const q = qe(id);
    assert.ok(q, id);
    niva[q.traningsniva]++;
    assert.doesNotMatch(q.t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /9,82|Svara |Avrunda|[Ee]n maskin|[Ee]n elev/, id);
    assert.match(q.s, /<p class="facit-rubrik">[^<]*\\\([^<]*\\\)/, id);
  }
  assert.deepEqual(niva, { 1: 7, 2: 2 });
  for (const id of ['5.868', '5.869', '5.871', '5.872', '5.874']) assert.match(qe(id).t, /<svg/, id);
  assert.equal(qe('5.867').rättSvar, 15000);
  assert.equal(qe('5.872').svarEnhet, '%');
  assert.equal(qe('5.875').rättSvar, 18);
  const ratt = (id) => qe(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('5.868'), 'Kran A har dubbelt så stor effekt som kran B');
  assert.equal(ratt('5.871'), 'Lampa B');
});

test('Fy1 friktion: 4.1434–4.1442, sex på nivå 1 och tre på nivå 2 (2026-12-08)', () => {
  const qf = (id) => FY1.find((x) => x.id === id && x.omr === 'friktion');
  const niva = { 1: 0, 2: 0 };
  for (let n = 1434; n <= 1442; n++) {
    const id = `4.${n}`;
    const q = qf(id);
    assert.ok(q, id);
    niva[q.traningsniva]++;
    assert.doesNotMatch(q.t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /9,82|Svara |Avrunda|[Vv]ågrät/, id);
    assert.match(q.s, /<p class="facit-rubrik">[^<]*\\\([^<]*\\\)/, id);
  }
  assert.deepEqual(niva, { 1: 6, 2: 3 });
  const familj = (f) => [...Array(9).keys()].map((i) => qf(`4.${1434 + i}`)).filter((q) => q.familj === f).length;
  assert.equal(familj('Rita krafter med friktion'), 3);
  assert.equal(familj('Friktion och Newtons andra lag'), 3);
  // Retardationen lagras avrundad så att g = 9,8, 9,81 och 9,82 godtas.
  assert.equal(qf('4.1441').rättSvar, 6.9);
  for (const g of [9.8, 9.81, 9.82]) assert.ok(Math.abs(0.70 * g - 6.9) < 0.05);
  assert.match(qf('4.1439').t, /<table class="data">/);
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('4.1436'), 'Noll');
  assert.equal(ratt('4.1437'), 'Framåt');
  assert.equal(ratt('4.1438'), 'Den är lika stor i båda lägena');
});

test('Fy1 lutande plan: 4.1443–4.1451, sex på nivå 1 och tre på nivå 2 (2026-12-08)', () => {
  const qf = (id) => FY1.find((x) => x.id === id && x.omr === 'lutande_plan');
  const niva = { 1: 0, 2: 0 };
  for (let n = 1443; n <= 1451; n++) {
    const id = `4.${n}`;
    const q = qf(id);
    assert.ok(q, id);
    niva[q.traningsniva]++;
    assert.match(q.t, /<svg/, id);
    assert.doesNotMatch(q.t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /9,82|Svara |Avrunda|[Vv]ågrät|Positiv riktning/, id);
    assert.match(q.s, /<p class="facit-rubrik">[^<]*\\\([^<]*\\\)/, id);
  }
  assert.deepEqual(niva, { 1: 6, 2: 3 });
  const familj = (f) => [...Array(9).keys()].map((i) => qf(`4.${1443 + i}`)).filter((q) => q.familj === f).length;
  assert.equal(familj('Glidning på lutande plan'), 4);
  assert.equal(familj('Vilofriktion och friktionsgräns på lutande plan'), 4);
  // Svar som inte beror på g, eller som lagras avrundat så att g = 9,81 och 9,82 ger samma svar.
  assert.equal(qf('4.1448').rättSvar, 2.0);
  assert.equal(qf('4.1448').svarEnhet, 'kN');
  for (const g of [9.81, 9.82]) assert.ok(Math.abs(1200 * g * Math.sin(Math.PI / 18) / 1000 - 2.0) < 0.05);
  assert.equal(qf('4.1451').rättSvar, 204.8);
  assert.match(qf('4.1451').t, /tyngden 250 N|tyngden 250 N/);
  assert.equal(qf('4.1443').alternativ.find((a) => a.ratt).txt, 'Lika stor');
});

test('Fy1 blandat rörelse och kraft: 4.1452–4.1460, sex på nivå 1 och tre på nivå 2 (2026-12-08)', () => {
  const qf = (id) => FY1.find((x) => x.id === id && x.omr === 'blandat_kraft');
  const niva = { 1: 0, 2: 0 };
  for (let n = 1452; n <= 1460; n++) {
    const id = `4.${n}`;
    const q = qf(id);
    assert.ok(q, id);
    niva[q.traningsniva]++;
    assert.doesNotMatch(q.t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /9,82|Svara |Avrunda|[Vv]ågrät|sammanlagd|från vila/, id);
    assert.match(q.s, /<p class="facit-rubrik">[^<]*\\\([^<]*\\\)/, id);
  }
  assert.deepEqual(niva, { 1: 6, 2: 3 });
  // Kran och raket lagras avrundade, så att g = 9,8, 9,81 och 9,82 ger samma svar.
  assert.equal(qf('4.1459').rättSvar, 20.6);
  assert.equal(qf('4.1460').rättSvar, 14.2);
  for (const g of [9.8, 9.81, 9.82]) {
    assert.ok(Math.abs(2000 * (g + 0.5) / 1000 - 20.6) < 0.05);
    assert.ok(Math.abs((12 - 0.5 * g) / 0.5 - 14.2) < 0.05);
  }
  assert.match(qf('4.1454').t, /<table class="data">/);
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('4.1452'), 'Den fortsätter med samma fart i samma riktning');
  assert.equal(ratt('4.1456'), 'Hälften så stor');
  assert.equal(ratt('4.1457'), 'Den är noll');
});

test('Fy1 parallellkoppling: 8.945–8.953, sex på nivå 1 och tre på nivå 2 (2026-12-08)', () => {
  const qf = (id) => FY1.find((x) => x.id === id && x.omr === 'parallellkoppling');
  const niva = { 1: 0, 2: 0 };
  for (let n = 945; n <= 953; n++) {
    const id = `8.${n}`;
    const q = qf(id);
    assert.ok(q, id);
    niva[q.traningsniva]++;
    assert.match(q.t, /<svg/, id);
    assert.doesNotMatch(q.t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /Svara |Avrunda|sammanlagd|kondensator/i, id);
    assert.match(q.s, /<p class="facit-rubrik">[^<]*\\\([^<]*\\\)/, id);
  }
  assert.deepEqual(niva, { 1: 6, 2: 3 });
  const familj = (f) => [...Array(9).keys()].map((i) => qf(`8.${945 + i}`)).filter((q) => q.familj === f).length;
  assert.equal(familj('Ersättningsresistans vid parallellkoppling'), 4);
  assert.equal(familj('Strömfördelning i parallellkoppling'), 5);
  // Svaren är unika i området, som de äldre testerna för området kräver.
  const alla = FY1.filter((x) => x.omr === 'parallellkoppling');
  for (let n = 945; n <= 953; n++) {
    const q = qf(`8.${n}`);
    if (typeof q.rättSvar !== 'number') continue;
    assert.deepEqual([...alla.filter((w) => w.id !== q.id && JSON.stringify(w.rättSvar) === JSON.stringify(q.rättSvar)).map((w) => w.id)], [], q.id);
  }
  assert.equal(qf('8.945').rättSvar, 18);
  assert.equal(qf('8.952').rättSvar, 48);
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('8.947'), 'Den minskar');
  assert.equal(ratt('8.949'), 'Genom resistorn på 10 Ω');
  assert.equal(ratt('8.950'), 'Den minskar');
});

// Gemensam kontroll för de tre omgångarna 2026-12-08 (ström, seriekoppling andra omgången, arbete).
function omgang(omr, prefix, fran, till, figurUtan, fordelning = { 1: 6, 2: 4 }) {
  const qf = (id) => FY1.find((x) => x.id === id && x.omr === omr);
  const niva = { 1: 0, 2: 0 };
  for (let n = fran; n <= till; n++) {
    const id = `${prefix}.${n}`;
    const q = qf(id);
    assert.ok(q, id);
    niva[q.traningsniva]++;
    if (!figurUtan.includes(id)) assert.match(q.t, /<svg/, id);
    assert.doesNotMatch(q.t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /Svara |Avrunda|sammanlagd|kondensator|F_\\parallel|F_\\perp/i, id);
    // Formeln i en rubrik krävs för räkneuppgifter. Flerval om begrepp förklaras med ord.
    if (q.svarstyp !== 'alternativ') assert.match(q.s, /<p class="facit-rubrik">[^<]*\\\([^<]*\\\)/, id);
    assert.equal(q.tillagd, 'mängdträning 2026-12-04', id);
  }
  assert.deepEqual(niva, fordelning);
  return qf;
}

test('Fy1 ström: 8.954–8.963, sex på nivå 1 och fyra på nivå 2 (2026-12-08)', () => {
  const qf = omgang('strom', 8, 954, 963, ['8.955']);
  assert.match(qf('8.955').t, /<table class="data">/);
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('8.954'), 'Laddningen 2,0 C passerar amperemetern varje sekund.');
  // Tabellen: laddning / tid för varje apparat. Hårtorken drar störst ström.
  const I = { Elvisp: 120 / 60, Hårtork: 1600 / 200, Brödrost: 900 / 300, Dammsugare: 1200 / 240 };
  assert.equal(ratt('8.955'), Object.entries(I).sort((a, b) => b[1] - a[1])[0][0]);
  assert.equal(qf('8.956').rättSvar, 120 * 15);
  near(qf('8.957').rättSvar, 2.6 / 13, 1e-12, '8.957');
  near(qf('8.958').rättSvar, 180 / 1.5, 1e-9, '8.958');
  near(qf('8.959').rättSvar, 0.26 + 0.10 + 0.45, 1e-12, '8.959');
  near(qf('8.960').rättSvar, 30 / 10 - 12 / 10, 1e-12, '8.960');
  near(qf('8.961').rättSvar, (10 / 5.0) * 20, 1e-12, '8.961');
  // Svaret godtas både med e = 1,60·10⁻¹⁹ och 1,602·10⁻¹⁹ C: båda ger 5,3 s med två värdesiffror.
  for (const e of [1.6e-19, 1.602e-19]) near(qf('8.962').rättSvar, (1.0e20 * e) / 3.0, 0.05, '8.962');
  assert.equal(qf('8.963').rättSvar, ((4000 - (300 * 6 + 20 * 18)) / 4000) * 100);
});

test('Fy1 seriekoppling: 8.964–8.973, andra omgången (2026-12-08)', () => {
  const qf = omgang('seriekoppling', 8, 964, 973, []);
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(qf('8.964').rättSvar, 10 * 3.6);
  assert.equal(ratt('8.965'), 'Den minskar');
  assert.equal(qf('8.966').rättSvar, 2200 + 470);
  assert.equal(qf('8.967').rättSvar, 8 + 8);
  assert.equal(qf('8.968').rättSvar, (3 * 28) / 4);
  near(qf('8.969').rättSvar, 12 / 2.4, 1e-12, '8.969');
  assert.equal(qf('8.969').svarVardesiffror, undefined);
  near(qf('8.970').rättSvar, 24 / (150 + 330), 1e-12, '8.970');
  near(qf('8.971').rättSvar, 12 / 0.125 - 56, 1e-9, '8.971');
  near(qf('8.972').rättSvar, (10 * 15) / (15 + 45), 1e-12, '8.972');
  near(qf('8.973').rättSvar, (9.0 - 3.0) / 0.2, 1e-9, '8.973');
});

test('Fy1 arbete: 5.876–5.885, Fx och Fy, tabell, F–s-diagram och lyft (2026-12-08)', () => {
  const qf = omgang('arbete', 5, 876, 885, ['5.877', '5.878']);
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  // Bara Fx längs rörelsen uträttar arbete.
  assert.equal(qf('5.876').rättSvar, 120 * 4.0);
  // Komposanterna står bara i figuren (rensning 2026-12-14: inga dubbla data i text och figur).
  assert.match(qf('5.876').t, /<tspan[^>]*>x<\/tspan> = 120 N/);
  assert.match(qf('5.876').t, /<tspan[^>]*>y<\/tspan> = 50 N/);
  assert.doesNotMatch(qf('5.876').t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /120|50/);
  assert.equal(qf('5.876').familj, 'Arbete när kraften lutar');
  assert.equal(ratt('5.877'), 'Bollen faller från ett bord till golvet.');
  const W = { Alva: 200 * 3, Bo: 100 * 7, Cleo: 300 * 2, Dani: 50 * 12 };
  assert.equal(ratt('5.878'), Object.entries(W).sort((a, b) => b[1] - a[1])[0][0]);
  // Svar med g = 9,8, 9,81 och 9,82 ger samma tal med två värdesiffror.
  for (const g of [9.8, 9.81, 9.82]) {
    near(qf('5.879').rättSvar, 0.15 * g * 3.0, 0.05, '5.879');
    near(qf('5.883').rättSvar, (60 * g * 18 * 0.17) / 1000, 0.05, '5.883');
    near(qf('5.884').rättSvar, 55e3 / (1250 * g), 0.05, '5.884');
  }
  assert.equal(qf('5.883').svarEnhet, 'kJ');
  assert.equal(qf('5.880').rättSvar, 1600 * 4.5);
  near(qf('5.881').rättSvar, 120 * 0.8, 1e-9, '5.881');
  near(qf('5.882').rättSvar, (180 * 0.5) / 2, 1e-12, '5.882');
  assert.equal(ratt('5.885'), 'Arbetet är lika stort i A och B.');
});

test('Fy1 fission: 9.905–9.912, fem på nivå 1 och tre på nivå 2 (2026-12-09)', () => {
  const qf = omgang('fission', 9, 905, 912, ['9.905'], { 1: 5, 2: 3 });
  assert.equal(qf('9.905').alternativ.find((a) => a.ratt).txt, 'Massan minskar totalt, och skillnaden frigörs som energi.');
  near(qf('9.906').rättSvar, 2e6 / 0.025, 1e-6, '9.906');
  near(qf('9.907').rättSvar, 0.040 * 5.0, 1e-12, '9.907');
  // E = mc² med c = 2,998·10⁸ och 3,00·10⁸ ger samma tre värdesiffror (1,08·10¹⁰ J).
  for (const c of [2.998e8, 3.00e8]) assert.equal((0.12e-6 * c * c / 1e10).toFixed(2), '1.08');
  near(qf('9.908').rättSvar, 0.12e-6 * 2.998e8 ** 2, 1, '9.908');
  // 30 MeV och inte 170 MeV: en värdesiffra av 170 blir 200, som är hela energin.
  near(qf('9.909').rättSvar, 0.15 * 200, 1e-9, '9.909');
  near(qf('9.910').rättSvar, (2000 * 0.035 * 8.2e10) / 3.6e6, 1e-3, '9.910');
  for (const e of [1.60e-19, 1.602e-19]) near(3.0e16 * 200e6 * e / 1e6, 0.96, 0.005, '9.911 e');
  assert.equal(qf('9.911').rättSvar, 0.96);
  assert.equal(qf('9.912').rättSvar, Math.ceil(Math.log2(1000)) + 1);
  assert.equal(qf('9.912').tolerans, 0);
});

test('Fy1 standardmodellen: 9.913–9.920, ingen nivå 3 (2026-12-09)', () => {
  const qf = omgang('standardmodellen', 9, 913, 920, ['9.917', '9.920'], { 1: 5, 2: 3 });
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('9.913'), '\\(-\\dfrac23e\\)');
  near(qf('9.914').rättSvar, 1777 / 106, 1e-12, '9.914');
  assert.equal(ratt('9.915'), '\\(+e\\)');
  assert.equal(ratt('9.916'), 'Generation 2');
  assert.match(qf('9.917').t, /<table class="data">/);
  assert.equal(ratt('9.918'), '\\(-e\\)');
  // 2Z + N = 20 uppkvarkar och Z + 2N = 19 nedkvarkar ger Z = 7 (kväve).
  const Z = (2 * 20 - 19) / 3;
  assert.equal(Z, 7);
  assert.equal(ratt('9.919'), 'Kväve');
  assert.equal(ratt('9.920'), 'Q och S');
  assert.ok(qf('9.913').t.match(/<svg/));
});

test('Fy1 fyra krafterna: 9.921–9.927 (2026-12-09)', () => {
  const qf = omgang('fyra_krafterna', 9, 921, 927, ['9.924'], { 1: 5, 2: 2 });
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('9.921'), 'Den elektromagnetiska kraften');
  assert.equal(qf('9.922').rättSvar, 230 * 100);
  assert.equal(qf('9.923').rättSvar, 15 / 3);
  assert.equal(ratt('9.924'), 'Gravitationen');
  // Dammkornen: Fe/Fg ≈ 3,5 med k, e och G ur formelsamlingen.
  const kvot = (8.99e9 * 1.602e-19 ** 2) / (6.674e-11 * 1e-18);
  near(kvot, 3.46, 0.01, '9.927');
  assert.match(ratt('9.927'), /bara några gånger större/);
});

test('Fy1 a–t-diagram: 3.946–3.953, nya frågeformer (2026-12-09)', () => {
  const qf = omgang('at_diagram', 3, 946, 953, ['3.949'], { 1: 3, 2: 5 });
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('3.946'), 'A');
  assert.equal(ratt('3.947'), 'A');
  // Två figurer i 3.946 och 3.947: grafen och de fyra små diagrammen.
  for (const id of ['3.946', '3.947']) assert.equal((qf(id).t.match(/<svg/g) || []).length, 2, id);
  near(qf('3.948').rättSvar, 250 * 0.080 * 3.6, 1e-9, '3.948');
  assert.equal(qf('3.948').svarEnhet, 'km/h');
  assert.match(qf('3.949').t, /<table class="data">/);
  near(qf('3.949').rättSvar, 2.0 * 3, 1e-12, '3.949');
  assert.equal(ratt('3.950'), '0–2 s');
  near(qf('3.951').rättSvar, (3 * 6) / 2, 1e-12, '3.951');
  assert.equal(ratt('3.952'), 'Farten minskar');
  // Fritt fall: g = 9,8, 9,81 och 9,82 ger 19,6 m/s med tre värdesiffror.
  for (const g of [9.8, 9.81, 9.82]) assert.equal((g * 2.0).toFixed(1), '19.6');
  assert.doesNotMatch(qf('3.953').t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /9[,.]8/);
});

test('Fy1 arkimedes: 6.776–6.785, sex på nivå 1 och fyra på nivå 2 (2026-12-09)', () => {
  const qf = omgang('arkimedes', 6, 776, 785, ['6.782']);
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  const g = 9.82;
  // 200 ml: g = 9,81 och 9,82 ger båda 1,96 N med tre värdesiffror.
  for (const gg of [9.81, 9.82]) assert.equal((1000 * 0.20e-3 * gg).toFixed(2), '1.96');
  near(qf('6.776').rättSvar, 1000 * 0.20e-3 * g, 1e-9, '6.776');
  near(qf('6.777').rättSvar, 0.060 * g, 1e-12, '6.777');
  assert.equal(ratt('6.778'), 'Lyftkraften är lika stor på alla tre');
  assert.match(ratt('6.779'), /^Den sjunker, eftersom tyngdkraften ökar/);
  near(qf('6.780').rättSvar, 2.6 + 1.9, 1e-12, '6.780');
  assert.match(ratt('6.781'), /^Djupare, eftersom sötvatten/);
  // Tabellen: tyngd delat med lyftkraft = föremålets densitet i förhållande till vattnets.
  const kvot = { 'Föremål A': 5.0 / 2.0, 'Föremål B': 4.0 / 0.5, 'Föremål C': 2.4 / 1.0 };
  assert.equal(ratt('6.782'), Object.entries(kvot).sort((a, b) => b[1] - a[1])[0][0]);
  assert.match(qf('6.782').t, /<table class="data">/);
  // Diagrammet: 6,0 N i luft och 4,5 N helt under vatten. Samma svar med g = 9,81 och 9,82.
  for (const gg of [9.81, 9.82]) near(qf('6.783').rättSvar, (1.5 / (1000 * gg)) * 1e6, 0.5, '6.783');
  const perBallong = 1.29 * 0.012 - (0.18 * 0.012 + 0.002);
  assert.equal(qf('6.784').rättSvar, Math.ceil(0.025 / perBallong));
  near(qf('6.785').rättSvar, 1000 * 0.18 - 3.0, 1e-9, '6.785');
  // Vattnets densitet står bara i kgInstruktion, inte i frågetexten.
  for (const id of ['6.776', '6.783', '6.785']) {
    assert.doesNotMatch(qf(id).t, /1000\s*kg\/m|1,00\s*g\/cm/, id);
    assert.match(qf(id).kgInstruktion || '', /1000 kg\/m³/, id);
  }
});

test('Fy1 gaslagen: 6.786–6.795, sex på nivå 1 och fyra på nivå 2 (2026-12-09)', () => {
  const qf = omgang('gaslagen', 6, 786, 795, ['6.788', '6.791']);
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  near(qf('6.786').rättSvar, 80 / (200 / 500), 1e-9, '6.786');
  assert.equal(ratt('6.787'), 'Diagram A');
  // 300 K = 27 °C, 20 °C = 293 K, 30 °C = 303 K, 290 K = 17 °C.
  const T = { 'Kort 1: 300 K': 300, 'Kort 2: 20 °C': 293, 'Kort 3: 30 °C': 303, 'Kort 4: 290 K': 290 };
  assert.equal(ratt('6.788'), Object.entries(T).sort((a, b) => b[1] - a[1])[0][0]);
  near(qf('6.789').rättSvar, (72 * 1.5) / 100, 1e-12, '6.789');
  assert.match(ratt('6.790'), /^Den krymper/);
  near(qf('6.791').rättSvar, (2.0 * 150) / 5.0, 1e-12, '6.791');
  assert.match(qf('6.791').t, /<table class="data">/);
  // 273 och 273,15 K samt R = 8,31 och 8,314 ger samma svar med tre värdesiffror.
  for (const k of [273, 273.15]) {
    assert.equal(((100 * (20 + k)) / (90 + k)).toFixed(1), '80.7');
    assert.equal((4.0 * (100 / 26) * ((-50 + k) / (15 + k))).toFixed(1), '11.9');
    for (const R of [8.31, 8.314]) assert.equal(Math.round((100e3 * 144) / (R * (20 + k)) / 10), 591);
  }
  near(qf('6.792').rättSvar, (100 * 293) / 363, 0.05, '6.792');
  near(qf('6.793').rättSvar, 4.0 * (100 / 26) * (223.15 / 288.15), 1e-9, '6.793');
  near(qf('6.794').rättSvar, 300 / 250, 1e-12, '6.794');
  near(qf('6.795').rättSvar, (100e3 * 8.0 * 6.0 * 3.0) / (8.314 * 293.15), 1e-6, '6.795');
  // R står inte i texten.
  assert.doesNotMatch(qf('6.795').t, /8[,.]31/);
});

test('Fy1 laddning: 8.974–8.983, sex på nivå 1 och fyra på nivå 2 (2026-12-09)', () => {
  const qf = omgang('laddning', 8, 974, 983, ['8.980', '8.983']);
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  const e = 1.602e-19;
  near(qf('8.974').rättSvar, (9 - 10) * e, 1e-30, '8.974');
  assert.equal(qf('8.975').rättSvar, 14 - 10);
  assert.match(ratt('8.976'), /^Positiv/);
  // e = 1,60·10⁻¹⁹ och 1,602·10⁻¹⁹ C ger samma svar med tre värdesiffror.
  for (const ee of [1.6e-19, 1.602e-19]) {
    assert.equal((0.40e-6 / ee / 1e12).toFixed(2), '2.50');
    assert.equal((0.40e-9 / ee / 1e9).toFixed(2), '2.50');
    assert.equal((8.0e-9 / ee / 2.7e23 / 1e-13).toFixed(2), '1.85');
  }
  near(qf('8.977').rättSvar, 0.40e-6 / e, 1, '8.977');
  assert.match(ratt('8.978'), /^Båda bladen har fått negativ/);
  assert.match(ratt('8.979'), /^Laddning leds bort/);
  // Bara 5,6·10⁻¹⁹ C ger inget heltal av elementarladdningar.
  const Q = { 'Droppe A': 3.2, 'Droppe B': 8.0, 'Droppe C': 5.6, 'Droppe D': 9.6 };
  const fel = Object.entries(Q).filter(([, q]) => Math.abs(q / 1.6 - Math.round(q / 1.6)) > 0.1).map(([n]) => n);
  assert.deepEqual(fel, [ratt('8.980')]);
  assert.equal(ratt('8.981'), 'Positiv');
  near(qf('8.982').rättSvar, 0.40e-9 / e, 1, '8.982');
  near(qf('8.983').rättSvar, 8.0e-9 / e / 2.7e23, 1e-18, '8.983');
  // Elementarladdningen står inte i texten.
  for (let n = 974; n <= 983; n++) assert.doesNotMatch(qf(`8.${n}`).t, /1[,.]60?2?\s*·\s*10⁻¹⁹/, `8.${n}`);
});

test('Fy1 fasändring: 7.278–7.287, sex på nivå 1 och fyra på nivå 2 (2026-12-09)', () => {
  const qf = omgang('fasandring', 7, 278, 287, ['7.283', '7.286']);
  const ratt = (id) => qf(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(qf('7.278').rättSvar, 55);
  assert.equal(ratt('7.279'), 'Pil 4');
  near(qf('7.280').rättSvar, 0.30 * 2260, 1e-9, '7.280');
  near(qf('7.281').rättSvar, 0.40 * 334, 1e-9, '7.281');
  assert.match(ratt('7.282'), /kondenserar/);
  // 8,2 kJ / 0,040 kg = 205 kJ/kg, närmast koppar i tabellen.
  const ls = { Bly: 23, Koppar: 205, Is: 334, Aluminium: 397 };
  assert.equal(ratt('7.283'), Object.entries(ls).sort((a, b) => Math.abs(a[1] - 8.2 / 0.040) - Math.abs(b[1] - 8.2 / 0.040))[0][0]);
  near(qf('7.284').rättSvar, (70 - 30) / 0.50, 1e-12, '7.284');
  // Nio isbitar räcker inte, tio gör det, även med c = 4,19 och l = 333.
  for (const [c, l] of [[4.18, 334], [4.19, 333]]) assert.equal(Math.ceil((c * 0.30 * 25) / (l * 0.010)), qf('7.285').rättSvar);
  assert.equal(qf('7.285').rättSvar, 10);
  near(qf('7.286').rättSvar, (500 * 1800) / 2260e3, 1e-12, '7.286');
  assert.match(ratt('7.287'), /^Kylmedlet tar upp energi/);
  // Smältvärme, ångbildningsvärme och specifik värmekapacitet står bara i kgInstruktion.
  for (const id of ['7.280', '7.281', '7.285', '7.286']) {
    assert.doesNotMatch(qf(id).t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /334|2260|4,18/, id);
    assert.match(qf(id).kgInstruktion || '', /kJ\/kg/, id);
  }
});

// Rensning 2026-12-14: inga tabellvärden eller konstanter i texten, och samma data står
// inte både i texten och i figuren. 9.813 behåller avståndsaxeln med flit.
test('Fy1 mängdträning: inga tabellvärden i texten och inga data dubbelt i text och figur (2026-12-14)', () => {
  const ENH = '(?:kg/m³|g/cm³|kJ/kg|kg|g|m³|cm³|dm³|ml|mL|liter|kPa|MPa|Pa|°C|K|N|µC|nC|C|kJ|MJ|J|min|s|h|W|kW|km/h|m/s|m|cm|mm|V|A|Ω|%|MeV|eV)';
  const TAL = new RegExp('(\\d+(?:[\\u00a0\\u202f ]\\d{3})*(?:,\\d+)?(?:·10[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)?)[\\u00a0\\u202f ]?(' + ENH + ')(?![A-Za-zåäö])', 'g');
  const KONST = /kg\/m³|g\/cm³|kJ\/kg|kJ\/\(kg|J\/\(kg|J\/\(mol|9[,.]8[12]?\s*(?:m\/s|N\/kg)|1[,.]60?2?\s*·\s*10⁻¹⁹|2[,.]998|6[,.]67\d*\s*·\s*10⁻¹¹|8[,.]31|8[,.]99|6[,.]02\d*\s*·\s*10²³|6[,.]626/;
  const ent = (x) => x.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
  const tal = (s) => new Set([...s.matchAll(TAL)].map((m) => m[1].replace(/[   ]/g, '') + m[2]));
  const kort = FY1.filter((x) => x.tillagd === 'mängdträning 2026-12-04');
  assert.ok(kort.length >= 600);
  const fel = [];
  for (const x of kort) {
    const svgs = x.t.match(/<svg[\s\S]*?<\/svg>/g) || [];
    const fig = svgs.map((s) => [...s.matchAll(/<(?:text|t[dh])[^>]*>([^<]*)<\/(?:text|t[dh])>/g)].map((m) => ent(m[1])).join(' | ')).join(' | ');
    const text = ent(x.t.replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' '));
    if (KONST.test(text + ' ' + fig)) fel.push(x.id + ' tabellvärde');
    const f = tal(fig);
    const dubbel = [...tal(text)].filter((v) => f.has(v));
    if (dubbel.length && x.id !== '9.813') fel.push(x.id + ' dubbelt ' + dubbel.join(','));
  }
  assert.deepEqual(fel, []);
  // Densiteterna och smältvärmena ligger i kgInstruktion.
  assert.match(FY1.find((x) => x.id === '6.784').kgInstruktion, /1,29 kg\/m³.*0,18 kg\/m³/);
  assert.match(FY1.find((x) => x.id === '7.283').kgInstruktion, /205 kJ\/kg för koppar/);
  // 3.944: v0 = 8,0 m/s ger h = v0²/(2g) ≈ 3,3 m.
  near(FY1.find((x) => x.id === '3.944').rättSvar, 8.0 ** 2 / (2 * 9.82), 1e-9, '3.944');
});
