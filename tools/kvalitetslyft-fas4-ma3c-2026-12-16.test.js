'use strict';
/*
 * Kvalitetslyftet fas 4 (2026-12-16): handskriven återkoppling i de sju Ma3c-flervalskort som saknade kommentarer.
 * Bygg: tools/bygg-ma3c-aterkoppling-2026-12-16.py. Logg: agent/KVALITETSLYFT_FAS4_MA3C_2026-12-16.md.
 * Webbläsarkontroll: KURS=mato1 BANKFIL=uppgiftermato1.js KORT=<korten nedan>
 * tools/kvalitetslyft-fas4-fy1-2026-12-16.browser.cjs.
 */
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const BANK = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const ren = (s) => String(s || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
const GENERISK = /^(pröva sambandet för de givna villkoren|(se|jämför med) förklaringen i facit|det är tvärtom|rätt|fel|detta stämmer)\.?$/i;

/* Kort-id → det rätta alternativet. Ingen av uppgifterna har rättSvar; rättningen sker på ratt-flaggan. */
const RATT = {
  '1.164': 'Den kan vara 19,7 mm eller 20,3 mm.',
  '2.415b': 'Efter fyra timmar, eftersom 640 biljetter är fler än antalet platser.',
  '2.770': 'Modellen ger till slut en temperatur under rumstemperaturen.',
  '3.912': 'Klockan 12.00.',
  '3.1027': 'Den energi som laddstolpen levererar under de två första timmarna.',
  '3.1115': 'Klockan 10.06.',
  '3.1026': 'Att temperaturen fortsätter att öka med 2 °C per minut.',
};

function kort(kid) {
  const hel = BANK.find((x) => x.id === kid);
  if (hel) return { q: hel, d: hel };
  const uid = kid.replace(/[a-z]$/, '');
  const q = BANK.find((x) => x.id === uid);
  assert.ok(q, uid);
  const d = q.spelDelar.find((x) => uid + x.etikett === kid);
  assert.ok(d, kid);
  return { q, d };
}

test('7 kort: varje alternativ har en egen kommentar, ingen är generisk eller tillskriver eleven en tankegång', () => {
  const alla = new Set();
  for (const kid of Object.keys(RATT)) {
    const { q } = kort(kid);
    assert.ok(q.kurs.includes('1c'), `${kid} ska höra till Ma3c`);
    for (const a of kort(kid).d.alternativ) {
      const k = ren(a.kommentar);
      assert.ok(k.length >= 60, `${kid}: för kort kommentar till ”${a.txt}”`);
      assert.doesNotMatch(k, GENERISK, `${kid}: ${a.txt}`);
      assert.doesNotMatch(k, /\b(du har|du har nog|du tror)\b/i, `${kid}: ${a.txt}`);
      assert.ok(!alla.has(k), `${kid}: samma kommentar finns redan`);
      alla.add(k);
    }
  }
});

test('rättningen är oförändrad: samma rätta alternativ, inget rättSvar', () => {
  for (const [kid, ratt] of Object.entries(RATT)) {
    const { d } = kort(kid);
    assert.deepEqual(d.alternativ.filter((a) => a.ratt).map((a) => a.txt), [ratt], kid);
    assert.equal(d.rättSvar ?? null, null, kid);
    assert.equal(d.alternativ.length >= 3, true, kid);
  }
});

test('Ma3b/Ma3c-banken har inga felaktiga alternativ utan kommentar i spelbara kort', () => {
  for (const q of BANK) {
    if (q.spel === false) continue;
    for (const d of [q, ...(q.spelDelar || [])]) {
      if (!Array.isArray(d.alternativ)) continue;
      for (const a of d.alternativ) if (!a.ratt) assert.ok(ren(a.kommentar), `${q.id}${d === q ? '' : d.etikett}: ”${a.txt}” saknar kommentar`);
    }
  }
});

test('kommentarerna utgår från felet i just det svaret (stickprov)', () => {
  const k = (kid, txt) => ren(kort(kid).d.alternativ.find((a) => a.txt === txt).kommentar);
  assert.match(k('1.164', 'Den kan vara vilket värde som helst mellan 19,7 mm och 20,3 mm.'), /exakt 0,3/);
  assert.match(k('2.415b', 'Efter tre timmar, eftersom 320 biljetter är fler än hälften av platserna.'), /fullt möjligt/);
  assert.match(k('2.770', 'Teet når 0 °C redan efter 20 minuter enligt modellen.'), /approx29/);
  assert.match(k('3.912', 'Klockan 05.00.'), /efter 07\.00, inte klockan 5/);
  assert.match(k('3.912', 'Klockan 16.00.'), /420-240=180/);
  assert.match(k('3.1027', 'Laddstolpens medeleffekt under de två första timmarna.'), /delas med tiden/);
  assert.match(k('3.1115', 'Klockan 10.18.'), /antalet liter, inte antalet minuter/);
  assert.match(k('3.1026', 'Att temperaturen ökar med 2 % varje minut.'), /exponentiell/);
});

test('1.164 har ett helt absolutbelopp i frågan, inte styckebrytningar (tools/bygg-ma3c-absolutbelopp-1-164-2026-12-16.py)', () => {
  const t = kort('1.164').q.t;
  assert.ok(t.includes('\\(d=|x-20|\\)'), t);
  assert.doesNotMatch(t, /\\\(d=<\/p>/);
});
