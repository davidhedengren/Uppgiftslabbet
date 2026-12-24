/* Kvalitetslyftet omgång 214: "2,5 gånger större" kan läsas som faktorn 2,5 eller som en ökning med 250 %.
   Matf1 4.469 har kvar ordalydelsen från felrapporten 2026-11-16.
   När faktorn inte är ett heltal, och i procent- och riskkorten, står "gånger så stor". Se ganger-sa-stor-2026-12-24.py. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const ROT = path.join(__dirname, '..');
const FILER = {fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2'};
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(ROT, f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const texter = x => typeof x === 'string' ? [x] : x && typeof x === 'object' ? Object.values(x).flatMap(texter) : [];
const ORD = 'gånger[ \\u00a0](?:mer|större|fler|längre|högre|kortare|mindre|svagare|starkare|lägre|snabbare|tyngre|bredare)(?!\\p{L})';

test('En faktor med decimaler följs av "gånger så stor", inte "gånger större"', () => {
  const R = new RegExp('\\d(?:,|\\{,\\})\\d+\\s*(?:\\\\\\))?\\s*' + ORD, 'u'), fel = [];
  for (const k in FILER) for (const q of bank(FILER[k])) if (!q.historisk && k + q.id !== 'matf14.469') for (const t of texter(q)) { const m = t.match(R); if (m) fel.push(`${k} ${q.id}: ${m[0]}`); }
  assert.deepEqual([...new Set(fel)], []);
});

test('Procent- och riskkorten i Ma1 frågar efter förändringsfaktor eller "gånger så stor"', () => {
  const R = new RegExp(ORD, 'u'), fel = [];
  for (const q of bank(FILER.ma1)) if (!q.historisk && /^[35]\./.test(q.id)) for (const t of texter(q)) if (R.test(t)) fel.push(q.id);
  assert.deepEqual([...new Set(fel)], []);
});

test('Frågan och svaret använder samma jämförelse', () => {
  const B = new Map(bank(FILER.fy2).map(q => [q.id, q]));
  for (const id of ['1.10', '1.32', '1.69', '2.340', '2.344', '5.36', '5.361', '5.363']) {
    assert.match(B.get(id).t, /gånger så/, id);
    assert.match(B.get(id).s, /Svar:<\/strong>[^<]*gånger så/, id);
  }
});
