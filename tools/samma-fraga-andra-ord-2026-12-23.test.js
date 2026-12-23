// Omgång 91: kort som ställde samma fråga med samma tal, fast med andra ord, har egna tal och rätt svar.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const FIL = { fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', ma3c: 'uppgiftermato1', ma4: 'uppgiftermato2' };
const BANK = {};
for (const [k, f] of Object.entries(FIL)) {
  const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w);
  BANK[k] = new Map(Object.values(w)[0].map(q => [q.id, q]));
}
const utanSvg = s => String(s || '').replace(/<svg[\s\S]*?<\/svg>/g, '');
function del(kurs, id) {
  const m = id.match(/^([\d.]+)([a-f]?)$/), q = BANK[kurs].get(m[1]);
  if (!m[2]) return { q, t: utanSvg(q.t), s: q.s, ratt: q.rättSvar };
  const i = q.spelDelar.findIndex(d => d.etikett.startsWith(m[2])), d = q.spelDelar[i];
  return { q, d, t: d.t || (q.spelIntro || '') + (d.fraga || ''), s: d.s, ratt: d.rättSvar ?? q.rättSvar[i] };
}
const formel = t => (t.match(/\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]/g) || []).map(x => x.slice(2, -2).replace(/\\,|\\d(?=frac)|[\s{}.]/g, '')).sort((a, b) => b.length - a.length)[0];

test('par som var samma uppgift har inte längre både samma formel och samma svar', () => {
  const PAR = [['fy1', '5.223', '5.542c'], ['ma1', '1.02a', '1.1650a'], ['ma1', '1.407', '1.1689c'], ['ma1', '1.918', '1.1808a'], ['ma1', '0.1103a', '0.1268b'],
    ['ma1', '0.1105a', '0.1276c'], ['ma1', '1.1143', '1.1649c'], ['matf1', '2.563', '2.682a'], ['matf1', '2.564', '2.682b'],
    ['ma3c', '2.42', '2.684'], ['ma3c', '2.46', '2.515'], ['ma3c', '3.464', '3.586'], ['ma3c', '3.472', '3.552'], ['ma3c', '4.144', '4.278'], ['ma3c', '4.150', '4.279'],
    ['ma3c', '2.1760', '2.1888'], ['ma3c', '2.1888', '1.1660'], ['ma3c', '2.1748', '2.1897'], ['ma3c', '1.1231', '3.1440'], ['ma3c', '3.202', '2.1279'], ['ma3c', '2.605', '2.1836'],
    ['ma4', '2.174b', '2.449'], ['ma4', '2.195b', '2.409'], ['ma4', '2.10b', '2.426'], ['ma4', '2.75c', '2.429'], ['ma4', '2.587a', '2.428'], ['ma4', '2.129a', '2.648'],
    ['ma4', '3.03a', '3.38a'], ['ma4', '3.06a', '3.205a'], ['ma4', '3.90a', '3.501'], ['ma4', '3.76b', '3.476'], ['ma4', '4.01c', '4.186a'], ['ma4', '4.186a', '4.83a'],
    ['ma4', '4.22a', '4.189a'], ['ma4', '4.27c', '4.287d'], ['ma4', '4.35c', '4.99c'], ['ma4', '4.95a', '4.502'], ['ma4', '4.142b', '4.501']];
  const fel = PAR.filter(([k, a, b]) => { const x = del(k, a), y = del(k, b); return formel(x.t) === formel(y.t) && JSON.stringify(x.ratt) === JSON.stringify(y.ratt); });
  assert.deepEqual(fel, []);
});

// Svaren räknas om numeriskt ur frågans egna tal.
const { sin, cos, exp, log, sqrt, PI, E } = Math;
const js = u => {
  // Gör om svarets TeX- eller tangentbordsform till JavaScript: först till tal, namn och operatorer, sedan med utskrivna gångertecken.
  const enkel = String(u).replace(/\\frac(\d)(\d)/g, '($1/$2)').replace(/\\(sin|cos|ln)\s*(\d*x)/g, '$1($2)').replace(/\\/g, '')
    .replace(/(sin|cos)\(x\)\^2/g, '($1(x))^2').replace(/e\^\{([^}]*)\}/g, 'exp($1)').replace(/e\^\(/g, 'exp(').replace(/e\^x/g, 'exp(x)');
  const bitar = enkel.match(/[a-z]+|[\d.]+|\S/g).flatMap(b => b === 'x' || !/^x[a-z]/.test(b) || b === 'exp' ? [b] : ['x', b.slice(1)]);
  let ut = '';
  bitar.forEach((b, n) => {
    const fore = bitar[n - 1];
    if (n && /^[\dx)]|^(e|pi)$/.test(fore) && /^[a-z(]/.test(b)) ut += '*';
    ut += b === '^' ? '**' : b === '-' && (!n || fore === '(') ? '-1*' : b;
  });
  return new Function('x', 'const e=Math.E,ln=Math.log,pi=Math.PI,{sin,cos,exp}=Math;return ' + ut);
};
const derivata = (f, x) => (f(x + 1e-5) - f(x - 1e-5)) / 2e-5;
const integral = (f, a, b, n = 2000) => { let s = f(a) + f(b); for (let i = 1; i < n; i++) s += (i % 2 ? 4 : 2) * f(a + (b - a) * i / n); return s * (b - a) / n / 3; };
const nara = (a, b, m) => assert.ok(Math.abs(a - b) < 1e-4 * (1 + Math.abs(b)), `${m}: ${a} mot ${b}`);

