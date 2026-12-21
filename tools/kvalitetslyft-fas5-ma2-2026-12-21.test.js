'use strict';
// Kvalitetslyftet fas 5 i Ma2c (2026-12-21). Logg: agent/KVALITETSLYFT_FAS5_MA2_2026-12-21.md.
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const c = {window: {}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../uppgifterma2.js'), 'utf8'), c);
const bank = JSON.parse(JSON.stringify(c.window.BANKMA2));
const id = x => bank.find(q => q.id === x);
const utanSvg = h => String(h || '').replace(/<svg[\s\S]*?<\/svg>/g, '');

// Gemensamma krav på ett granskat facit: rubrik i varje steg, svarsrad och inga ⇒-kedjor eller \[…\]. med punkt.
function granskat(q) {
  for (const d of [q, ...(q.spelDelar || [])]) {
    const s = d.s || '';
    assert.match(s, /<strong>Svar:<\/strong>/, q.id);
    assert.doesNotMatch(s, /\\Rightarrow|\\Leftrightarrow|\\qquad|&[lg]t;|\\\]\.<\/div>/, q.id);
    assert.equal((s.match(/<li>/g) || []).length, (s.match(/<li><p class="facit-rubrik">/g) || []).length, q.id);
  }
  for (const d of q.spelDelar || []) assert.ok(d.ledtrad && d.ledtrad.length > 10, `${q.id}${d.etikett} saknar ledtråd`);
}

test('rata_linjens_ekvation (1.10–1.349): rubriker, egna ledtrådar och delfacit som inte avslöjar nästa del', () => {
  const ids = ['1.10', '1.17', '1.18', '1.54', '1.57', '1.58', '1.66', '1.71', '1.73', '1.90', '1.102', '1.103',
    '1.113', '1.132', '1.197', '1.316', '1.317', '1.347', '1.348', '1.349'];
  const generisk = 'Utgå från vad riktningskoefficienten och skärningen med y-axeln berättar om linjen.';
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'rata_linjens_ekvation', x);
    granskat(q);
    assert.ok(!q.ledtrad.includes(generisk), x);
    assert.doesNotMatch(utanSvg(q.t), /&[lg]t;/, x);
  }
  // Delfacit a) läser inte av punkten där linjen skär y-axeln, eftersom det är svaret på b).
  assert.doesNotMatch(id('1.18').spelDelar[0].s, /\(0,4\)/);
  assert.doesNotMatch(id('1.57').spelDelar[0].s, /\(0,-2\)/);
  assert.doesNotMatch(id('1.103').spelDelar[0].s, /\(0,3\)/);
  // Linjen i 1.10 heter L, inte m.
  assert.match(id('1.10').t, />L<\/text>/);
  assert.doesNotMatch(id('1.10').t, />m<\/text>/);
  // Flervalet 1.66 har en egen kommentar till varje fel graf.
  const kom = id('1.66').alternativ.filter(a => !a.ratt).map(a => a.kommentar);
  assert.equal(new Set(kom).size, 3);
  // Svaren är oförändrade.
  assert.deepEqual(id('1.18').rättSvar, [-2, 4, 2]);
  assert.equal(id('1.17').rättSvar, '1/2');
  assert.ok(Math.abs(id('1.349').rättSvar + 2 / 3) < 1e-12);
});
