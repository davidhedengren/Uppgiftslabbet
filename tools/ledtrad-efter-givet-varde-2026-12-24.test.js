// Kvalitetslyftet omgång 232: ledtråden i ett delkort frågar inte efter ett värde som frågan just har gett.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const bank = f => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', f), 'utf8'))(w);
  return Object.values(w).find(Array.isArray);
};
const BANK = { fy1: bank('uppgifter.js'), fy2: bank('uppgifter2.js') };

test('de nya ledtrådarna står i korten', () => {
  let kurs, antal = 0;
  for (const rad of fs.readFileSync(path.join(__dirname, 'ledtrad-efter-givet-varde-2026-12-24.txt'), 'utf8').split(/\r?\n/)) {
    if (rad.startsWith('# ')) { kurs = rad.slice(2); continue; }
    if (!rad) continue;
    const [nyckel, ny] = rad.split(' | ');
    const [id, e] = nyckel.split(' ');
    const q = BANK[kurs].find(q => q.id === id);
    const mal = e ? q.spelDelar.find(d => d.etikett === e) : q;
    assert.equal(mal.ledtrad, `<p>${ny}</p>`, `${kurs} ${nyckel}`);
    antal++;
  }
  assert.ok(antal > 70);
});

test('ledtråden börjar inte med att fråga efter det givna värdet', () => {
  const fel = [];
  for (const kurs in BANK) for (const q of BANK[kurs]) {
    if (q.historisk) continue;
    for (const d of q.spelDelar || []) {
      const text = String(d.t || '').replace(/<[^>]*>/g, ' ');
      const forsta = String(d.ledtrad || '').replace(/^<p>/, '').split('?')[0];
      const m = forsta.match(/^(?:Vilken|Vilket|Hur stor|Hur stort) (?:är )?(period|frekvens|våglängd|hastighet|fart|acceleration|retardation|fjäderkonstant|effekt|intensitet|toppvärde|grundton|amplitud|utgångsfart)[\p{L}]*(?: (?:har|är|hade) \S+(?: \S+)?)?$/u);
      if (m && new RegExp(`(?<!\\p{L})${m[1]}(?:en|n|et|t|arna)? (?:vid golvet |per varv )?är (?:cirka )?(?:\\\\\\()?[−-]?\\d`, 'iu').test(text)) fel.push(`${kurs} ${q.id} ${d.etikett}: ${d.ledtrad}`);
    }
  }
  assert.deepEqual(fel, []);
});
