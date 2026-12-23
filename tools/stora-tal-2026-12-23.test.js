// Omgång 78: stora tal i grupper om tre, inga tankstreck i facitrubriker, inga rester av gamla frågor i 1.424.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const KURS = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const FALT = new Set(['t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion']);
const las = fil => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w);
  return Object.values(w)[0];
};
const texter = (o, ut = []) => {
  if (Array.isArray(o)) o.forEach(x => texter(x, ut));
  else if (o && typeof o === 'object') for (const k in o) {
    if (typeof o[k] === 'string') { if (FALT.has(k)) ut.push(o[k]); } else texter(o[k], ut);
  }
  return ut;
};
// Kort där själva siffrorna är frågan.
const EJ = new Set(['uppgifterma1 0.1053', 'uppgiftermatf1 1.711']);
// Matf1-kort där talen är skrivna i basen två eller tre.
const BASER = new Set(['2.54', '2.84', '2.166', '2.168', '2.205', '2.350', '2.381', '2.689']);

for (const fil of KURS) {
  const bank = las(fil);
  test(`${fil}: tal med minst fem siffror skrivs i grupper om tre`, () => {
    const fel = [];
    for (const q of bank) {
      if (EJ.has(`${fil} ${q.id}`)) continue;
      for (const s of texter(q)) {
        const ren = s.replace(/<(svg|code|pre)[\s\S]*?<\/\1>/g, '').replace(/<[^>]*>/g, ' ').replace(/Integral\([^<]*/g, '').replace(/&#\d+;/g, '');
        for (const m of ren.matchAll(/(?<![\d.,^_])(?<!\{,\})[1-9]\d{4,}(?![\d_])(?!\)_)/g)) {
          if (fil === 'uppgiftermatf1' && /^[012]+$/.test(m[0]) && BASER.has(q.id)) continue;
          fel.push(`${q.id}: ${ren.slice(Math.max(0, m.index - 20), m.index + 15)}`);
        }
      }
    }
    assert.deepEqual(fel, []);
  });
  test(`${fil}: facitrubriker har inget tankstreck mitt i`, () => {
    const fel = [];
    for (const q of bank) for (const s of texter(q)) for (const m of s.matchAll(/facit-rubrik">([\s\S]*?)<\/p>/g)) {
      if (/ [–—] /.test(m[1])) fel.push(`${q.id}: ${m[1]}`);
    }
    assert.deepEqual([...new Set(fel)], []);
  });
}

test('Ma3c 1.424 frågar efter ett värde, inte efter en summa', () => {
  const q = las('uppgiftermato1').find(q => q.id === '1.424');
  assert.doesNotMatch(q.s + q.ledtrad, /summa|Addera/i);
});

test('decimaltal i formler skrivs {,}, så att de inte visas med mellanrum efter kommat', () => {
  const fel = [];
  for (const fil of KURS) for (const q of las(fil)) for (const s of texter(q)) {
    for (const m of s.replace(/<svg[\s\S]*?<\/svg>/g, '').matchAll(/\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]/g)) {
      const f = m[1] ?? m[2];
      // cos1,1 och e^{-0,15t} och (0; 0,5)
      if (/(?:sin|cos|tan|ln)\d+,\d|\{-?\d+,\d+[a-z]|;(?:\\[ ,])?\s*-?\d+,\d/.test(f)) fel.push(`${fil} ${q.id}: ${f.slice(0, 60)}`);
    }
  }
  assert.deepEqual(fel, []);
});
