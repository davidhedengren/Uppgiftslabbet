// Kvalitetslyftet omgång 231: ett delkort vars fråga ger resultatet från en tidigare del räknar inte ut det igen.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const ROT = path.join(__dirname, '..');
const bank = f => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(ROT, f), 'utf8'))(w);
  return new Map(Object.values(w).find(Array.isArray).map(q => [q.id, q]));
};
const BANK = { fy1: bank('uppgifter.js'), fy2: bank('uppgifter2.js'), ma1: bank('uppgifterma1.js'), matf1: bank('uppgiftermatf1.js') };
const skript = fs.readFileSync(path.join(__dirname, 'delfacit-fran-givet-varde-2026-12-24.py'), 'utf8');
const del = (kurs, uid, e) => {
  const q = BANK[kurs].get(uid);
  const d = q && (q.spelDelar || []).find(d => d.etikett === e);
  assert.ok(d, `${kurs} ${uid} ${e} saknas`);
  return d;
};

// Antalet steg står i skriptets lista BORT.
const rader = [];
let kurs;
for (const rad of skript.slice(skript.indexOf('BORT = {'), skript.indexOf('TEXT = {')).split('\n')) {
  kurs = (rad.match(/^ {4}'(\w+)': \{/) || [])[1] || kurs;
  for (const m of rad.matchAll(/'([\d.]+) ([a-z])': \(\[[\d, ]+\], (\d)\)/g)) rader.push([kurs, m[1], m[2], +m[3]]);
}

test('de kortade delfaciten har bara de steg som behövs', () => {
  assert.equal(rader.length, 100);
  for (const [k, uid, e, kvar] of rader) {
    const d = del(k, uid, e);
    assert.equal(d.s.split('<li>').length - 1, kvar, `${k} ${uid} ${e}`);
    assert.match(d.s, /<p class="facit-svar"><strong>Svar:<\/strong>/, `${k} ${uid} ${e}`);
  }
});

test('hela kortets facit har uträkningen kvar', () => {
  for (const [k, uid, e] of rader) {
    const q = BANK[k].get(uid);
    assert.ok(q.s.split('<li>').length > del(k, uid, e).s.split('<li>').length, `${k} ${uid}`);
  }
});

test('hörtröskeln förklaras i varje ljudfacit som använder den', () => {
  for (const [uid, e] of [['2.323', 'b'], ['2.335', 'c'], ['2.339', 'b'], ['2.349', 'b'], ['2.349', 'c'], ['2.350', 'b']]) {
    assert.match(del('fy2', uid, e).s, /I_0=10\^\{-12\}\\\) W\/m² är hörtröskeln/, uid);
  }
});

test('det givna värdet räcker till svaret', () => {
  const nara = (x, y, tal) => assert.ok(Math.abs(x - y) <= tal, `${x} mot ${y}`);
  nara(4 * 12.44, 49.8, 0.05);
  nara(11.52 * 0.035 ** 2 / 2, 0.0071, 0.00005);
  nara(138 / 199.6, 0.691, 0.0005);
  nara(6.64e-27 * 1.807e7 ** 2 / 2 / 1.602e-13, 6.8, 0.05);
  nara(Math.sqrt(2 * 5.54e-6 / 2e-6), 2.4, 0.05);
  nara(2 * 0.15 * 4.147e-3 / (4e-7 * Math.PI * 10), 99.0, 0.05);
  nara(Math.asin(30 / 60.3) / (4 * Math.PI), 0.041, 0.0005);
  nara(4586 / Math.SQRT2, 3240, 5);
  nara(Math.sqrt(2 * 0.02835 / 300), 0.0137, 0.00005);
  nara(350.2 / 0.780, 449, 0.5);
  for (const [uid, e, tal] of [['1.133', 'b', '12,44 s'], ['2.507', 'c', '11,52'], ['2.449', 'b', '199,6'], ['2.449', 'c', '199,6'],
    ['3.328', 'b', '1{,}807'], ['2.325', 'b', '5{,}54'], ['2.326', 'b', '5{,}54'], ['3.388', 'b', '4,147 mT'], ['3.402', 'c', '60,3 V']]) {
    assert.ok(del('fy2', uid, e).t.includes(tal), `${uid} ${e}: ${tal}`);
  }
});
