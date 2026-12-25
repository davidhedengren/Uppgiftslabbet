'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const RADER = {
  uppgifter: ['3.3c 2\\cdot3600+5\\cdot60=7500', '3.231b \\dfrac{126}{3{,}6}=35', '4.93b \\dfrac{0{,}090}{500}', '4.273c 400\\cdot0{,}060=24{,}0', '4.535c \\dfrac{790}{2910}',
    '4.547c 88\\cos45^\\circ', '4.614c \\dfrac{5{,}0^2}{2\\cdot5{,}93}', '4.659b \\approx2{,}209', '4.659c \\approx2{,}209', '4.665b \\dfrac{40^2}{2\\cdot16\\,000}', '4.665c \\dfrac{40^2}{2\\cdot16\\,000}',
    '5.216b \\dfrac{105{,}4}{15}', '5.239b 400\\cdot615=246\\,000', '5.583b 950\\cdot9{,}82\\sin30^\\circ=4664{,}5', '6.59b \\dfrac{6{,}0\\cdot9{,}82}{5\\,800}', '6.506d 1{,}29-0{,}179=1{,}111', '8.142c \\dfrac{12}{100}+\\dfrac{12}{150}'],
  uppgifter2: ['1.42c \\sin2\\theta', '2.135b \\frac{340}{1{,}60}'],
};
for (const [f, rader] of Object.entries(RADER)) test(`${f}: delens facit visar uträkningen av talet från en tidigare del`, () => {
  const b = bank(f);
  for (const rad of rader) {
    const [id, uttryck] = [rad.slice(0, rad.indexOf(' ')), rad.slice(rad.indexOf(' ') + 1)];
    const q = b.find(q => q.id === id.slice(0, -1)), d = q.spelDelar.find(d => d.etikett[0] === id.slice(-1));
    assert.ok(d.s.includes(uttryck), rad);
    assert.ok(q.s.includes(uttryck), rad + ' (hela kortet)');
  }
});
