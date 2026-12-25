/* Kvalitetslyftet omgång 288: frågan ställs direkt, inte som "För f(x)=…, bestäm …". Se fragan-forst-2026-12-25.py. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const FILER = {ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2'};
const B = Object.fromEntries(Object.entries(FILER).map(([k, f]) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return [k, Object.values(w).find(Array.isArray).filter(q => !q.historisk)]; }));
const ren = h => (h || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<\/p>|<\/?li>|<br>/g, '\n').replace(/<[^>]+>/g, '');

test('ingen mattefråga börjar med "För/I/När <formel>, bestäm/vilken/hur …"', () => {
  const fel = [];
  for (const [k, bank] of Object.entries(B)) for (const q of bank) for (const t of [q.t, q.spelIntro, ...(q.spelDelar || []).flatMap(d => [d.t, d.fraga])])
    if (/(?:^|[\n.] ?)(?:För|I|När|Av|Med)\b(?:(?![.?](?:\s|$))[^\n])*[,:] (?:bestäm|beräkna|vad är|vilken|vilket|vilka|hur (?:stor|mycket|många|lång))\b/.test(ren(t))) fel.push(`${k} ${q.id}`);
  assert.deepEqual([...new Set(fel)], []);
});

test('omskrivna frågor har kvar sina givna uttryck', () => {
  const t = (k, id) => B[k].find(q => q.id === id).t;
  assert.match(t('mato2', '2.493'), /Bestäm \\\(f'\(-1\)\\\) då \\\(f\(x\)=x\^4-2x\^2\+7\\\)\./);
  assert.match(t('matf1', '4.495'), /P=40/);
  assert.match(t('ma1', '3.250'), /20 000 kr i ett år/);
});
