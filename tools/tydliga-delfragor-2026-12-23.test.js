'use strict';
// Omgång 102: varje del går att förstå för sig, och villkoret kommer efter situationen.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const las = (fil) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w); return Object.values(w)[0]; };
const fy1 = las('uppgifter'), fy2 = las('uppgifter2');
const kort = (id) => fy1.find((q) => q.id === id);

test('ingen gemensam situation inleds med Bortse från', () => {
  const fel = fy1.concat(fy2).filter((q) => !q.historisk && /^<p>Bortse från [^<]*<\/p><p>/.test(q.t)).map((q) => q.id);
  assert.deepEqual(fel, []);
});

test('delfrågorna säger vilken del av förloppet de gäller', () => {
  for (const [id, i, re] of [['4.656', 0, /innan B slår/], ['4.656', 1, /innan B slår/], ['6.202', 0, /från början/], ['5.99', 0, /första vagnen/], ['5.583', 0, /konstanta farten/]]) {
    const q = kort(id), d = q.spelDelar[i];
    assert.match(d.t, re, id); assert.match(d.fraga, re, id); assert.match(q.t, re, id);
  }
  assert.doesNotMatch(kort('5.583').s, /konstant fart: \\\(P=Fv\\\), störst/);
});

test('delarna börjar fortfarande med den gemensamma inledningen', () => {
  for (const id of ['3.394', '3.395', '3.397', '3.399', '3.400', '3.402', '3.405', '3.409', '6.512']) {
    const q = kort(id);
    assert.match(q.spelIntro, /Bortse från luftmotståndet\.<\/p>/, id);
    assert.ok(q.t.startsWith(q.spelIntro), id);
    for (const d of q.spelDelar) assert.ok(d.t.startsWith(q.spelIntro), id + d.etikett);
  }
});

test('Fy2 säger apparent magnitud', () => {
  for (const q of fy2) assert.doesNotMatch(JSON.stringify([q.t, q.s, q.ledtrad, q.alternativ, q.spelDelar]), /skenbara?(\s|<br\s*\/?>)*magnitud/i, q.id);
});
