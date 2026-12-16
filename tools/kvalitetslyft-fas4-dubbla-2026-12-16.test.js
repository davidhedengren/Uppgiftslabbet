'use strict';
/*
 * Fas 4, dubbla förklaringar (2026-12-16, tools/bygg-dubbla-forklaringar-2026-12-16.py).
 * När eleven väljer fel visar Kunskapsgymmet felkommentaren och den rätta kommentaren. I de handgranskade korten
 * ska de inte vara identiska, inte dela en hel mening och inte till största delen bestå av samma ord.
 * Den rätta kommentaren ska kunna stå ensam (den visas också vid rätt svar).
 *
 *   node --test tools/kvalitetslyft-fas4-dubbla-2026-12-16.test.js
 */
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const ROT = path.resolve(__dirname, '..');
const KORT = {
  'uppgifter.js': ['9.197', '8.623', '8.76c', '8.942', '9.283', '5.725', '8.46b', '9.56c', '8.126a', '7.11', '9.33b',
    '4.1052', '8.547', '8.892', '8.965', '8.949', '8.891', '8.300', '8.301'],
  'uppgifterma1.js': ['5.97a', '5.97b', '2.656'],
  'uppgiftermato1.js': ['1.164'],
};

function bank(fil) {
  const ctx = { window: {} };
  vm.runInNewContext(fs.readFileSync(path.join(ROT, fil), 'utf8'), ctx);
  return Object.values(ctx.window).find(Array.isArray);
}
const ren = (s) => String(s || '').replace(/<[^>]+>/g, ' ').replace(/\\[()[\]]/g, ' ').replace(/\s+/g, ' ').trim();
const meningar = (s) => ren(s).split(/(?<=[.!?])\s+/).map((m) => m.toLowerCase().replace(/[.!?]$/, '').trim())
  .filter((m) => m.split(' ').length >= 5);
const STOPP = new Set('och att det den som med för till från inte eller men när där hur vad också därför eftersom samma blir bara finns'.split(' '));
const ord = (s) => new Set(ren(s).toLowerCase().split(/[^a-zåäöéü0-9{},]+/).filter((w) => w.length >= 4 && !STOPP.has(w)));

function alternativ(b, kid) {
  const q = b.find((x) => x.id === kid);
  if (q) return q.alternativ;
  const u = b.find((x) => x.id === kid.slice(0, -1));
  return u.spelDelar.find((d) => d.etikett === kid.slice(-1)).alternativ;
}

for (const [fil, kort] of Object.entries(KORT)) {
  const b = bank(fil);
  test(`${fil}: felkommentar och rätt kommentar säger inte samma sak`, () => {
    for (const kid of kort) {
      const alt = alternativ(b, kid);
      const ratt = alt.filter((a) => a.ratt);
      assert.ok(ratt.length >= 1, kid);
      for (const r of ratt) {
        assert.ok(ren(r.kommentar).length > 40, `${kid}: den rätta kommentaren är för tunn för att stå ensam`);
        const rm = new Set(meningar(r.kommentar));
        const ro = ord(r.kommentar);
        for (const f of alt.filter((a) => !a.ratt)) {
          assert.notEqual(ren(f.kommentar), ren(r.kommentar), `${kid} ”${f.txt}”: identisk med rätt kommentar`);
          assert.deepEqual(meningar(f.kommentar).filter((m) => rm.has(m)), [], `${kid} ”${f.txt}”: delar en mening`);
          const fo = ord(f.kommentar);
          const minst = Math.min(fo.size, ro.size);
          const andel = minst ? [...fo].filter((w) => ro.has(w)).length / minst : 0;
          assert.ok(minst < 6 || andel < 0.65, `${kid} ”${f.txt}”: ${Math.round(andel * 100)} % samma ord`);
        }
      }
    }
  });
}

test('stickprov: felkommentaren pekar ut just det felet', () => {
  const k = (fil, kid, txt) => ren(alternativ(bank(fil), kid).find((a) => a.txt === txt).kommentar);
  assert.match(k('uppgifter.js', '9.197', 'En proton.'), /atomnumret 1/);
  assert.match(k('uppgifter.js', '9.197', 'En neutron.'), /31 − 30 = 1/);
  assert.match(k('uppgifter.js', '8.126a', 'Krets A, med seriekopplade lampor.'), /större total resistans/);
  assert.match(k('uppgifter.js', '8.547', 'Mätaren går sönder eftersom strömmen blir mycket stor.'), /amperemeter/);
  assert.match(k('uppgifter.js', '5.725', 'Rörelseenergin bevaras men rörelsemängden minskar'), /bytt plats/);
  assert.match(k('uppgifterma1.js', '5.97b', 'Falskt'), /inte att den är stor/);
});
