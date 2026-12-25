/* Kvalitetslyftet omgång 277: stavfel, talspråk och figurbeskrivningar som inte är hela meningar.
   Se stavfel-och-smaord-2026-12-25.py och raderna i figurbeskrivningar-2-2026-12-24.txt. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter(q => !q.historisk); };
const FILER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const TEXTFALT = ['t', 's', 'ledtrad', 'fraga', 'spelIntro', 'kgInstruktion', 'spelDelar', 'alternativ', 'txt', 'kommentar'];
const texter = x => typeof x === 'string' ? [x] : Array.isArray(x) ? x.flatMap(texter) : x && typeof x === 'object' ? TEXTFALT.flatMap(k => texter(x[k])) : [];

test('inga stavfel från listan och inget "nerför" eller "nertill"', () => {
  const fel = [];
  for (const f of FILER) for (const q of bank(f)) {
    const m = texter(q).join(' ').replace(/<img[^>]*>/g, '').match(/massskillnad|massaaxel|(?<!\p{L})tidskillnad|(?<!\p{L})ner(?:för|till)(?!\p{L})/iu);
    if (m) fel.push(`${f} ${q.id}: ${m[0]}`);
  }
  assert.deepEqual(fel, []);
});

test('figurbeskrivningen är skriven i hela meningar på svenska', () => {
  const fel = [];
  for (const f of FILER) for (const q of bank(f)) for (const t of texter(q)) for (const m of t.matchAll(/<svg[^>]*? aria-label="([^"]*)"/g)) {
    const a = m[1].replace(/&\w+;/g, '');
    if (/; \p{L}/u.test(a) || /(?:open|closed|string);/.test(a) || /^(?!p-V|a-t|v-t|s-t|y |x |f\(|g\()\p{Ll}/u.test(a)) fel.push(`${f} ${q.id}: ${a.slice(0, 60)}`);
  }
  assert.deepEqual([...new Set(fel)], []);
});
