'use strict';
// Kvalitetslyftet omgång 317: en ledtråd i Ma1 och Ma3c använder inte f(…) eller F(…) utan att namnet finns i frågan eller ledtråden.
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const las = (fil) => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter((q) => !q.historisk);
};
// Formeln för derivatans definition och regeln F(b)-F(a) är välkända. 1.1128 handlar om en funktion eleven själv ska hitta.
const UNDANTAG = { ma1: [], mato1: ['2.809', '3.476', '3.1120', '1.1128'] };

for (const [kurs, fil] of [['ma1', 'uppgifterma1.js'], ['mato1', 'uppgiftermato1.js']]) {
  test(`${kurs}: f och F är införda innan de används i ledtråden`, () => {
    const fel = [];
    for (const q of las(fil)) {
      if (UNDANTAG[kurs].includes(q.id)) continue;
      for (const [id, t, l] of [[q.id, q.t, q.ledtrad], ...(q.spelDelar ?? []).map((d) => [q.id + d.etikett, d.t ?? q.spelIntro + d.fraga, d.ledtrad])]) {
        const text = String(t).replace(/<svg[^]*?<\/svg>/g, (x) => [...x.matchAll(/>([^<]*)</g)].map((m) => m[1]).join(' ')).replace(/<[^>]+>/g, ' ');
        for (const [, namn] of (l ?? '').matchAll(/(?<![a-zA-Z\\])([fF])(?:'{1,2}|\^\{?\\prime(?:\\prime)?\}?)?\(/g)) {
          const finns = new RegExp(`(?<![a-zA-Z\\\\])${namn}(?![a-zA-Zåäö])`).test(text);
          const infors = new RegExp(`(?:[Kk]alla|[Ll]åt|[Ss]ätt|[Ss]kriv|[Ff]unktion(?:en)?)[^?]*?${namn}(?:\\(x\\))?\\\\\\)`).test(l);
          if (!finns && !infors) fel.push(`${id}: ${l}`);
        }
      }
    }
    assert.deepEqual([...new Set(fel)], []);
  });
}
