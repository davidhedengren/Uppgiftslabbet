'use strict';
/*
 * Kvalitetslyftet fas 5 (2026-12-18): svarsrad i Ma4-facit, kapitel för kapitel, standardform för svarsraden och
 * delar på plats. Bygg: tools/mato2-svarsrader-2026-12-18.py. Logg: agent/MATO2_SVARSRADER_2026-12-18.md.
 */
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato2.js'), 'utf8'), c);
const BANK = JSON.parse(JSON.stringify(c.window.BANKMATO2));
const Q = Object.fromEntries(BANK.map((q) => [q.id, q]));
const ren = (s) => String(s || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
const rader = (s) => (String(s || '').match(/<p class="facit-svar">[\s\S]*?<\/p>/g) || []);
const svar = (s) => ren(rader(s).join(' '));
const alla = () => BANK.flatMap((q) => [[q.id, q.s], ...(q.spelDelar || []).map((d, i) => [q.id + '#' + i, d.s])])
  .filter(([, s]) => s);

// Kapitel (fältet kap) där alla facit och deluppgifter har svarsrad.
const KLARA = new Set([1, 2, 3, 4, 5]);

test('varje facit och deluppgift i de klara kapitlen har en svarsrad', () => {
  const fel = [];
  for (const q of BANK) {
    if (!KLARA.has(q.kap)) continue;
    if (q.s && !/class="facit-svar"/.test(q.s)) fel.push(q.id);
    (q.spelDelar || []).forEach((d, i) => { if (d.s && !/class="facit-svar"/.test(d.s)) fel.push(q.id + '#' + i); });
  }
  assert.deepEqual(fel, []);
});

test('svarsraden har standardformen och står inte i ett steg', () => {
  const fel = [];
  for (const [id, s] of alla()) {
    for (const r of rader(s)) {
      if (!/^<p class="facit-svar"><strong>Svar:<\/strong> \S/.test(r) || /&nbsp;|\\\[/.test(r)) fel.push(id);
    }
    if (/Svar:/.test(s.replace(/<p class="facit-svar">[\s\S]*?<\/p>/g, ''))) fel.push(id + ' utanför');
  }
  assert.deepEqual(fel, []);
});

test('steglistor ligger i sin deluppgift, delmärkena går i ordning och alla delar har svar', () => {
  const fel = [];
  for (const q of BANK) {
    const s = q.s || '';
    if (/<\/ol><\/div><\/div><ol class="facit-steglista"/.test(s)) fel.push(q.id + ' lista');
    const m = [...s.matchAll(/<span class="facit-mark">([^<]*)<\/span>/g)].map((x) => x[1]);
    if (m.join('') !== m.map((_, i) => String.fromCharCode(97 + i) + ')').join('')) fel.push(q.id + ' ' + m.join(''));
    const d = s.split('<div class="facit-del">').slice(1).map((x) => /class="facit-svar"/.test(x));
    if (d.some((x) => x) && !d.every((x) => x)) fel.push(q.id + ' delsvar');
  }
  assert.deepEqual(fel, []);
});

test('svarsradernas innehåll', () => {
  assert.match(svar(Q['1.04'].s), /A=/);
  assert.match(svar(Q['1.688'].s), /45\^\\circ.*225\^\\circ/);
  assert.match(svar(Q['1.24'].s), /17\}\{8\}/);
  assert.match(svar(Q['1.11'].s), /4 sekunder/);
  assert.match(svar(Q['2.106'].s), /maximipunkt vid \\\(x=1/);
  assert.match(svar(Q['4.195'].s), /a=3\\\) och \\\(b=2/);
  assert.match(svar(Q['4.137'].s), /\\sqrt\{13\}/);
  assert.match(svar(Q['4.05'].s), /1-i.*z\^4-2z\^3/);
  assert.match(svar(Q['1.699'].s), /150\^\\circ\+n/);
});

test('kapitel 2: svar per del och i spelläget', () => {
  assert.match(svar(Q['1.35'].s), /10 och minsta värdet är 4/);
  assert.equal((Q['1.35'].s.match(/class="facit-del"/g) || []).length, 4);
  assert.match(svar(Q['2.85'].spelDelar[3].s), /-10e\^\{-2x\}/);
  assert.match(svar(Q['1.490'].spelDelar[2].s), /c=15/);
  assert.match(svar(Q['2.24'].s), /p'\(x\)=6\(5-2x\)\^\{-4\}/);
  assert.doesNotMatch(Q['1.93'].spelDelar[1].s, /2\*\\pi/);
});

test('svar i räknarformat är omskrivna', () => {
  const fel = [];
  for (const [id, s] of alla()) {
    for (const r of rader(s)) {
      const t = r.replace(/\\\([\s\S]*?\\\)/g, '');
      if (/\*|\bsqrt|\)\/\(/.test(t)) fel.push(id);
    }
  }
  assert.deepEqual(fel, []);
});

test('kapitel 3: svar per del och samlade svar', () => {
  assert.match(svar(Q['2.65'].s), /12x\^3\+2.*4e\^x/);
  assert.match(svar(Q['2.36'].spelDelar[1].s), /x=2/);
  assert.match(svar(Q['2.64'].s), /a\).*b\).*c\)/);
  assert.match(svar(Q['1.01'].s), /Amplituden är 5.*minsta värdet är/);
  assert.match(svar(Q['2.267'].spelDelar[1].s), /8\{,\}472/);
  assert.equal(rader(Q['4.09'].s).length, 4);
});

