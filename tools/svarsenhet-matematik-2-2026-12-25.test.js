/* Kvalitetslyftet omgång 300: när facits svar har en tids- eller energienhet står enheten också vid svarsrutan. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter(q => !q.historisk && q.spel !== false && !q.alternativ); };
const SVAR = /^<strong>Svar:<\/strong>\s*(?:Efter |[Cc]irka |Under )*−?[\d,\u00a0 ]+\s(?:timmar|minuter|sekunder|dagar|dygn|veckor|månader|kJ|kWh|W|kW)\b/;

test('matematiksvar med tid eller energi har enhet vid rutan', () => {
  for (const f of ['uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) for (const q of bank(f)) (q.spelDelar || [q]).forEach((d, i) => {
    const vald = (x) => Array.isArray(q[x]) && d !== q ? q[x][i] : d === q ? q[x] : null;
    const rad = [...(d.s || '').matchAll(/<p class="facit-svar">([\s\S]*?)<\/p>/g)].map(m => m[1]).at(-1) || '';
    if (typeof (d.rättSvar ?? vald('rättSvar')) === 'number' && SVAR.test(rad)) assert.ok(d.svarEnhet ?? vald('svarEnhet') ?? (typeof q.svarEnhet === 'string' ? q.svarEnhet : null), `${f} ${q.id} ${d.etikett || ''} ${rad}`);
  });
});
