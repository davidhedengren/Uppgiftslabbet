'use strict';
/* Svarsrader på övningsblad (användarbeslut 2026-12-15): valet finns, sparas med dokumentet
   och används både i PDF (bladHTML) och Word. Funktionen själv testas i
   tools/svarsrader-2026-12-15.browser.cjs. */
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const path = require('path');

const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');

test('valet Svarsrader finns i bladfoten och sparas med dokumentet', () => {
  assert.match(html, /<input type="checkbox" id="svarsraderExport"> Svarsrader<\/label>/);
  assert.match(html, /answerLines:Boolean\(\$\('#svarsraderExport'\)\?\.checked\)/);
  assert.match(html, /\$\('#svarsraderExport'\)\.checked=Boolean\(st\.answerLines\)/);
  assert.match(html, /'visaHjälpmedelExport','svarsraderExport'\]\.forEach/);
});

test('PDF och Word använder svarsraderHTML', () => {
  assert.match(html, /function bladHTML\(\{[^}]*svarsrader=typeof svarsraderPa==='function'&&svarsraderPa\(\)\}\)/);
  assert.match(html, /if\(svarsrader\) text=svarsraderHTML\(text,x\);/);
  assert.match(html, /plattaListor\(svarsraderHTML\(taskHTML0,x\)\)/);
  assert.match(html, /<div class="pdf-uppgifter\$\{svarsrader\?' svarsblad':''\}">/);
});

test('svarsraden ritas som en linje, inte med bakgrundsfärg (skrivs ut utan bakgrundsgrafik)', () => {
  const ruta = html.match(/\.pdf-uppgiftstext \.svar-ruta\{[^}]*\}/)[0];
  assert.match(ruta, /border-bottom:1\.1pt solid/);
  assert.doesNotMatch(ruta, /border-radius|border:/);
  assert.doesNotMatch(ruta, /background/);
});

test('svarsrader: kursnamn och datum skrivs inte ut, och datumfältet finns inte att redigera', () => {
  assert.match(html, /<span class="pdf-meta-course">\$\{svarsrader\?'':wordEsc\(kursMeta\)\}<\/span>/);
  assert.match(html, /\$\{svarsrader\?'':`<span class="pdf-meta-date" data-doc-field="date">/);
  assert.match(html, /\(svarsrader\?\[klass\]:\[AKTIV\?AKTIV\.titel:'',klass,datum\]\)/);
});
