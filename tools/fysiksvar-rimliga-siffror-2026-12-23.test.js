/* Kvalitetslyftet omgång 131: fysiksvar med rimligt många siffror. Se tools/fysiksvar-rimliga-siffror-2026-12-23.py. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');

test('Svarsraden i mekanik och ellära har högst fyra värdesiffror om inte uppgiften ber om fler', () => {
  // Undantag: 5.470 handlar om skillnaden mellan 4,9979 J och 5,000 J, 8.5 och 8.94 räknar ut kWh och kronor.
  const UNDANTAG = new Set(['5.470', '8.5', '8.94', '3.237']);
  const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '../uppgifter.js'), 'utf8'))(w);
  const fel = [];
  for (const q of w.BANK) {
    if (q.historisk || !/^[3458]\./.test(q.id) || UNDANTAG.has(q.id)) continue;
    const t = JSON.stringify([q.t, q.kgInstruktion, ...(q.spelDelar || []).map(d => [d.t, d.fraga, d.kgInstruktion])]).replace(/<svg[\s\S]*?<\/svg>/g, '');
    if (/exakt|decimal|värdesiffr|avrund/i.test(t)) continue;
    for (const [, rad] of (q.s || '').matchAll(/<p class="facit-svar">([\s\S]*?)<\/p>/g)) {
      const a = rad.replace(/<[^>]+>/g, '').replace(/\{,\}/g, ',').replace(/(\d)(?:\\,|[ \u00a0])(?=\d{3}(?!\d))/g, '$1');
      for (const x of a.match(/\d+,\d+/g) || []) if (x.replace(',', '').replace(/^0+/, '').length >= 5) fel.push(`${q.id}: ${x}`);
    }
  }
  assert.deepEqual(fel, []);
});
