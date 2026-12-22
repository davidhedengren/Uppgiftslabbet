// Fy1: delkort visar inte samma data två gånger (tools/fy1-delkort-utan-upprepad-inledning-2026-12-17.py).
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifter.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANK));
const Q = (id) => { const t = B.find((q) => q.id === id); assert.ok(t, id); return t; };
const del = (id, e) => Q(id).spelDelar.find((d) => d.etikett === e);
const tal = (s) => [...new Set((s || '').replace(/<[^>]+>/g, ' ').replace(/_\d/g, '').match(/\d+(?:,\d+)?/g) || [])];
const UNDANTAG = new Set(['3.301', '3.302', '3.303', '3.304', '3.305', '3.306', '3.307', '3.308', '7.30', '8.127', '8.164', '9.36', '9.49', '6.72']);

test('inget delkort börjar med inledningen och upprepar sedan alla dess tal', () => {
  const fel = [];
  for (const q of B) {
    const I = q.spelIntro || '';
    if (!I.trim() || !q.spelDelar || UNDANTAG.has(q.id)) continue;
    const ti = tal(I);
    for (const d of q.spelDelar) {
      if (!d.t || !d.t.startsWith(I) || !d.fraga) continue;
      if (ti.length >= 2 && ti.every((x) => tal(d.fraga).includes(x))) fel.push(`${q.id} ${d.etikett}`);
    }
  }
  assert.deepEqual(fel, []);
});

test('5.133, 5.575 och 7.36 visar bara de data som delen behöver', () => {
  assert.doesNotMatch(del('5.133', 'a').t, /22 kW|60 m|broms/);
  assert.match(del('5.133', 'b').t, /22 kW/); assert.match(del('5.133', 'b').t, /25 m\/s/); assert.doesNotMatch(del('5.133', 'b').t, /1500 kg|60 m/);
  assert.match(del('5.133', 'c').t, /2300 kg/); assert.doesNotMatch(del('5.133', 'c').t, /22 kW/);
  assert.doesNotMatch(del('5.575', 'a').t, /60 kg/); assert.match(del('5.575', 'b').t, /60 kg/); assert.match(del('5.575', 'c').t, /60 kg/);
  assert.doesNotMatch(del('7.36', 'c').t, /1005|12 m³/); assert.match(del('7.36', 'c').t, /6,0 kW/);
});

test('svar och huvuduppgift är oförändrade', () => {
  assert.deepEqual(Q('5.133').rättSvar.slice(0, 2), [57500, 880]);
  assert.match(Q('5.133').t, /22 kW/);
  for (const [id, e] of [['8.90', 'a'], ['9.84', 'c'], ['3.82', 'b']]) assert.match(del(id, e).t, /<svg/, `${id} ${e} har kvar sin figur`);
});
