/* Kvalitetslyftet omgång 129: samma enhet skrivs på samma sätt vid svarsrutan.
   Se tools/enheter-ett-skrivsatt-2026-12-23.py. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const BANKER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'].map(f => {
  const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return [f, Object.values(w).find(Array.isArray)];
});
const alla = function* () { for (const [f, B] of BANKER) for (const q of B) if (!q.historisk) for (const o of [q, ...(q.spelDelar || [])]) yield [`${f} ${q.id}${o === q ? '' : o.etikett}`, o]; };

test('svarEnhet: liter med ord, tid med symbol, snedstreck i stället för "per"', () => {
  const fel = [];
  for (const [id, o] of alla()) for (const e of [o.svarEnhet].flat(3)) {
    if (typeof e === 'string' && /^l$|^l\/|\/(?:timme|minut|sekund|dag\b.*per)|^gram|(?<!^liter) per /.test(e)) fel.push(`${id}: ${e}`);
  }
  assert.deepEqual(fel, []);
});

test('Svarsraden skriver liter med ord när svarsrutan gör det', () => {
  const fel = [];
  for (const [id, o] of alla()) {
    if (![o.svarEnhet].flat(3).some(e => /^liter/.test(e || ''))) continue;
    for (const m of (o.s || '').matchAll(/<p class="facit-svar">([\s\S]*?)<\/p>/g)) if (/\\?\)? l(?:\/min|\/h)?\s*\.?\s*$/.test(m[1].replace(/<[^>]+>/g, '')) && !/0\.1357|0\.1360/.test(id)) fel.push(`${id}: ${m[1]}`);
  }
  assert.deepEqual(fel, []);
});
