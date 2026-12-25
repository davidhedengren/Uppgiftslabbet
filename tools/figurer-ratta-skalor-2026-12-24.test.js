// Kvalitetslyftet omgång 259: talen på axlarna ligger jämnt och figurtexten är begriplig.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const window = {};
new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'))(window);
const bank = Object.values(window).find(Array.isArray);
const figur = id => bank.find(q => q.id === id).t.match(/<svg[\s\S]*?<\/svg>/)[0];
const lage = (svg, text) => {
  const rad = [...svg.matchAll(/<text([^>]*)>([^<]*)<\/text>/g)].map(m => [m[2], ...['x', 'y'].map(k => Number(m[1].match(new RegExp(`\\s${k}="([\\d.]+)"`))[1]))])
    .find(([t, x]) => t === text && x < 60);
  assert.ok(rad, text);
  return rad[2];
};

test('y-axelns tal ligger på lika avstånd från noll', () => {
  for (const [id, noll, a, b] of [['3.247', 205, 2, 6], ['3.327', 190, 2, 6], ['3.328', 125, 2, -1]]) {
    const y = v => noll + 4 - lage(figur(id), String(v).replace('-', '−'));
    assert.ok(Math.abs(y(a) / a - y(b) / b) < 2, id);
  }
});

test('affischernas marginaler har rätt proportioner', () => {
  for (const [id, sida, topp] of [['3.299', 2, 4], ['3.457', 2, 3]]) {
    const r = [...figur(id).matchAll(/<rect x="(\d+)" y="(\d+)" width="(\d+)" height="(\d+)"/g)].map(m => m.slice(1).map(Number)).slice(-2);
    assert.ok(Math.abs((r[1][0] - r[0][0]) / sida - (r[1][1] - r[0][1]) / topp) < 0.01, id);
  }
});

test('hela koordinater skrivs med komma och bildtexterna är begripliga', () => {
  for (const q of bank.filter(x => !x.historisk)) {
    for (const [svg] of JSON.stringify(q).matchAll(/<svg[\s\S]*?<\/svg>/g)) {
      const punkter = [...svg.matchAll(/>(\([−-]?[\d,]+[;,] [−-]?[\d,]+\))</g)].map(m => m[1]);
      if (punkter.length && !punkter.some(p => /\d,\d/.test(p))) assert.ok(!punkter.some(p => p.includes(';')), q.id);
      assert.doesNotMatch(svg, /Horisontell placering skiljer/, q.id);
    }
  }
});
