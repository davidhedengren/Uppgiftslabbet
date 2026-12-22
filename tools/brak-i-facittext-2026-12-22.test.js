/* Kvalitetslyftet omgång 37: bråk i facit skrivs som bråk, och inga verktygskommandon är delade av formeltecken.
   Se tools/brak-i-facittext-2026-12-22.py. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const ROT = path.join(__dirname, '..');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(ROT, f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter(u => !u.historisk); };
const FILER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const lop = h => String(h || '').replace(/<(svg|table|pre|code)[\s\S]*?<\/\1>/g, ' ').replace(/<p class="facit-svar">[\s\S]*?<\/p>/g, ' ')
  .replace(/\\\[[\s\S]*?\\\]/g, ' ').replace(/\\\([\s\S]*?\\\)/g, ' § ').replace(/<[^>]+>/g, '\n');
const alla = fn => FILER.flatMap(f => bank(f).flatMap(u => fn(u).map(x => `${f} ${u.id}: ${x.trim().slice(0, 90)}`)));

test('Räkningar med snedstreck står som bråk i facit', () => {
  assert.deepEqual(alla(u => lop(u.s).split('\n').filter(r => /\d\)? ?\/ ?\(?\d[\d,  ·)]* ?[=≈]/.test(r))), []);
});
test('Ordformler i rubriker skrivs som bråk', () => {
  assert.deepEqual(alla(u => [...String(u.s).matchAll(/<p class="facit-rubrik">(.*?)<\/p>/g)].map(m => m[1]).filter(r => /^[A-ZÅÄÖ][a-zåäö ]+ = [a-zåäö ]+ \/ [a-zåäö]/.test(r) && !/MEDEL|summa \/ 4/.test(r))), []);
});
test('Inga formeltecken inne i verktygskommandon eller decimaltal', () => {
  assert.deepEqual(alla(u => [u.t, u.s, u.ledtrad, ...(u.spelDelar || []).flatMap(d => [d.t, d.fraga, d.s, d.ledtrad])].filter(Boolean)
    .flatMap(t => String(t).replace(/<svg[\s\S]*?<\/svg>/g, ' ').match(/\d[.,]\\\(.{0,20}|Integral\([^()]*\\\(.{0,20}/g) || [])), []);
});
