'use strict';
// Omgång 111: ett kort skriver samma fyrsiffriga tal på ett sätt, och årtal och sekel delas aldrig.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const las = (fil) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w); return Object.values(w)[0].filter((q) => !q.historisk); };
const BANKER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const FALT = new Set(['t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion', 'spelDelar', 'alternativ']);
const text = (o) => typeof o === 'string' ? o : Array.isArray(o) ? o.map(text).join(' ¦ ') : o && typeof o === 'object' ? Object.keys(o).filter((k) => FALT.has(k)).map((k) => text(o[k])).join(' ¦ ') : '';
const ren = (q) => text(q).replace(/<(svg|code|pre)[\s\S]*?<\/\1>|<img[^>]*>/g, ' ').replace(/<[^>]+>/g, ' ');

for (const b of BANKER) test(b + ': samma tal skrivs inte både 1000 och 1 000 i ett kort', () => {
  for (const q of las(b)) {
    const x = ren(q);
    const ihop = new Set([...x.matchAll(/(?<![\d.,^_#}])([1-9]\d{3})(?![\d_])(?!\)_)(?!-?tal)/g)].map((m) => m[1]));
    for (const m of x.matchAll(/(?<![\d,}])(?<!\\,)([1-9])(?:\\,|\u00a0| )(\d{3})(?!\d)(?!(?:\\,|[\u00a0 ])\d{3})/g)) assert.ok(!ihop.has(m[1] + m[2]), `${b} ${q.id}: ${m[1]} ${m[2]}`);
    assert.doesNotMatch(x, /\d[\u00a0 ]\d00-tal/, b + ' ' + q.id);
  }
});
