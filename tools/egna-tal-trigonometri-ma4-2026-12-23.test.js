// Omgång 92: trigonometrikort i Ma4 med egna tal. Svaren räknas om ur frågornas tal.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato2.js'), 'utf8'))(w);
const Q = new Map(Object.values(w)[0].map(q => [q.id, q]));
const { sin, cos, tan, PI, sqrt } = Math, G = PI / 180;
function del(id) {
  const m = id.match(/^([\d.]+)([a-f]?)$/), q = Q.get(m[1]);
  if (!m[2]) return { t: q.t, s: q.s, ratt: q.rättSvar };
  const i = q.spelDelar.findIndex(d => d.etikett.startsWith(m[2])), d = q.spelDelar[i];
  return { t: (q.spelIntro || '') + (d.t || d.fraga), s: d.s, ratt: d.rättSvar ?? q.rättSvar[i], hel: q };
}
const tal = (u, x = 0) => new Function('x', 'const pi=Math.PI,{sin,cos,tan,sqrt}=Math;return ' + String(u).replace(/\\frac\{([^}]*)\}\{([^}]*)\}/g, '(($1)/$2)').replace(/\\sqrt(\d)/g, 'sqrt($1)').replace(/(cos|sin|tan)\((\d*)x\)\^2/g, '($1(($2||1)*x))**2')
  .replace(/\((\d+)x\)/g, '($1*x)').replace(/\(\(\|\|1\)\*x\)/g, '(x)'))(x);
const nara = (a, b, m) => assert.ok(Math.abs(a - b) < 1e-9, `${m}: ${a} mot ${b}`);

test('exakta värden och radianer stämmer med vinkeln i frågan', () => {
  for (const [id, fras, v] of [['1.566', '\\cos135^', cos(135 * G)], ['1.62a', '\\sin 135^', sin(135 * G)], ['1.62b', '\\cos 225^', cos(225 * G)], ['1.560', '\\cos 45^', cos(45 * G)], ['1.561', '\\tan 60^', tan(60 * G)],
    ['1.432', '\\tan 150^', tan(150 * G)], ['1.537', '\\sin\\dfrac{\\pi}{12}', sin(PI / 12)], ['1.538', '\\cos\\dfrac{7\\pi}{12}', cos(7 * PI / 12)], ['1.508', '\\sin285^', sin(285 * G)],
    ['1.261', '140^', 140 * G], ['1.262', '340^', 340 * G], ['1.280', '\\dfrac{7\\pi}{18}', 70], ['1.522', '\\dfrac{x}{3}', 3 * PI], ['1.543', 'x+\\dfrac{\\pi}{6}', -PI / 6], ['1.56a', '\\tan(4x)', PI / 4], ['1.73a', '\\tan(3x)', PI / 3], ['1.56c', '\\dfrac{\\pi}{12}', tan(4 * PI / 12)],
    ['1.574', '0{,}28', 2 * 0.28 * 0.96], ['1.509', '\\dfrac{8}{17}', 1 - 2 * (8 / 17) ** 2], ['1.540', '\\dfrac{24}{25}', 2 * (24 / 25) ** 2 - 1], ['1.36a', '\\dfrac{7}{25}', sqrt(1 - (7 / 25) ** 2)]]) {
    const d = del(id); assert.ok(d.t.includes(fras), id + ' ' + fras); nara(tal(d.ratt), v, id);
  }
  for (const [id, k] of [['1.73b', 3], ['1.56b', 4]]) for (const a of del(id).ratt) nara(cos(k * tal(a)), 0, id);
});

test('omskrivningarna är identiteter', () => {
  const F = { '1.552': x => tan(PI - x), '1.139a': x => sin(PI + x), '1.139b': x => cos(2 * PI - x), '1.571': x => 2 * sin(3 * x) * cos(3 * x), '1.302d': x => 8 * sin(x) * cos(x), '1.216': x => cos(5 * x) ** 2 - sin(5 * x) ** 2,
    '1.142a': x => 2 - 2 * sin(x) ** 2, '1.142c': x => (1 - cos(x) ** 2) / (2 * sin(x)), '1.135d': x => (3 - 3 * sin(x) ** 2) / cos(x), '1.572': x => 10 * sin(x) * cos(x) };
  for (const [id, f] of Object.entries(F)) for (const x of [0.3, 1.1]) nara(tal(del(id).ratt, x), f(x), id);
});

test('ekvationerna har exakt de angivna lösningarna i intervallet', () => {
  const E = { '1.192': x => sin(2 * x) + 1, '1.238': x => 2 * sin(x) + sqrt(3), '1.272': x => sqrt(2) * cos(x) + 1, '1.194': x => 2 * cos(x) - sqrt(2), '1.235': x => sqrt(3) * tan(x) + 1, '1.316a': x => 2 * sin(x) + 1,
    '1.108d': x => 4 * cos(x) - 2 * sqrt(2), '1.299b': x => 2 * cos(x) + sqrt(2), '1.203': x => sin(2 * x) + sqrt(2) * sin(x), '1.765': x => cos(x) ** 2 - sin(x) ** 2 - 0.5 };
  for (const [id, f] of Object.entries(E)) {
    const los = []; for (let g = 0; g < 360; g++) if (Math.abs(f(g * G)) < 1e-9) los.push(g);
    assert.deepEqual([].concat(del(id).ratt).map(Number), los, id);
  }
});

test('svarsformaten passar svaren', () => {
  assert.deepEqual(Q.get('1.192').svarFormat, ['uttryck', 'uttryck']);
  assert.equal(Q.get('1.56').svarFormat[2], 'uttryck');
  assert.ok(Q.get('1.543').kgInstruktion.includes('negativt tal'));
  assert.equal(tal(del('1.538').ratt) < 0, true);
});

test('kortets facit har samma svarsrader som deluppgifterna', () => {
  for (const id of ['1.36', '1.56', '1.62', '1.73', '1.108', '1.135', '1.139', '1.142', '1.299', '1.302', '1.316']) {
    const q = Q.get(id);
    for (const d of q.spelDelar) {
      const rad = d.s.match(/<p class="facit-svar">[\s\S]*?<\/p>/g).pop();
      assert.ok(q.s.includes(rad), `${id} ${d.etikett}: ${rad}`);
    }
  }
});