test('kapitel 4: svar per del och rättade formler', () => {
  assert.equal(rader(Q['3.12'].s).length, 4);
  assert.match(svar(Q['3.12'].spelDelar[1].s), /x\^4-x\^2/);
  assert.match(svar(Q['3.10'].s), /a\) 92 liter.*b\) 9,2 liter\/min/);
  assert.match(svar(Q['3.11'].s), /Integralen är 4|geometriska arean är 4/);
  assert.doesNotMatch(Q['3.135'].s, /sannolikheter/);
  assert.match(Q['3.36'].s, /\\\(\(-\\cos\\pi\)-\(-\\cos0\)/);
  assert.match(Q['3.96'].s, /\\int_0\^1x\/2/);
});

test('kapitel 5: rätt facit på rätt kort', () => {
  assert.match(svar(Q['4.416'].s), /z=3\+4i/);
  assert.match(svar(Q['4.417'].s), /a\^2\+b\^2=\|z\|\^2/);
  assert.match(svar(Q['4.418'].s), /\(b\+4\)\+bi/);
  assert.match(svar(Q['4.426'].s), /ligger utanför/);
  assert.match(svar(Q['4.428'].s), /y=x/);
  const samma = ['4.416', '4.417', '4.418', '4.425', '4.426', '4.428'].map((id) => Q[id].s);
  assert.equal(new Set(samma).size, samma.length);
});

test('kapitel 5: delar, uppräkningar och koefficienten 1', () => {
  for (const id of ['4.47', '4.187', '4.189', '4.210']) {
    assert.equal(rader(Q[id].s).length, (Q[id].spelDelar || []).length, id);
  }
  for (const [id, s] of alla()) {
    assert.doesNotMatch(s, /=0\{,\}1,\\[ld]?dots|2\{,\}2i/, id);
  }
  for (let n = 223; n <= 246; n++) {
    assert.doesNotMatch(Q['4.' + n].t + Q['4.' + n].s, /[+-] ?1i\b|\+0i\b/, '4.' + n);
  }
});

test('rättelser i facit', () => {
  assert.deepEqual(alla().filter(([, s]) => /\\'/.test(s)).map(([id]) => id), []);
  assert.match(Q['4.05'].s, /Därför måste även \\\(1-i\\\) och \\\(-2i\\\) vara rötter\./);
  assert.doesNotMatch(Q['1.510'].s, /Nyckelidé/);
  assert.match(Q['1.510'].s, /2\\sin\^2x/);
  assert.doesNotMatch(Q['1.294'].s.replace(/<p class="facit-svar">[\s\S]*?<\/p>/g, ''), /<strong>/);
  assert.match(svar(Q['4.624'].s), /Integralen är positiv/);
});
