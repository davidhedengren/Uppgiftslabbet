// Omgång 65: i uppgifter med flera delar har varje del i facit ett eget märke och en egen svarsrad.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const BANKER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
// Ma1 7.86 b) bygger på c), så stegen står i ordningen a, c, b.
const UNDANTAG = new Set(['uppgifterma1 7.86']);

test('delarna märks med facit-mark, inte i rubriken, och har var sin svarsrad', () => {
  const fel = [];
  for (const b of BANKER) {
    const w = {};
    new Function('window', fs.readFileSync(path.join(__dirname, '..', b + '.js'), 'utf8'))(w);
    for (const q of Object.values(w)[0]) {
      const id = `${b} ${q.id}`;
      if (typeof q.s !== 'string' || UNDANTAG.has(id)) continue;
      if (/facit-rubrik">\s*[a-h]\)/.test(q.s)) fel.push(`${id}: a) i rubriken`);
      const delar = q.s.split('<div class="facit-del">').slice(1);
      if (delar.length && !/facit-svar/.test(q.s)) fel.push(`${id}: saknar svarsrad`);
      if (delar.length > 1 && /<p class="facit-svar"><strong>Svar:<\/strong>\s*a\)[\s\S]*?\bb\)/.test(q.s)) fel.push(`${id}: hopskrivna svar`);
    }
  }
  assert.deepEqual(fel, []);
});
