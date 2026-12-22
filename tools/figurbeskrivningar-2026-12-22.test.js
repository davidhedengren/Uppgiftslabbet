/* Kvalitetslyftet omgång 34: varje figur i de sex bankerna har en beskrivning för skärmläsare, och beskrivningen
   avslöjar inte krafter som eleven själv ska rita ut. Se tools/figurbeskrivningar-2026-12-22.py. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const ROT = path.join(__dirname, '..');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(ROT, f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const FILER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const texter = x => typeof x === 'string' ? [x] : x && typeof x === 'object' ? Object.values(x).flatMap(texter) : [];
const etikett = svg => (svg.slice(0, svg.indexOf('>')).match(/ aria-label="([^"]*)"/) || [])[1];

test('Alla figurer har en beskrivning eller är märkta som dekoration', () => {
  const fel = [];
  for (const f of FILER) for (const u of bank(f)) {
    if (u.historisk) continue;
    for (const t of texter(u)) for (const [svg] of t.matchAll(/<svg[\s\S]*?<\/svg>/g)) {
      const huvud = svg.slice(0, svg.indexOf('>'));
      if (/aria-hidden|aria-labelledby/.test(huvud) || /<title/.test(svg)) continue;
      if (!etikett(svg)?.trim()) fel.push(`${f} ${u.id}`);
    }
  }
  assert.deepEqual([...new Set(fel)], []);
});

test('Kort där eleven ska rita krafterna har ingen beskrivning som räknar upp dem', () => {
  const fel = [];
  for (const u of bank('uppgifter')) {
    if (u.historisk || !/Rita och namnge/.test(u.t)) continue;
    for (const [svg] of u.t.matchAll(/<svg[\s\S]*?<\/svg>/g)) if (/[Tt]yngdkraft|[Nn]ormalkraft|[Ff]riktionskraft|[Ss]pännkraft|[Ll]yftkraft/.test(etikett(svg) || '')) fel.push(u.id);
  }
  assert.deepEqual(fel, []);
});

test('Beskrivningarna i textfilen står i bankerna', () => {
  const NAMN = {fy1: 'uppgifter', ma1: 'uppgifterma1', mato1: 'uppgiftermato1'}, finns = {};
  for (const k in NAMN) finns[k] = new Map(bank(NAMN[k]).map(u => [u.id, texter(u).join('')]));
  for (const rad of fs.readFileSync(path.join(__dirname, 'figurbeskrivningar-2026-12-22.txt'), 'utf8').trim().split(/\r?\n/)) {
    const [huvud, text] = [rad.slice(0, rad.indexOf(' | ')), rad.slice(rad.indexOf(' | ') + 3)], [kurs, id] = huvud.split(' ');
    assert.ok(finns[kurs].get(id).includes(`aria-label="${text}"`), `${kurs} ${id}`);
  }
});
