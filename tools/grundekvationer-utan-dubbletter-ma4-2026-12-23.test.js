// Omgång 94: grundekvationerna i Ma4 utan dubbletter. Lösningarna räknas om.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato2.js'), 'utf8'))(w);
const alla = Object.values(w)[0], Q = new Map(alla.map(q => [q.id, q]));
const { sin, cos, tan, PI, sqrt } = Math, G = PI / 180;
const noll = (f, a, b) => { const r = []; for (let g = a; g < b; g++) if (Math.abs(f(g * G)) < 1e-9) r.push(g); return r; };
const del = (id, e) => { const q = Q.get(id), i = q.spelDelar.findIndex(d => d.etikett[0] === e); return { ...q.spelDelar[i], ratt: q.rättSvar[i], hel: q }; };
const svarsrad = s => s.match(/<p class="facit-svar">[\s\S]*?<\/p>/g).pop();
const grader = s => [...svarsrad(s).matchAll(/x=(-?\d+)\^\\circ/g)].map(m => +m[1]);

test('lösningarna i intervallet är alla lösningar', () => {
  assert.deepEqual(grader(Q.get('1.191').s), noll(x => tan(x) - sqrt(3), -180, 180));
  assert.deepEqual(Q.get('1.582').rättSvar, noll(x => sin(x), 180, 540));
  assert.deepEqual(del('1.316', 'b').ratt.map(Number), noll(x => sqrt(2) * cos(x) - 1, 0, 360));
  assert.deepEqual(del('1.316', 'c').ratt.map(Number), noll(x => 3 * tan(x) - sqrt(3), 0, 360));
  assert.equal(Q.get('1.630').rättSvar, 0);
  assert.ok(Q.get('1.630').t.includes('1{,}4'));
});

test('de allmänna lösningarna stämmer', () => {
  assert.deepEqual(grader(Q.get('1.699').s), noll(x => 2 * sin(x) + sqrt(3), 0, 360));
  assert.deepEqual(grader(del('1.69', 'a').s), noll(x => sin(x) + 1, 0, 360));
  assert.deepEqual(grader(del('1.69', 'c').s), noll(x => tan(x) + 1, 0, 180));
  assert.deepEqual(grader(del('1.16', 'd').s), noll(x => sin(x) - sqrt(2) / 2, 0, 360));
});

test('kortets facit har samma svarsrader som deluppgifterna', () => {
  for (const id of ['1.16', '1.69', '1.316']) for (const d of Q.get(id).spelDelar) assert.ok(Q.get(id).s.includes(svarsrad(d.s)), id + d.etikett);
});

test('de bytta ekvationerna finns inte i samma intervall på ett annat kort', () => {
  const rad = t => t.replace(/<br>|<span[^>]*><\/span>/g, ' ').replace(/&lt;/g, '\\lt').replace(/\\lt\s?/g, '\\lt');
  const har = (id, ...f) => f.every(x => rad(Q.get(id).t).includes(x));
  const med = (...f) => alla.filter(q => /^1\./.test(q.id) && f.every(x => rad(q.t || '').includes(x))).map(q => q.id);
  assert.ok(har('1.191', '-180^\\circ\\le x\\lt180^\\circ'));
  assert.deepEqual(med('\\(\\tan x=\\sqrt3\\)', '\\(0^\\circ\\le x\\lt360^\\circ\\)'), ['1.65']);
  assert.deepEqual(med('\\(2\\sin x+\\sqrt3=0\\)', 'alla reella'), ['1.699']);
});
