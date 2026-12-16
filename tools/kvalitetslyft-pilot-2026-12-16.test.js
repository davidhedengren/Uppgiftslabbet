// Kvalitetslyftet fas 1, pilotprov (användarbeslut 2026-12-16): två mallserier omgjorda för hand.
// Ma1 3.459–3.463 (KPI) och Ma3c 3.877, 3.888, 3.971, 3.980, 3.1055 (dammen).
// Bygg: tools/bygg-pilot-kpi-damm-2026-12-16.py. Logg: agent/KVALITETSLYFT_PILOT_2026-12-16.md.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const vm = require('vm');
const path = require('path');
const V = require('./variantnyckel.js');

function las(fil, namn) {
  const c = { window: {} };
  vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'), c);
  return JSON.parse(JSON.stringify(c.window[namn]));
}
const ma1 = las('uppgifterma1.js', 'BANKMA1');
const mato1 = las('uppgiftermato1.js', 'BANKMATO1');
const KPI = ['3.459', '3.460', '3.461', '3.462', '3.463'];
const DAMM = ['3.877', '3.888', '3.971', '3.980', '3.1055'];
const hitta = (bank, id) => {
  const q = bank.find((x) => x.id === id);
  assert.ok(q, id);
  return q;
};
const kpi = KPI.map((id) => hitta(ma1, id));
const damm = DAMM.map((id) => hitta(mato1, id));
const alla = kpi.concat(damm);

test('pilotuppgifterna står kvar med samma id, område och markering', () => {
  for (const q of kpi) assert.equal(q.omr, 'index', q.id);
  for (const q of damm) assert.equal(q.omr, 'extrempunkter', q.id);
  for (const q of alla) {
    assert.equal(q.ändrad, 'kvalitetslyft pilot 2026-12-16', q.id);
    assert.equal(q.niva, 'E', q.id);
    assert.equal(q.traningsniva, 2, q.id);
  }
});

test('ingen gemensam textmall: inledningarna skiljer sig åt', () => {
  for (const grupp of [kpi, damm]) {
    const mallar = grupp.map((q) => V.anvandarmall(q.t));
    assert.equal(new Set(mallar).size, grupp.length);
    const inl = grupp.map((q) => V.inledning(q.t));
    assert.equal(new Set(inl).size, grupp.length, inl.join(' | '));
  }
});

test('mallserielistan har inte längre KPI- eller dammserien', () => {
  for (const [bank, ids] of [[ma1, KPI], [mato1, DAMM]]) {
    for (const metod of ['anvandare', 'nyckel']) {
      for (const g of V.mallserier(bank, { metod })) {
        const traff = g.uppgifter.map((u) => u.id).filter((id) => ids.includes(id));
        assert.ok(traff.length < 2, `${metod}: ${traff.join(', ')}`);
      }
    }
  }
});

test('KPI: rätt svar räknat ur texten', () => {
  const r = (id) => hitta(ma1, id).rättSvar;
  assert.equal(r('3.459'), 250 * 118 / 100);
  assert.equal(r('3.460'), 2500 * 160 / 200);
  assert.equal(r('3.462'), 680 - 600 * 325 / 300);
  assert.equal(r('3.463'), 5000 * 330 / 250);
  for (const id of ['3.459', '3.460', '3.462', '3.463']) {
    assert.equal(hitta(ma1, id).svarEnhet, 'kr', id);
    assert.equal(hitta(ma1, id).tolerans, 0, id);
  }
  // 3.461: 120/96 = 1,25 och 150/120 = 1,25, så lunchen har följt KPI och Ali har fel.
  const q = hitta(ma1, '3.461');
  assert.equal(120 / 96, 150 / 120);
  assert.equal(q.svarstyp, 'alternativ');
  assert.equal(q.alternativ.filter((a) => a.ratt).length, 1);
  for (const a of q.alternativ.filter((x) => !x.ratt)) assert.ok(a.kommentar && a.kommentar.length > 20, a.txt);
  assert.match(q.t, /Motivera\./);
});

test('dammen: rimliga storlekar och rätt svar', () => {
  // Ingen ändring per dygn (gamla serien gav 28,8 m på ett dygn) och inga meter per timme.
  for (const q of damm) {
    assert.doesNotMatch(q.t, /\/dygn|per dygn|(?<![cm])m\/h|\bm per timme/, q.id);
    assert.match(q.t, /(?:cm|mm)\/h/, q.id);
  }
  const andring = (a, b, T) => T ** 3 / 3 - (a + b) * T ** 2 / 2 + a * b * T;
  assert.equal(andring(3, 4, 6), 18); // +18 cm på sex timmar
  assert.equal(andring(6, 9, 12), 144); // +144 mm
  assert.equal(andring(3, 9, 12), 36);
  assert.equal(andring(8, 9, 12), 216);
  assert.equal(hitta(mato1, '3.877').rättSvar, 4);
  assert.deepEqual(hitta(mato1, '3.888').rättSvar, [6, 9]);
  assert.equal(hitta(mato1, '3.888').svarstyp, 'flera_delar');
  assert.deepEqual(hitta(mato1, '3.888').svarFormat, ['numeriskt', 'numeriskt']);
  assert.equal(hitta(mato1, '3.971').rättSvar, 3);
  assert.equal(hitta(mato1, '3.980').rättSvar, '21.00');
  const k = hitta(mato1, '3.1055');
  assert.equal(k.svarstyp, 'alternativ');
  assert.equal(k.alternativ.filter((a) => a.ratt).length, 1);
});

test('3.971: kurvan i figuren går att tolka (inga hårda mellanslag i taggar)', () => {
  const q = hitta(mato1, '3.971');
  const pl = q.t.match(/<polyline points="([^"]+)"/);
  assert.ok(pl);
  assert.doesNotMatch(pl[1], / /);
  const pkt = pl[1].split(' ').map((p) => p.split(',').map(Number));
  assert.ok(pkt.length > 100 && pkt.every((p) => p.length === 2 && p.every(Number.isFinite)));
  for (const q2 of alla) {
    for (const tagg of (q2.t + q2.s).match(/<[^>]*>/g) || []) assert.doesNotMatch(tagg, / /, q2.id);
  }
});

test('facit har steglista och svarsrad, ledtråden avslöjar inte svaret', () => {
  for (const q of alla) {
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-svar/, q.id);
    assert.ok(q.ledtrad && q.ledtrad.length > 20, q.id);
  }
  assert.doesNotMatch(hitta(ma1, '3.459').ledtrad, /295/);
  assert.doesNotMatch(hitta(mato1, '3.971').ledtrad, /\bt\s*=\s*3\b/);
});