test('derivatorna i Ma4 stämmer', () => {
  const F = { '2.93c': x => cos(x) ** 3, '2.215c': x => sin(7 * x), '2.191a': x => sin(8 * x), '2.191c': x => exp(7 * x), '2.191d': x => log(5 * x + 2), '2.586a': x => (3 * x + 2) / (x - 4),
    '2.85b': x => exp(x ** 4), '2.449': x => exp(cos(x)), '2.426': x => 4 * exp(3 * x), '2.427': x => log(x / 3), '2.429': x => log(x ** 3 + 2), '2.428': x => exp(x) * sin(2 * x) };
  for (const [id, f] of Object.entries(F)) for (const x of [0.4, 0.9]) nara(js(del('ma4', id).ratt)(x), derivata(f, x), id);
  assert.equal(del('ma4', '2.409').ratt, '3*e');
});

test('de primitiva funktionerna i Ma4 stämmer', () => {
  const f = { '3.38a': x => 12 * x * x + 2 * x - 7, '3.38d': x => 10 / x, '3.204b': x => 8 / x, '3.204c': x => 6 * exp(3 * x), '3.204d': x => 5 * cos(x) + 3 * sin(x), '3.88b': x => exp(4 * x), '3.88d': x => 2 / (3 * x),
    '3.170d': x => 9 / x, '3.72d': x => 12 / x, '3.82c': x => 7 * cos(x), '3.82d': x => 6 / x, '3.45d': x => cos(x), '3.172b': x => exp(-5 * x), '3.167c': x => 6 * cos(x), '3.175d': x => 1 / (2 * x) };
  for (const [id, g] of Object.entries(f)) for (const x of [0.4, 0.9]) nara(derivata(js(del('ma4', id).ratt), x), g(x), id);
});

test('integralerna och storheterna stämmer', () => {
  const v = r => typeof r === 'number' ? r : js(r)(0);
  const I = { '3.205a': integral(x => x * x + 2, 0, 3), '3.29a': integral(exp, 1, 3), '3.29b': 5, '3.29c': integral(cos, 0, PI / 6), '3.85a': integral(x => x * x, -2, 2),
    '3.85d': integral(x => 2 / x, E, E ** 3), '3.60a': integral(x => exp(3 * x), 0, 1), '4.621': integral(sin, PI / 3, PI), '3.501': integral(x => x * x, 1, 4) / 3, '3.476': integral(t => 300 + 20 * t, 0, 5), '2.648': 4 + 16 / 4 };
  for (const [id, x] of Object.entries(I)) nara(v(del('ma4', id).ratt), x, id);
  nara(v(del('ma3c', '3.586').ratt), PI * 9 / 2, '3.586');
  nara(del('fy1', '5.542c').ratt, (0.6 - 64 / (2 * 9.82 * 10)) / 0.8, '5.542c');
  nara(del('ma3c', '2.1836').ratt, 1 / (2 * sqrt(16)), '2.1836');
});

test('ekvationerna i Ma3c har de angivna lösningarna', () => {
  const E3 = { '2.684': x => 3 * x * x - 12 * x - 15, '2.515': x => 4 * x ** 3 - 64 * x, '1.131': x => x ** 4 - 26 * x * x + 25 };
  for (const [id, f] of Object.entries(E3)) for (const x of del('ma3c', id).ratt) assert.equal(f(x), 0, id);
  for (const [id, a, b] of [['2.1888', 2, -5], ['1.1660', 3, 5]]) for (const k of del('ma3c', id).ratt) assert.equal(k * k / 4 - 2 * a * (k / 2) + b, 0, id);
});

test('resterna i Matf1 2.682 stämmer', () => {
  let p = 1; for (let i = 0; i < 12; i++) p = p * 4 % 11;
  assert.deepEqual(BANK.matf1.get('2.682').rättSvar, [10 % 11, 24 % 11, 48 % 11, p]);
});

test('svaret står i facit och figurens vinkel är den i frågan', () => {
  for (const [id, v] of [['4.278', 240], ['4.279', 300]]) {
    const t = BANK.ma3c.get(id).t, m = t.match(/<circle cx="([\d.]+)" cy="([\d.]+)" r="5"/);
    assert.match(t, new RegExp(`vinkeln ${v} grader`)); assert.ok(t.includes(`>${v}°</text>`)); assert.ok(t.includes(`\\cos ${v}^\\circ`));
    assert.equal(Math.round((Math.atan2(155 - m[2], m[1] - 175) * 180 / PI + 360) % 360), v);
  }
  for (const [k, id, svar] of [['ma4', '4.186a', '6+2i'], ['ma4', '4.287d', '5-4i'], ['ma4', '4.189a', '-2+3i'], ['ma4', '4.187a', '6+7i'], ['ma4', '4.502', 'x^2-4x+16'], ['ma3c', '3.472', '21'], ['fy1', '5.542c', '0,343']])
    assert.ok(del(k, id).s.split('Svar:')[1].includes(svar), id);
});

test('polynomdivision börjar med kvotens första term', () => {
  const fel = [...BANK.ma4.values()].filter(q => [q.s, ...(q.spelDelar || []).map(d => d.s)].some(s => /<ol class="facit-steglista"[^>]*><li><p class="facit-rubrik">Nästa term/.test(s || ''))).map(q => q.id);
  assert.deepEqual(fel, []);
});

test('svar som är bråk eller komplexa tal rättas som uttryck', () => {
  for (const [id, i] of [['3.29', 2], ['4.57', 0]]) assert.equal(BANK.ma4.get(id).svarFormat[i], 'uttryck', id);
});
