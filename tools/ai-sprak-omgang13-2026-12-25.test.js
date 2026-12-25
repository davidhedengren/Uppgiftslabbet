'use strict';
// Språkgranskning omgång 13 (2026-12-25): facit i kapitel 0 och rubriken för beskurna löv.
const test = require('node:test');
const a = require('node:assert/strict');
const fs = require('node:fs');
const src = fs.readFileSync('uppgifterai.js', 'utf8');
const bank = JSON.parse(src.slice(src.indexOf('['), src.lastIndexOf(']') + 1));
const q = id => bank.find(u => u.id === id);

test('uppgifter utan deluppgifter har inget ensamt a) i facit', () => {
  for (const u of bank) {
    if (/(^|[\s>])a\) /.test(u.t)) continue;
    a.ok(!u.s.includes('<span class="facit-mark">a)</span>'), u.id);
  }
});

test('0.04 svarar med orden i pappersfrågan, parningarna har bokstaven i rubriken', () => {
  a.match(q('0.04').s, /<strong>Svar:<\/strong> Uppställd multiplikation, BFS i en labyrint och receptet\./);
  a.match(q('0.33').s, /<p class="facit-rubrik">1\. Stokastisk: C<\/p>/);
  a.match(q('0.56').s, /<p class="facit-rubrik">4\. Vägkostnad: C<\/p><p>Vägkostnaden är antalet drag\.<\/p>/);
});

test('beskurna löv: rubriken säger antalet i ord, och antalet stämmer', () => {
  a.ok(!src.includes('Löv som aldrig utvärderas'));
  const ord = { Ett: 1, Två: 2, Tre: 3, Fyra: 4, Fem: 5, Sex: 6, Sju: 7, Åtta: 8, Nio: 9 };
  let n = 0;
  for (const m of src.matchAll(/<p class=\\"facit-rubrik\\">(\S+) löv utvärderas aldrig<\/p><p>([^<]*)<\/p>/g)) {
    a.equal(ord[m[1]], m[2].replace(/\.$/, '').split(', ').length, m[0]); n++;
  }
  a.ok(n >= 100, String(n));
});
