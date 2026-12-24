/* Kvalitetslyftet omgång 273: elnätets 230 V ritas aldrig som batteri, och husvagnen i 4.1354 står bakom bilen. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const window = {};
new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgifter.js'), 'utf8'))(window);
const B = Object.values(window).find(Array.isArray);
test('Kopplingsscheman med 230 V har ingen plus- och minuspol', () => {
  const fel = B.filter((q) => !q.historisk && (String(q.t).match(/<svg[\s\S]*?<\/svg>/g) || []).some((v) => />230 V</.test(v) && />\+<\/text>/.test(v)));
  assert.deepEqual(fel.map((q) => q.id), []);
  for (const id of ['8.710', '8.720', '8.772', '8.797', '8.800']) assert.match(B.find((q) => q.id === id).t, /q 4\.5 -8 9 0 q 4\.5 8 9 0/, id);
});
test('4.1354: ekipaget är speglat så att bilen är först i körriktningen', () => {
  assert.match(B.find((q) => q.id === '4.1354').t, /<g transform="translate\(460 0\) scale\(-1 1\)"><path d="M 20 100/);
});
