// Kvalitetslyftet omgång 245: en okänd vätska har ett brytningsindex som finns i verkligheten.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const w = {};
new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgifter2.js'), 'utf8'))(w);
const kort = id => Object.values(w).find(Array.isArray).find(q => q.id === id);
const rad = g => g * Math.PI / 180;
const tal = (x, re) => Number(x.match(re)[1].replace(',', '.'));

test('4.379 och 4.393: svaret räknas ur frågan och vätskan ligger mellan 1,3 och 1,7', () => {
  const a = kort('4.379'), [i, b] = [tal(a.t, /Infallsvinkeln är (\d+,\d)°/), tal(a.t, /brytningsvinkeln (\d+,\d)°/)];
  const na = 1.33 * Math.sin(rad(i)) / Math.sin(rad(b));
  assert.ok(na > 1.3 && na < 1.7, String(na));
  assert.ok(Math.abs(a['rättSvar'] / (3e8 / na) - 1) < 1e-9);
  const g = kort('4.393'), h = tal(g.t, /är (\d+,\d) cm högt/), d = tal(g.t, /och (\d+,\d) cm i diameter/);
  const ng = Math.sin(Math.atan(d / h)) / Math.sin(Math.atan(d / 2 / h));
  assert.ok(ng > 1.3 && ng < 1.7, String(ng));
  assert.ok(Math.abs(g['rättSvar'] - ng) < 1e-9);
});
