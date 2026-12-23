/* Kvalitetslyftet omgång 132: fler föremål än "En låda" och "Ett föremål" i fysiken. Se tools/fler-foremal-fysik-2026-12-23.py. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const B = { fy1: bank('uppgifter.js'), fy2: bank('uppgifter2.js') };
const ren = s => (s || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ');
const RADER = [];
let kurs;
for (const rad of fs.readFileSync(path.join(__dirname, 'fler-foremal-fysik-2026-12-23.txt'), 'utf8').split(/\r?\n/)) {
  if (rad.startsWith('# ')) kurs = rad.slice(2).trim();
  else if (rad.trim()) RADER.push([kurs, ...rad.split(' | ')]);
}
const hela = q => [q.t, q.s, q.ledtrad, q.spelIntro, ...(q.alternativ || []).flatMap(a => [a.txt, a.kommentar]), ...(q.spelDelar || []).flatMap(d => [d.t, d.fraga, d.s, d.ledtrad])].map(ren).join(' ');

test('Listans kort använder samma sak i fråga, facit och ledtråd', () => {
  const fel = [];
  for (const [k, id, gammal] of RADER) {
    const q = B[k].find(q => q.id === id), lada = /låda/i.test(gammal);
    // "föremålens totala laddning" i 8.299 gäller båda tillsammans, och 8.295 förklarar vad ett neutralt föremål är.
    if ((lada ? /låd/i : /(?<!neutralt )föremål(?!ens)/i).test(hela(q))) fel.push(`${k} ${id}`);
    if (lada) assert.ok(!/<svg/.test(q.t), `${id} har en figur som visar en låda`);
  }
  assert.deepEqual([...new Set(fel)], []);
});

test('Högst en tredjedel av friktionskorten börjar med "En låda"', () => {
  const alla = B.fy1.filter(q => q.omr === 'friktion' && !q.historisk), lada = alla.filter(q => /^\s*En (?:liten |tung )?låda/.test(ren(q.t)));
  assert.ok(lada.length * 3 <= alla.length, `${lada.length} av ${alla.length}`);
});

test('Högst en av tjugo uppgifter om Arkimedes princip börjar med "Ett föremål"', () => {
  const alla = B.fy1.filter(q => q.omr === 'arkimedes' && !q.historisk), abstrakt = alla.filter(q => /^\s*Ett (?:stelt )?föremål/.test(ren(q.t)));
  assert.ok(abstrakt.length * 20 <= alla.length, abstrakt.map(q => q.id).join(' '));
});
