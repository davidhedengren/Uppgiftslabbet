'use strict';
/*
 * Kvalitetslyftet fas 5 (2026-12-18): svarsrad i alla Matf1-facit och deluppgifter, allmänna mallsteg ersatta och
 * decimalkomma i formler. Bygg: tools/matf1-svarsrader-2026-12-18.py. Logg: agent/MATF1_SVARSRADER_2026-12-18.md.
 */
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermatf1.js'), 'utf8'), c);
const BANK = JSON.parse(JSON.stringify(c.window.BANKMATF1));
const Q = Object.fromEntries(BANK.map((q) => [q.id, q]));
const ren = (s) => String(s || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
const svar = (id) => ren((Q[id].s.match(/<p class="facit-svar">[\s\S]*?<\/p>/g) || []).join(' '));

test('varje Matf1-facit och varje deluppgift i spelläget har en svarsrad', () => {
  assert.deepEqual(BANK.filter((q) => q.s && !/class="facit-svar"/.test(q.s)).map((q) => q.id), []);
  const delar = [];
  for (const q of BANK) {
    (q.spelDelar || []).forEach((d, i) => {
      if (d.s && !/class="facit-svar"/.test(d.s)) delar.push(q.id + '#' + i);
    });
  }
  assert.deepEqual(delar, []);
});

test('svarsraden står sist i facit eller sist i varje del', () => {
  for (const q of BANK) {
    if (!q.s) continue;
    const delar = q.s.split('<div class="facit-del">').slice(1);
    if (delar.length && delar.every((d) => /class="facit-svar"/.test(d))) {
      for (const d of delar) assert.match(d, /<p class="facit-svar">[\s\S]*?<\/p><\/div><\/div>/, q.id);
    } else {
      // Äldre delformat <ol type="a"> med svarsrad sist i varje punkt, och en figur som avslutar facit, godtas.
      const utanFigur = q.s.replace(/<span class="fig">[\s\S]*<\/span>$/, '');
      assert.match(utanFigur, /<p class="facit-svar">(?:(?!<\/p>)[\s\S])*<\/p>((<\/div>)+|<\/li><\/ol><\/div>)$/, q.id);
    }
  }
});

test('inga allmänna mallsteg som inte passar uppgiften', () => {
  const mallar = [
    'Kontrollera genom att multiplicera tillbaka faktorerna',
    'Kongruensen eller faktoriseringen visar att resten är 0',
    'beskriver samma element/regioner',
    'De genomförda stegen leder till det efterfrågade påståendet',
    'Kontrollera enheterna efter deriveringen',
    'Kontrollera att varje Eulersteg',
    'Kontrollera både differentialekvationen och samtliga begynnelsevillkor',
  ];
  for (const m of mallar) assert.deepEqual(BANK.filter((q) => JSON.stringify(q).includes(m)).map((q) => q.id), [], m);
  for (const id of ['2.114', '2.158', '2.207']) {
    assert.match(Q[id].s, /Euklides algoritm/);
    assert.doesNotMatch(Q[id].s, /Primtalsfaktorisera/);
  }
});

test('svarsraderna svarar på frågan', () => {
  assert.match(svar('1.47'), /^Svar: 128 elever\.$/);
  assert.match(svar('2.24'), /Måndag/);
  assert.match(svar('2.106'), /3k-1/);
  assert.match(svar('3.309'), /-0\{,\}75/); // stegen glider långsammare sedan omgång 234
  assert.match(svar('4.98'), /3e\^x\+e\^\{2x\}/);
  assert.equal((Q['1.05'].s.match(/class="facit-svar"/g) || []).length, 3);
});

test('innehållsfel rättade', () => {
  assert.match(Q['2.102'].s, /k=.*0\{,\}5/);
  assert.doesNotMatch(Q['2.127'].s, /\bq\b/); // kvoten heter k på hela kortet, som på formelbladet
  assert.match(Q["4.39"].s, /\(0\{,\}5;\\ 1\{,\}5\)/);
  assert.match(Q['4.400'].s, /y=x\^2\+3x\+C_2/);
  assert.equal((Q['2.156'].s.match(/<div class="facit-del">/g) || []).length, 2);
  assert.doesNotMatch(Q['3.309'].t, /lodrät/);
  assert.equal(Q['3.309'].kgInstruktion, 'Uppåt längs väggen räknas som positiv riktning.');
  assert.doesNotMatch(Q['4.479'].s, /[Pp]ositiva? riktning/);
});

test('decimaltal i formler skrivs med {,}', () => {
  const kvar = { '3.39': ['0,8', '1,4'], '4.19': ['1,5', '2,5'], '4.85': ['1,5'], '4.111': ['0,2', '0,6'],
    '3.112': ['1,2', '1,3'], '4.488': ['6,50', '1,98'], '4.39': ['0,25', '0,75'] };
  for (const [id, tal] of Object.entries(kvar)) {
    for (const f of ['t', 's']) {
      for (const m of (Q[id][f] || '').matchAll(/\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]/g)) {
        for (const t of tal) assert.ok(!(m[1] ?? m[2]).includes(t), id + ' ' + f + ' ' + t);
      }
    }
  }
});

test('ingen svarsrad används som rubrik, och inget svar ligger i en div', () => {
  assert.deepEqual(BANK.filter((q) => /<p class="facit-svar"><strong>[^<]*:<\/strong><\/p>/.test(q.s || '')).map((q) => q.id), []);
  assert.deepEqual(BANK.filter((q) => /<div class="facit-svar">/.test(q.s || '')).map((q) => q.id), []);
  assert.equal((Q['4.52'].s.match(/class="facit-svar"/g) || []).length, 2);
});
