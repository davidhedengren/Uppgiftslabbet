// Omgång 340: korten i listan har sina uträkningar på egna rader, och varje ren sifferrad stämmer.
const test = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), path = require('path');
const F = { ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2', fy1: 'uppgifter' }, B = {};
for (const [k, f] of Object.entries(F)) { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); B[k] = new Map(Object.values(w).find(Array.isArray).map(q => [q.id, q])); }
const rader = fs.readFileSync(path.join(__dirname, 'huvudutrakningen-pa-egen-rad-2026-12-25.txt'), 'utf8').split(/\r?\n/);
const js = x => x.replace(/\\(?:text|mathrm)\{[^}]*\}/g, '').replace(/\\[ ,]|\^\\circ/g, '').replace(/\{,\}/g, '.').replace(/\\frac\{([^{}]*)\}\{([^{}]*)\}/g, '(($1)/($2))').replace(/\\cdot/g, '*').replace(/\^(\d)/g, '**$1');
test('raderna finns i facit', () => {
  let q, n = 0;
  for (const r of rader) {
    if (r.startsWith('## ')) { const [k, i] = r.slice(3).split(' '); q = B[k].get(i); assert.ok(q, r); n++; }
    else if (r.startsWith('$ ')) assert.ok(q.s.includes('<div class="facit-matte">\\[' + r.slice(2) + '\\]</div>'), q.id + ' ' + r);
    else if (r.startsWith('+ ')) assert.ok(q.s.includes('<p>' + r.slice(2) + '</p>'), q.id + ' ' + r);
  }
  assert.ok(n >= 50, String(n));
});
test('sifferraderna stämmer', () => {
  let n = 0;
  for (const r of rader.filter(r => r.startsWith('$ '))) {
    const led = r.slice(2).split(/=|\\approx/).map(js);
    if (led.length < 2) continue;
    const tal = led.filter(l => /^[\d.()+\-*/\s]+$/.test(l)).map(l => Function('return ' + l)());
    for (let i = 1; i < tal.length; i++) { assert.ok(Math.abs(tal[i] - tal[0]) <= 0.05 + 1e-9, r); n++; }
  }
  assert.ok(n >= 60, String(n));
});
