/* Kvalitetslyftet omgång 264: en deluppgift presenterar inte samma sak en gång till. Se .py och .txt med samma namn. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const ROT = path.join(__dirname, '..');
const FILER = {fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2'};
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(ROT, f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const ren = s => String(s || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/&nbsp;|\u00a0|\u202f/g, ' ').replace(/\s+/g, ' ').trim();

test('Raderna i listan är införda', () => {
  const B = {};
  for (const rad of fs.readFileSync(__filename.replace('.test.js', '.txt'), 'utf8').trim().split(/\r?\n/)) {
    const [kort, gammalt, nytt] = rad.split(' | '), [kurs, id] = kort.split(' ');
    B[kurs] ||= new Map(bank(FILER[kurs]).map(q => [q.id, q]));
    const text = JSON.stringify(B[kurs].get(id)).replaceAll('\\\\', '\\').replace(/\u00a0/g, ' ');
    if (!nytt.includes(gammalt)) assert.ok(!text.includes(gammalt), `${kort}: ${gammalt}`);
    assert.ok(text.includes(nytt), `${kort}: ${nytt}`);
  }
});

test('Delen börjar inte om med samma "En …" som den gemensamma texten', () => {
  // Kort där det verkligen är en ny sak: flera maskiner, atomer, ballonger, vikter …
  const NY = new Set(['fy1 5.21', 'fy1 9.34', 'fy1 7.139', 'fy1 6.482', 'fy1 6.506', 'fy1 5.486', 'fy1 4.928', 'fy1 4.935', 'matf1 2.614']);
  const fel = [];
  for (const [k, f] of Object.entries(FILER)) for (const q of bank(f)) {
    const intro = ren(q.spelIntro).toLowerCase();
    if (q.historisk || !intro || NY.has(`${k} ${q.id}`)) continue;
    for (const d of q.spelDelar || []) {
      const t = d.t === undefined ? `${intro} ${ren(d.fraga)}` : ren(d.t);
      if (!t.toLowerCase().startsWith(intro)) continue; // delen visas utan den gemensamma texten och ska säga allt själv
      const m = t.slice(intro.length).trim().match(/^(En|Ett) (?!annan|annat|likadan|av )([\p{Ll}\d-]+)(?= (?:med|har|ger|får|är|visar|tar|använder|frigör|uträttar|rör|rullar|innehåller) )/u);
      if (m && new RegExp(`(?<![\\p{L}\\d])${m[1].toLowerCase()} (?:\\p{Ll}+ )?${m[2]}(?![\\p{L}\\d])`, 'u').test(intro)) fel.push(`${k} ${q.id}${d.etikett}: ${m[0]}`);
    }
  }
  assert.deepEqual(fel, []);
});
