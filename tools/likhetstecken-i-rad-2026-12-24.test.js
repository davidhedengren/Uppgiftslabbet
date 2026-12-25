/* Kvalitetslyftet omgång 215: likhetstecknen står under varandra, och inga två fel alternativ har samma värde.
   Se likhetstecken-i-rad- och alternativ-med-olika-varde-2026-12-24.py. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const ROT = path.join(__dirname, '..');
const FILER = {fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2'};
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(ROT, f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const texter = x => typeof x === 'string' ? [x] : x && typeof x === 'object' ? Object.values(x).flatMap(texter) : [];

test('En rad som börjar med & har inget mer & i aligned', () => {
  const fel = [];
  for (const k in FILER) for (const q of bank(FILER[k])) for (const t of texter(q)) for (const m of t.matchAll(/\\begin\{aligned\}((?:(?!\\begin\{)[\s\S])*?)\\end\{aligned\}/g))
    for (const rad of m[1].split(/\\\\(?:\[[^\]]*\])?/)) if (/^\s*&(?!lt;|gt;|amp;)/.test(rad) && (rad.match(/&(?!lt;|gt;|amp;)/g) || []).length > 1) fel.push(`${k} ${q.id}`);
  assert.deepEqual([...new Set(fel)], []);
});

test('De sju flervalskorten har fyra alternativ med olika värde', () => {
  const NYA = {ma1: {'0.402': '1,081', '1.1097': '\\(\\dfrac{x^2}{18}\\)', '1.1328': '\\(8+2x\\)', '1.1365': '\\(\\dfrac{2}{x}\\)'}, matf1: {'1.795': '\\(2^3\\)'},
    mato1: {'2.1528': '\\(y=-\\ln x\\)'}, mato2: {'2.754': '\\(f(x)=-\\sin x-\\cos x\\)'}};
  for (const k in NYA) { const B = new Map(bank(FILER[k]).map(q => [q.id, q]));
    for (const [id, txt] of Object.entries(NYA[k])) { const a = B.get(id).alternativ.find(a => a.txt === txt); assert.ok(a && !a.ratt && a.kommentar, `${k} ${id}`); } }
});

test('7.143 talar om anställda', () => assert.doesNotMatch(texter(bank('uppgifterma1').find(q => q.id === '7.143')).join(' '), /personal/));

test('Ett led i basenheten följs inte direkt av kilo-enheten', () => {
  const B = new Map(bank('uppgifter').map(q => [q.id, q]));
  const fel = ['4.110', '4.501', '4.640', '4.641', '5.73', '5.96', '5.120', '5.148', '5.168', '5.176'].filter(id =>
    !/\\mathrm [NWJ]\s*(=|\\approx)-?[\d{,}]+\\ \\mathrm\{[kM][NWJ]\}/.test(texter(B.get(id)).join(' ')));
  assert.deepEqual(fel, []);
});

test('De nio fordonen i Fy1 är bytta', () => {
  const B = new Map(bank('uppgifter').map(q => [q.id, q]));
  for (const [id, namn] of Object.entries({'3.48': 'motorcykel', '3.252': 'skåpbil', '3.383': 'motorcykel', '3.388': 'buss', '3.191': 'lastbil', '3.205': 'husbil', '3.279': 'elbil', '5.577': 'veteranbil', '5.587': 'skåpbil'}))
    assert.ok(B.get(id).t.includes('En ' + namn), id);
});

test('Ledtråden är inte bara uträkningen', () => {
  const fel = [];
  for (const k in FILER) for (const q of bank(FILER[k])) for (const x of [q, ...(q.spelDelar || [])]) {
    const l = (x.ledtrad || '').replace(/<[^>]+>/g, '').replace(/[\u00a0\u202f]/g, ' ').trim();
    if (/^Vad (är|blir) (\\\()?-?[\d,{} ]+(\\\))? (gånger|delat med|plus|minus) (\\\()?-?[\d,{} ]+(\\\))?\?$/.test(l)) fel.push(`${k} ${q.id} ${l}`);
  }
  assert.deepEqual(fel, []);
});
