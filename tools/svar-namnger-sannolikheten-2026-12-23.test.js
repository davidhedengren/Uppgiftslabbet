// Omgång 179: svaret på "Hur stor är sannolikheten …?" säger vad talet är. Detsamma gäller förändringskvoter,
// riktningskoefficienter, gränsvärden, medelvärden, amplituder och integraler.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const ren = (x) => (x || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
const TAL = /^(?:cirka )?(?:\\\()?[-−]?[\d{},\\ \u00a0]*(?:\\d?frac\{?-?\d+\}?\{?\d+\}?)?(?:\\\))?(?:[ \u00a0]?%)?\.?$/i;
const NAMN = /förändringshastighet|kvoten|riktningskoefficient|amplitud|medelvärde|median|standardavvikelse|väntevärde|sannolikhet|gränsvärde|integral/;
test('Svarsraden säger vad talet är', () => {
  const fel = [];
  for (const f of ['uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
    const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w);
    for (const q of Object.values(w).find(Array.isArray)) {
      if (q.historisk || q.alternativ) continue;
      const delar = q.spelDelar?.length ? q.spelDelar.filter((d) => !d.alternativ).map((d) => [q.id + d.etikett, d.fraga || d.t, d.s]) : /<li>/.test(q.t) ? [] : [[q.id, q.t, q.s]];
      for (const [id, t, s] of delar) {
        const svar = [...(s || '').matchAll(/<strong>Svar:<\/strong> ?([\s\S]*?)<\/p>/g)];
        if (svar.length !== 1 || !TAL.test(svar[0][1].trim())) continue;
        const sista = ren(t).split(/(?<=[.?])\s+(?=[A-ZÅÄÖ])/).filter((m) => /^(Bestäm|Beräkna|Vad|Vilken|Vilket|Hur stor)/.test(m)).at(-1) || '';
        if (/Vilke[nt] av |Vilket av talen|kan (inte )?vara|när .* blir/.test(sista)) continue;
        if (NAMN.test(sista)) fel.push(`${f} ${id}: ${svar[0][1]}`);
      }
    }
  }
  assert.deepEqual(fel, []);
});
