'use strict';
/*
 * Kvalitetslyftet fas 4 (2026-12-16): handskriven återkoppling i de nio Ma1-flervalskort som saknade kommentarer.
 * Bygg: tools/bygg-ma1-aterkoppling-2026-12-16.py. Logg: agent/KVALITETSLYFT_FAS4_MA1_2026-12-16.md.
 * Webbläsarkontroll: KURS=ma1 BANKFIL=uppgifterma1.js KORT=<korten nedan> tools/kvalitetslyft-fas4-fy1-2026-12-16.browser.cjs.
 */
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma1.js'), 'utf8'), c);
const BANK = JSON.parse(JSON.stringify(c.window.BANKMA1));
const ren = (s) => String(s || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
const GENERISK = /^(pröva sambandet för de givna villkoren|(se|jämför med) förklaringen i facit|det är tvärtom|rätt|fel|detta stämmer)\.?$/i;

/* Kort-id → det rätta alternativet (rättningen ska vara oförändrad). */
const RATT = {
  '2.653': '\\(s=6{,}0-0{,}08t\\)',
  '2.656': '\\(2{,}35\\le m\\lt2{,}45\\)',
  '2.657': '12,25 cm²',
  '2.659': '\\(4{,}5\\le x\\le7\\)',
  '0.1391': 'Bok',
  '0.1398': 'Provbit C',
  '2.647': '\\(L=160\\cdot\\left(\\dfrac{1}{2}\\right)^{t/2}\\)',
  '7.798': '3:1',
  '7.799': '1:80',
};
const uppgift = (id) => {
  const q = BANK.find((x) => x.id === id);
  assert.ok(q, id);
  return q;
};

test('9 kort: varje alternativ har en egen kommentar, ingen är generisk', () => {
  const alla = new Set();
  for (const id of Object.keys(RATT)) {
    const q = uppgift(id);
    assert.equal(q.svarstyp, 'alternativ', id);
    for (const a of q.alternativ) {
      const k = ren(a.kommentar);
      assert.ok(k.length >= 60, `${id}: för kort kommentar till ”${a.txt}”`);
      assert.doesNotMatch(k, GENERISK, `${id}: ${a.txt}`);
      assert.doesNotMatch(k, /förklaringen i facit/i, `${id}: ${a.txt}`);
      assert.ok(!alla.has(k), `${id}: samma kommentar finns redan`);
      alla.add(k);
    }
  }
});

test('rättningen är oförändrad: samma rätta alternativ och samma rättSvar', () => {
  for (const [id, ratt] of Object.entries(RATT)) {
    const q = uppgift(id);
    assert.deepEqual(q.alternativ.filter((a) => a.ratt).map((a) => a.txt), [ratt], id);
    assert.ok(q.alternativ.length >= 3, id);
    assert.equal(q.rättSvar ?? ratt, ratt, id);
  }
});

test('Ma1 har inga felaktiga alternativ utan kommentar i spelbara kort', () => {
  for (const q of BANK) {
    if (q.spel === false) continue;
    for (const d of [q, ...(q.spelDelar || [])]) {
      if (!Array.isArray(d.alternativ)) continue;
      for (const a of d.alternativ) if (!a.ratt) assert.ok(ren(a.kommentar), `${q.id}${d === q ? '' : d.etikett}: ”${a.txt}” saknar kommentar`);
    }
  }
});

test('kommentarerna utgår från tankefelet i just det svaret (stickprov)', () => {
  const k = (id, txt) => ren(uppgift(id).alternativ.find((a) => a.txt === txt).kommentar);
  assert.match(k('2.653', '\\(s=8{,}4-0{,}08t\\)'), /första avläsningen/);
  assert.match(k('2.653', '\\(s=6{,}0-0{,}8t\\)'), /\\d?frac\{2\{,\}4\}\{30\}=0\{,\}08/);
  // Ändrad 2026-12-16 (dubbla förklaringar): felkommentaren upprepar inte längre avrundningen, som den rätta förklarar.
  assert.match(k('2.656', '\\(2{,}35\\le m\\le2{,}45\\)'), /kan inte visas både som 2,4 kg och som 2,5 kg/);
  assert.match(k('2.657', '0,81 cm²'), /9 mm/);
  assert.match(k('2.657', '146,41 cm²'), /121 mm/);
  assert.match(k('2.659', '\\(4{,}5\\le x\\le9\\)'), /9 − 9 = 0/);
  assert.match(k('0.1391', 'Ek'), /50 kr/);
  assert.match(k('0.1391', 'Ek'), /=15\\\) kr\/kg.*=16\\\) kr\/kg/);
  assert.match(k('0.1398', 'Provbit D'), /\\d?frac\{8\}\{16\}=0\{,\}5/);
  assert.match(k('2.647', '\\(L=160-40t\\)'), /kvoten som är konstant/);
  assert.match(k('7.798', '2:1'), /54 − 18 = 36/);
  assert.match(k('7.799', '1:50'), /=24\\\) cm/);
});
