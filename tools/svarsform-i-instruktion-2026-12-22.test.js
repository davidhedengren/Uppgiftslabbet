const test = require('node:test'), assert = require('node:assert'), fs = require('fs'), path = require('path');
const { execFileSync } = require('child_process');
const las = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const BANKER = ['uppgifter.js', 'uppgifter2.js', 'uppgifterma1.js', 'uppgiftermatf1.js', 'uppgiftermato1.js', 'uppgiftermato2.js'];
// Här är formuleringen själva uppgiften: "svara utan att räkna", eller att svara på a) i procent.
const UNDANTAG = new Set(['0.66', '0.309', '7.105', '5.142', '7.509']);

test('Svarsformen står inte i frågan', () => {
  const kvar = [];
  for (const f of BANKER) for (const q of las(f)) {
    if (UNDANTAG.has(q.id) && f === 'uppgifterma1.js') continue;
    const text = [q.t, q.spelIntro, ...(q.spelDelar || []).flatMap(d => [d.t, d.fraga])].join(' ').replace(/<svg[\s\S]*?<\/svg>/g, '');
    if (/(^|[\s>(])(Svara (i|med|som|på|utan)|Ange svaret|Ange slutsvaren)(?![\wåäö])/.test(text)) kvar.push(f + ' ' + q.id);
  }
  assert.deepStrictEqual(kvar, []);
});

test('Skriptet är infört', () => {
  const ut = execFileSync('python', ['-X', 'utf8', path.join(__dirname, 'svarsform-i-instruktion-2026-12-22.py')], { encoding: 'utf8' });
  assert.ok(!/ändrade kort: [1-9]|\d+ nya fält/.test(ut), ut);
});
