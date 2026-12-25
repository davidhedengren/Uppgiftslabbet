// Kvalitetslyftet omgång 225: ger delfrågan ett mellanresultat räknar facit med just de siffrorna.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const w = {};
for (const f of ['uppgifter', 'uppgifter2']) new Function('window', fs.readFileSync(path.join(__dirname, '..', `${f}.js`), 'utf8'))(w);
const [fy1, fy2] = Object.values(w).filter(Array.isArray);
const tal = (h) => {
  const t = String(h || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<p class="facit-svar">[\s\S]*?<\/p>/g, ' ').replace(/<[^>]+>/g, ' ')
    .replace(/\{,\}/g, ',').replace(/\\,|[\u00a0\u202f]/g, ' ').replace(/\\d?frac\{?(\d)/g, '$1').replace(/\\[a-zA-Z]+/g, ' ').replace(/10\^\{?-?\d+\}?/g, ' ');
  return [...t.matchAll(/(?<![\w,])(\d{1,3}(?: \d{3})+|\d+)(,\d+)?/g)].map((m) => (m[1].replace(/ /g, '') + (m[2] || '')).replace(',', '').replace(/^0+/, '').replace(/0+$/, ''));
};

test('Fy1: facit i delfrågan använder frågans värde', () => {
  const kort = { '4.57b': '1375', '4.682c': '1417', '4.684b': '162', '4.686c': '1563', '4.691b': '1194', '5.9b': '9427', '5.30b': '2357', '5.30c': '2357', '5.42b': '7954', '5.42c': '3182',
    '6.95c': '5401', '7.16c': '1008', '7.26b': '1771', '7.30b': '4013', '7.33b': '1204', '7.36c': '8683', '7.42b': '1003', '8.138c': '1636', '8.159c': '4214', '9.30b': '4814', '9.66b': '405',
    '7.82c': '244', '7.150b': '3584', '2.299b': '11934', '4.629b': '596', '9.385b': '171', '9.416c': '192' };
  for (const [namn, varde] of Object.entries(kort)) {
    const d = fy1.find((q) => q.id === namn.slice(0, -1)).spelDelar.find((x) => x.etikett === namn.slice(-1));
    assert.ok(tal(d.t || d.fraga).includes(varde), `${namn}: frågan`);
    assert.ok(tal(d.s).includes(varde), `${namn}: facit`);
  }
});

test('Fy2 1.119 b avrundas en gång', () => {
  assert.match(fy2.find((q) => q.id === '1.119').s, /Hastigheten är −14,5 m\/s/);
});
