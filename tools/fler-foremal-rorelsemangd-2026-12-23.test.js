// Omgång 153: uppgifterna om rörelsemängd handlar inte nästan alltid om en boll eller en vagn.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgifter.js'), 'utf8'))(w);
const kort = Object.values(w).find(Array.isArray).filter((q) => !q.historisk);
const text = (q) => JSON.stringify([q.t, q.s, q.ledtrad, q.spelIntro, q.spelDelar, q.kgInstruktion]).replace(/<svg[\s\S]*?<\/svg>/g, '');
test('Högst en femtedel av rörelsemängdskorten börjar med "En boll" eller "En vagn"', () => {
  const alla = kort.filter((q) => q.omr === 'rorelsemangd');
  const lika = alla.filter((q) => /^(<[^>]+>)*En (boll|vagn) /.test(q.t));
  assert.ok(lika.length <= alla.length / 5, `${lika.length} av ${alla.length}`);
});
test('Fråga, facit och ledtråd nämner samma föremål', () => {
  const ut = [];
  for (const id of ['5.298', '5.278', '5.281', '5.318', '5.305', '5.315', '5.317', '5.367', '5.804', '5.344', '5.526', '5.534', '5.794'])
    if (/(?<!\p{L})(vagn(en|ens)?|boll(en|ens)?|låda(n|ns)?|kloss(en|ens)?)(?!\p{L})/iu.test(text(kort.find((q) => q.id === id)))) ut.push(id);
  assert.deepEqual(ut, []);
});
