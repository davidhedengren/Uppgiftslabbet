// Ett svar i varje facit-del i Ma2, Matf1 och Ma3c (kvalitetslyftet, 2026-12-18).
'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const rot = path.join(__dirname, '..');
const las = (fil, namn) => {
  const c = { window: {} };
  vm.runInNewContext(fs.readFileSync(path.join(rot, fil), 'utf8'), c);
  return c.window[namn];
};
const BANKER = {
  ma2: las('uppgifterma2.js', 'BANKMA2'),
  matf1: las('uppgiftermatf1.js', 'BANKMATF1'),
  ma3c: las('uppgiftermato1.js', 'BANKMATO1'),
};
const kort = (bank, id) => BANKER[bank].find((q) => q.id === id);
const rader = (s) => [...String(s || '').matchAll(/<p class="facit-svar">(.*?)<\/p>/gs)].map((m) => m[1]);
const delar = (s) => String(s || '').split('<div class="facit-del">').slice(1);
const balans = (s, t) => (s.match(new RegExp('<' + t + '[ >]', 'g')) || []).length - (s.match(new RegExp('</' + t + '>', 'g')) || []).length;

for (const [namn, bank] of Object.entries(BANKER)) {
  test(namn + ': har en del ett svar så har alla delar det', () => {
    for (const q of bank) {
      const d = delar(q.s);
      if (d.length < 2 || !rader(q.s).length) continue;
      d.forEach((x, i) => assert.equal(rader(x).length > 0, true, q.id + ' del ' + (i + 1)));
    }
  });

  test(namn + ': svaret står sist i sin del, och inga steg ligger utanför delarna', () => {
    for (const q of bank) {
      const d = delar(q.s);
      if (d.length < 2 || !rader(q.s).length) continue;
      d.forEach((x, i) => {
        const slut = x.lastIndexOf('<p class="facit-svar">');
        assert.doesNotMatch(x.slice(slut), /<li>|<ol/, q.id + ' del ' + (i + 1));
      });
    }
  });

  test(namn + ': facit är hel HTML', () => {
    for (const q of bank) {
      for (const t of ['div', 'ol', 'li', 'p', 'strong']) assert.equal(balans(String(q.s || ''), t), 0, q.id + ' <' + t + '>');
    }
  });

  test(namn + ': uppräkningar är inte skrivna som decimaltal', () => {
    for (const q of bank) {
      for (const s of [q.t, q.s, ...(q.spelDelar || []).flatMap((e) => [e.fraga, e.s])]) {
        assert.doesNotMatch(String(s || ''), /\d\{,\}\d+,\s*\\[ld]?dots/, q.id);
        assert.doesNotMatch(String(s || ''), /\\sqrt(?:\d|\{\d+\})(?:\/\d)?\{,\}/, q.id);
      }
    }
  });
}

test('svaren står i rätt del', () => {
  const svar = (bank, id) => delar(kort(bank, id).s).map((x) => rader(x).join(' '));
  const a = svar('ma2', '5.56');
  assert.match(a[0], /8 och 12/);
  assert.match(a[1], /12 personer/);
  assert.match(a[2], /100 par/);
  assert.match(svar('ma2', '5.62')[0], /a=2000/);
  assert.match(svar('matf1', '4.43')[1], /y''\+6y'\+9y=0/);
  assert.match(svar('ma3c', '3.293')[1], /14,7/);
  assert.equal(svar('ma3c', '1.214').length, 3);
  assert.equal(svar('ma2', '2.620').length, 3);
});
