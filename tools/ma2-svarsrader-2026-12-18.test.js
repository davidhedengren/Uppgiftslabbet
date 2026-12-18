'use strict';
/*
 * Kvalitetslyftet fas 5 (2026-12-18): svarsrad i alla Ma2-facit och deluppgifter, standardform för svarsraden och
 * steglistor på plats i sin deluppgift. Bygg: tools/ma2-svarsrader-2026-12-18.py. Logg: agent/MA2_SVARSRADER_2026-12-18.md.
 */
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const BANK = JSON.parse(JSON.stringify(c.window.BANKMA2));
const Q = Object.fromEntries(BANK.map((q) => [q.id, q]));
const ren = (s) => String(s || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
const rader = (s) => (String(s || '').match(/<p class="facit-svar">[\s\S]*?<\/p>/g) || []);
const svar = (s) => ren(rader(s).join(' '));
const alla = () => BANK.flatMap((q) => [[q.id, q.s], ...(q.spelDelar || []).map((d, i) => [q.id + '#' + i, d.s])])
  .filter(([, s]) => s);

test('varje Ma2-facit och varje deluppgift i spelläget har en svarsrad', () => {
  assert.deepEqual(alla().filter(([, s]) => !/class="facit-svar"/.test(s)).map(([id]) => id), []);
});

test('svarsraden har standardformen och hänvisar inte bara till lösningen', () => {
  const fel = [];
  for (const [id, s] of alla()) {
    for (const r of rader(s)) {
      if (!/^<p class="facit-svar"><strong>Svar:<\/strong> \S/.test(r) || /&nbsp;/.test(r)) fel.push(id);
      if (/\b[Ss]e (beviset|resonemanget|förklaringen)/.test(r)) fel.push(id + ' se');
    }
    // svarsraden ska vara stängd (tools/ma2-svarsrad-stangning-2026-12-18.py)
    if (/<p class="facit-svar">(?:(?!<\/p>)[\s\S])*?(?:<\/div>|<p[ >]|<ol|<div)/.test(s)) fel.push(id + ' öppen');
  }
  assert.deepEqual(fel, []);
});

test('steglistor ligger i sin deluppgift och delmärkena går i ordning', () => {
  const fel = [];
  for (const q of BANK) {
    const s = q.s || '';
    if (/<\/ol><\/div><\/div><ol class="facit-steglista"/.test(s)) fel.push(q.id + ' lista');
    const m = [...s.matchAll(/<span class="facit-mark">([^<]*)<\/span>/g)].map((x) => x[1]);
    if (m.join('') !== m.map((_, i) => String.fromCharCode(97 + i) + ')').join('')) fel.push(q.id + ' ' + m.join(''));
  }
  assert.deepEqual(fel, []);
});

test('har en del en svarsrad har alla delar det', () => {
  const fel = [];
  for (const q of BANK) {
    const d = String(q.s || '').split('<div class="facit-del">').slice(1).map((x) => /class="facit-svar"/.test(x));
    // en gemensam svarsrad efter sista delen räknas till den delen
    if (d.some((x) => x) && !d.every((x) => x) && !d.slice(0, -1).every((x) => !x)) fel.push(q.id);
  }
  assert.deepEqual(fel, []);
});

test('svarsradernas innehåll', () => {
  assert.match(svar(Q['2.123'].s), /x=0\\\) eller \\\(x=5/);
  assert.match(svar(Q['2.123'].s), /x=0\\\) eller \\\(x=-4/);
  assert.match(svar(Q['3.400'].s), /12 m/);
  assert.match(svar(Q['5.92'].s), /T\(x\)=-x\+40/);
  assert.match(svar(Q['3.440'].s), /BF=7\{,\}5/);
  assert.match(svar(Q['3.440'].spelDelar[0].s), /likformiga/);
  assert.match(svar(Q['2.706'].spelDelar[0].s), /2 cm/);
  assert.match(svar(Q['1.02'].s), /^Svar: a\) \\\(a=4\\\) b\)/);
  assert.equal(rader(Q['2.625'].s).length, 3); // ett svar i varje del sedan delsvar-2026-12-18
  assert.match(svar(Q['4.146'].s), /88\{,\}5/);
  assert.doesNotMatch(Q['1.55'].s, /-1,5|9,6,3,0/);
});

test('rättelser i facit', () => {
  assert.doesNotMatch(Q['2.123'].s, /x=0,5|x=0,-4/);
  assert.doesNotMatch(Q['2.256'].s, /x=0,4|x=0,-3/);
  assert.match(Q['2.69'].s, /=0\{,\}2\\\]/);
  assert.doesNotMatch(Q['2.510'].s, /1,09/);
  assert.doesNotMatch(Q['3.511'].s + Q['3.446'].s, /Kommunikation \(1 A-poäng\)/);
  assert.doesNotMatch(Q['1.327'].s + Q['2.787'].s + Q['3.413'].s + Q['4.308'].s, /lodrät|vågrät/);
  assert.match(Q['2.616'].s, /Uttrycket i a\) ger/);
  assert.match(Q['3.457'].s, /rätvinklig enligt a\), med kateterna/);
  // 2.625: stegen för den sammanlagda ytan hör till b)
  const b = Q['2.625'].s.split('<span class="facit-mark">b)</span>')[1].split('<div class="facit-del">')[0];
  assert.match(b, /Den sammanlagda ytan\./);
  assert.match(b, /sqrt\[3\]\{n\}=3/);
});
