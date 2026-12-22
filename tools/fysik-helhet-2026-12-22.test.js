const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const window = {};
for (const file of ['uppgifter.js', 'uppgifter2.js']) {
  vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', file), 'utf8'), {window});
}
const fy1 = id => window.BANK.find(t => t.id === id);
const fy2 = id => window.BANK2.find(t => t.id === id);
const bild = t => t.t.match(/<svg\b.*?<\/svg>/s)[0];

test('Gemensamma villkor står först och bara en gång på varje kort', () => {
  for (const id of ['5.4', '7.25', '7.26']) {
    const t = fy1(id);
    for (const d of t.spelDelar) {
      assert.ok(d.t.startsWith(t.spelIntro), id);
      assert.equal(d.t.split(t.spelIntro).length, 2);
      assert.ok(!d.fraga.includes(t.spelIntro.slice(3, 26)));
    }
  }
  assert.doesNotMatch(fy1('5.4').spelDelar[2].t, /<svg/);
  const [a,b] = fy2('4.47').spelDelar;
  assert.doesNotMatch(a.t, /minst|10\{,\}4/);
  assert.equal(b.t.split('minst').length, 2);
  assert.match(b.t, /10\{,\}4/);
});

test('Bilden lämnar förklaringen till eleven och nödvändiga villkor finns i texten', () => {
  assert.doesNotMatch(bild(fy1('9.301')), /hög total dos/);
  assert.doesNotMatch(bild(fy1('4.810')), /N = N₁/);
  const t = fy1('7.229');
  assert.match(t.t.replace(bild(t), ''), /Ingen strålning passerar/);
  for (const id of ['5.1','5.2','5.3','5.5']) {
    for (const d of [fy2(id), ...fy2(id).spelDelar || []]) {
      assert.doesNotMatch(d.t, /<div class="fig">\s*<\/div>/);
    }
  }
});

test('Kraftpilen går från dammkornets mitt mot den övre negativa plattan', () => {
  const svg = bild(fy2('3.614'));
  const [,x,y] = svg.match(/<circle cx="([\d.]+)" cy="([\d.]+)"/);
  const [,endX,endY] = svg.match(new RegExp('x1="'+x+'" y1="'+y+'" x2="([^"]+)" y2="([^"]+)"'));
  assert.equal(+endX, +x);
  assert.ok(+endY < +y && +endY > 50);
  assert.match(svg, />F<\/text>/);
});
