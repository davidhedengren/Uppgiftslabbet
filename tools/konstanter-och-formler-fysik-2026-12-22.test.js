/* Kvalitetslyftet omgång 35: ett tabellvärde som facit räknar med står i frågan eller i instruktionen, och en ledtråd
   hänvisar inte till en tabell som inte finns på kortet. Se tools/konstanter-och-formler-fysik-2026-12-22.py. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const ROT = path.join(__dirname, '..');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(ROT, f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const ren = h => String(h || '').replace(/<svg[\s\S]*?<\/svg>/g, m => ' ' + [...m.matchAll(/>([^<]+)</g)].map(x => x[1]).join(' ') + ' ').replace(/<[^>]+>/g, ' ').replace(/\{,\}/g, ',').replace(/[\u00a0\u202f]/g, ' ');
const delar = u => u.spelDelar?.length
  ? u.spelDelar.map(d => ({namn: `${u.id}${d.etikett}`, s: d.s, ledtrad: d.ledtrad, fraga: ren([d.t, u.spelIntro, d.fraga, d.kgInstruktion].join(' '))}))
  : [{namn: u.id, s: u.s, ledtrad: u.ledtrad, fraga: ren([u.t, u.kgInstruktion].join(' '))}];
const VARDEN = {
  uppgifter: [[/sqrt\{2h\/1,62|&g=1,62/, /1,62/], [/9,46\d?\\cdot ?10\^\{15\}/, /9,46/, /meter är ett ljusår/]],
  uppgifter2: [[/6,96\\cdot ?10\^8/, /6,96/], [/3,83\\cdot ?10\^\{26\}/, /3,83/], [/(?<!\d)5772(?!\d)/, /5 ?772/, /solens yttemperatur/i],
    [/1,989\\cdot ?10\^\{30\}/, /1,989/], [/3,086\\cdot ?10\^\{19\}/, /3,086/], [/1,496\\cdot ?10\^\{11\}/, /1,496/], [/1,90\\cdot ?10\^\{27\}/, /1,90/]],
};

for (const f in VARDEN) test(`${f}: värden som facit räknar med är givna`, () => {
  const fel = [];
  for (const u of bank(f)) if (!u.historisk) for (const d of delar(u)) for (const [i, given, sokt] of VARDEN[f])
    if (i.test(ren(d.s)) && !given.test(d.fraga) && !sokt?.test(d.fraga)) fel.push(`${d.namn} ${given.source}`);
  assert.deepEqual(fel, []);
});

test('Fysikens ledtrådar hänvisar inte till en tabell som saknas', () => {
  const fel = [];
  for (const f of ['uppgifter', 'uppgifter2']) for (const u of bank(f)) if (!u.historisk && !/<table|<img/.test(u.t)) for (const d of delar(u))
    if (/enligt tabellen|i tabellen över|den givna formeln/.test(ren(d.ledtrad)) && !/tabell/i.test(d.fraga)) fel.push(d.namn);
  assert.deepEqual(fel, []);
});
