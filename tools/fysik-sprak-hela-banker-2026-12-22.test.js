'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const window = {};
for (const file of ['uppgifter.js', 'uppgifter2.js']) {
  vm.runInNewContext(fs.readFileSync(require.resolve('../'+file), 'utf8'), {window});
}
const fy1 = id => window.BANK.find(t => t.id === id);
const fy2 = id => window.BANK2.find(t => t.id === id);
const plain = html => html.replace(/<svg[\s\S]*?<\/svg>/g,'').replace(/<[^>]*>/g,' ');

test('Varje laddning har ett eget avstånd och en tydlig riktning', () => {
  const t = fy1('8.312');
  assert.match(plain(t.t),/vänster.*2,0 µC.*0,20 m.*höger.*−3,0 µC.*0,30 m/);
  const F = 8.99e9*1e-6*(2e-6/.2**2 + 3e-6/.3**2);
  assert.ok(Math.abs(F-t.rättSvar)<1e-8);
});
test('Nödvändiga antaganden i mekanik, magnetism och optik', () => {
  assert.match(plain(fy1('3.938').t), /konstant acceleration/);
  assert.equal(fy1('3.938').rättSvar,60**2/(2*.6));
  assert.match(plain(fy2('3.317').t),/spetsiga/);
  assert.match(plain(fy2('3.133').t), /vinkelräta mot varandra/);
  assert.match(plain(fy2('4.432').t), /11 ljusa band.*52 mm.*första.*sista/);
  assert.ok(Math.abs(fy2('4.432').rättSvar-633e-9*3/(.052/10)*1000)<1e-8);
});
test('Delkorten återger villkoren en gång även när de spelas separat', () => {
  for (const [t,datum] of [[fy1('3.44'),'120 km'],[fy1('3.2'),'9,5 m/s'],[fy1('9.8'),'0,002815 u'],
    [fy2('3.333'),'2,7 kV'],[fy2('3.387'),'75 mm'],[fy2('2.388'),'120 Hz'],[fy2('3.407'),'0,780 Ω']]) {
    assert.ok(t.spelDelar.length > 1);
    for(const d of t.spelDelar) {
      assert.equal(plain(d.t).split(datum).length,2,t.id);
      assert.ok(d.t.startsWith(t.spelIntro),t.id);
    }
  }
});
