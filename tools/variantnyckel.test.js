'use strict';
/* Tester för variantnyckeln och mallserielistan (kvalitetslyftet fas 1, 2026-12-16).
   Kör: node --test tools/variantnyckel.test.js */
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const V = require('./variantnyckel.js');

const ROT = path.resolve(__dirname, '..');
const KG = path.resolve(ROT, '..', 'kunskapsgymmet');
const BANKFILER = ['uppgifter.js', 'uppgifter2.js', 'uppgifterma1.js', 'uppgifterma2.js', 'uppgiftermato1.js', 'uppgiftermato2.js', 'uppgiftermatf1.js', 'uppgifterai.js'];
function lasBank(fil) {
  const sb = { window: {} };
  vm.createContext(sb);
  new vm.Script(fs.readFileSync(fil, 'utf8'), { filename: fil }).runInContext(sb, { timeout: 30000 });
  return sb.window[Object.keys(sb.window).find((k) => /^BANK/i.test(k) && Array.isArray(sb.window[k]))];
}

/* Ma1 3.459–3.463 som de såg ut 2026-12-16 (samma text med nya tal). */
const KPI = (pris, fore, nu) => `<p>En vara kostade ${pris} kr när KPI var ${fore}. Nu är KPI ${nu}. Vad borde varan kosta nu om priset har följt KPI?</p>`;

test('mallen ersätter tal, även med tusentalsavgränsare och LaTeX-decimaler', () => {
  assert.equal(V.mall('<p>En vara kostade 250 kr.</p>'), 'en vara kostade # kr.');
  for (const tal of ['1 200', '1 200', '1&nbsp;200', '1 200', '12,5', '12.5'])
    assert.equal(V.mall(`<p>Pris ${tal} kr</p>`), 'pris # kr', tal);
  assert.equal(V.mall('\\(1{,}5\\cdot 10^{3}\\)'), V.mall('\\(2{,}75\\cdot 10^{4}\\)'));
  assert.equal(V.mall('\\(1\\,200\\)'), V.mall('\\(85\\)'));
  assert.equal(V.mall('<svg viewBox="0 0 1 1"><text>3</text></svg><p>Läs av</p>'), '[figur] läs av');
  // Versaler i början av en mening skiljer inte två varianter åt.
  assert.equal(V.mall('<p>Beräkna 3 + 4.</p>'), V.mall('<p>beräkna 7 + 1.</p>'));
});

test('KPI-uppgifterna 3.459–3.463 får samma nyckel, en omskriven variant en annan', () => {
  const nycklar = [KPI(250, 100, 118), KPI(480, 160, 200), KPI(36, 120, 150), KPI('1 200', 300, 325), KPI(75, 250, 330)].map(V.nyckel);
  assert.equal(new Set(nycklar).size, 1);
  assert.match(nycklar[0], /^v1-[0-9a-z]+$/);
  const baklanges = '<p>Ett årskort kostar nu 600 kr. Priset har följt KPI, som stigit från 160 till 200. Vad kostade kortet före höjningen?</p>';
  assert.notEqual(V.nyckel(baklanges), nycklar[0]);
  // Deterministisk: samma text ger alltid samma nyckel (sparad elevhistorik i fas 3 kan bero på den).
  assert.equal(V.nyckel(KPI(250, 100, 118)), 'v1-' + V.cyrb53(V.mall(KPI(250, 100, 118))).toString(36));
});

test('användarens metod och variantnyckeln skiljer sig bara i talnormaliseringen', () => {
  const bank = [['1', 250, 100, 118], ['2', 480, 160, 200], ['3', '1 200', 300, 325]].map(([id, a, b, c]) => ({ id, omr: 'index', t: KPI(a, b, c) }));
  assert.equal(V.mallserier(bank).length, 1);
  // "1 200" blir två tal i användarens metod, så den hittar bara två likadana och ingen serie.
  assert.equal(V.mallserier(bank, { metod: 'anvandare' }).length, 0);
  assert.equal(V.mallserier(bank.slice(0, 2).concat({ id: '4', omr: 'index', t: KPI(36, 120, 150) }), { metod: 'anvandare' }).length, 1);
});

