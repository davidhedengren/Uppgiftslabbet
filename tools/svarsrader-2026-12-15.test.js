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
  assert.match(html, /<input type="checkbox" id="svarsraderExport"> <span id="svarsytaNamn">Svarsrader<\/span><\/label>/);
  assert.match(html, /answerLines:Boolean\(\$\('#svarsraderExport'\)\?\.checked\)/);
  assert.match(html, /\$\('#svarsraderExport'\)\.checked=Boolean\(st\.answerLines\)/);
  assert.match(html, /'visaHjälpmedelExport','svarsraderExport'\]\.forEach/);
});

test('PDF och Word använder svarsraderHTML', () => {
  assert.match(html, /function bladHTML\(\{[^}]*svarsrader=typeof svarsraderPa==='function'&&svarsraderPa\(\)\}\)/);
  assert.match(html, /if\(svarsrader\) text=svarsraderHTML\(text,x,typ==='ovning'\);/);
  assert.match(html, /plattaListor\(svarsraderHTML\(taskHTML0,x,typ==='ovning'\)\)/);
  assert.match(html, /<div class="pdf-uppgifter\$\{svarsrader\?' svarsblad':''\}">/);
});

test('svarsraden ritas som en linje, inte med bakgrundsfärg (skrivs ut utan bakgrundsgrafik)', () => {
  const ruta = html.match(/\.pdf-uppgiftstext \.svar-ruta\{[^}]*\}/)[0];
  assert.match(ruta, /border-bottom:1\.1pt solid/);
  assert.doesNotMatch(ruta, /border-radius|border:/);
  assert.doesNotMatch(ruta, /background/);
});

test('alla övningsblad saknar kurs, datum och automatisk antalsrad i PDF och Word', () => {
  const huvud=html.slice(html.indexOf('h=`<div class="pdf-ovningshuvud">'),html.indexOf('const rubrikHTML=g=>'));
  assert.match(huvud,/data-doc-field="title"/);
  assert.match(huvud,/data-doc-field="class"/);
  assert.doesNotMatch(huvud,/datum|kursMeta|AKTIV|pdf-ovningsantal|data-doc-field="date"/);
  const word=html.slice(html.lastIndexOf('text:titel,bold:true,size:36'),html.indexOf('const wordDelrubrik='));
  assert.match(word,/klass\|\|totalEndast/);
  assert.doesNotMatch(word,/AKTIV|datum|bladGrupper/);
});

test('delrubriker i Word följer med till facit och hålls ihop med nästa stycke',()=>{
  assert.equal((html.match(/wordDelrubrik\(i\);/g)||[]).length,2);
  assert.match(html,/const text=typ==='ovning'&&bladDelrubrik\(wordLista\[i\]\)/);
  assert.match(html,/keepNext:true,keepLines:true/);
});