test('spelkort följer Kunskapsgymmets kort-id och kortets text', () => {
  const u = { id: '8.5', t: '<p>Hela</p>', spelDelning: 'deluppgifter', spelIntro: '<p>Intro</p>', traningsniva: [1, 2, 3],
    spelDelar: [{ etikett: 'a', fraga: '<p>A?</p>' }, { etikett: 'b', t: '<p>Eget kort</p>', traningsniva: 4 }, { etikett: 'c', fraga: '<p>C?</p>', spel: false }] };
  const k = V.spelkort(u);
  assert.deepEqual(k.map((x) => x.kortId), ['8.5a', '8.5b']);
  assert.equal(k[0].html, '<p>Intro</p><div class="spel-en-del"><p>A?</p></div>');
  assert.equal(k[1].html, '<p>Eget kort</p>');
  assert.deepEqual(k.map((x) => x.traningsniva), [1, 4]);
  // En ensam del visas som hela uppgiften, utom med visaSomDelkort.
  const ensam = { id: '1.1', t: '<p>Hela</p>', spelDelning: 'deluppgifter', spelIntro: 'I', spelDelar: [{ fraga: 'F' }] };
  assert.deepEqual(V.spelkort(ensam).map((x) => x.kortId), ['1.1']);
  assert.deepEqual(V.spelkort({ ...ensam, visaSomDelkort: true }).map((x) => x.kortId), ['1.1a']);
  assert.deepEqual(V.spelkort({ id: '2', t: 'x' }).map((x) => x.kortId), ['2']);
});

test('kortserier räknar inte delkort i samma uppgift som varianter av varandra', () => {
  const u = (id, n) => ({ id, omr: 'o', t: 'x', spelDelning: 'deluppgifter', spelIntro: '<p>Intro</p>', spelDelar: [{ fraga: `<p>Lös ${n}x = ${n + 1}</p>` }, { fraga: `<p>Lös ${n}x = ${n + 2}</p>` }] });
  assert.equal(V.kortserier([u('1', 2), u('2', 3)]).length, 0);
  const tre = V.kortserier([u('1', 2), u('2', 3), u('3', 4)]);
  assert.equal(tre.length, 1);
  assert.equal(tre[0].kort.length, 6);
});

test('inledningen maskerar matematik och tal', () => {
  assert.deepEqual(V.inledning('<p>För funktionen \\(f\\) gäller att \\(f(x)=x^2\\).</p>'), ['för', 'funktionen', '§', 'gäller']);
  assert.deepEqual(V.inledning('<p>Ett lån på 120 000 kr amorteras.</p>'), ['ett', 'lån', 'på', '#']);
});

test('alla kort i alla banker får en nyckel och mallserierna håller sig inom ett område', () => {
  for (const fil of BANKFILER) {
    const bank = lasBank(path.join(ROT, fil));
    for (const u of bank) for (const k of V.spelkort(u)) assert.match(V.nyckel(k.html), /^v1-[0-9a-z]+$/, `${fil} ${k.kortId}`);
    for (const g of V.mallserier(bank)) {
      assert.ok(g.uppgifter.length >= 3, `${fil} ${g.omr}`);
      assert.equal(new Set(g.uppgifter.map((u) => u.omr)).size, 1);
      assert.equal(new Set(g.uppgifter.map((u) => V.nyckel(u.t))).size, 1, `${fil} ${g.omr}: samma mall ska ge samma nyckel`);
    }
  }
});

test('spelkort ger samma kort som Kunskapsgymmets expandGameTask', { skip: !fs.existsSync(path.join(KG, 'index.html')) && 'kunskapsgymmet saknas bredvid Uppgiftslabbet' }, () => {
  const html = fs.readFileSync(path.join(KG, 'index.html'), 'utf8');
  const hamta = (namn) => {
    const i = html.indexOf(`function ${namn}(`); assert.ok(i >= 0, namn);
    let d = 0;
    for (let k = html.indexOf('{', i); k < html.length; k++) { if (html[k] === '{') d++; else if (html[k] === '}' && --d === 0) return html.slice(i, k + 1); }
    throw new Error(namn);
  };
  const sb = {}; vm.createContext(sb);
  vm.runInContext(`${hamta('metadataForDel')}\n${hamta('expandGameTask')}\nthis.expand = expandGameTask;`, sb);
  let antal = 0;
  for (const fil of BANKFILER) {
    if (!fs.existsSync(path.join(KG, fil))) continue;
    for (const u of lasBank(path.join(KG, fil))) {
      if (u.spel === false) continue;
      const kg = sb.expand(u), vk = V.spelkort(u);
      antal += kg.length;
      assert.equal(JSON.stringify(vk.map((k) => [k.kortId, k.html, k.traningsniva])), JSON.stringify(kg.map((q) => [String(q.id), q.t, q.traningsniva])), `${fil} ${u.id}`);
    }
  }
  assert.ok(antal > 10000);
});

test('mallserielistan byggs utan fel och listar bara grupper om minst tre', () => {
  const { bygg } = require('./bygg-mallserier.js');
  const filer = bygg();
  assert.deepEqual(Object.keys(filer).sort(), ['aterkoppling.json', 'aterkoppling.md', 'mallserier.json', 'mallserier.md']);
  const j = JSON.parse(filer['mallserier.json']);
  assert.equal(j.variantnyckelVersion, V.VERSION);
  for (const b of j.banker) {
    for (const g of b.mallserier) assert.ok(g.id.length >= 3);
    for (const g of b.kortserier) assert.ok(g.antalUppgifter >= 3);
  }
  assert.match(filer['mallserier.md'], /## Sammanfattning/);
});
