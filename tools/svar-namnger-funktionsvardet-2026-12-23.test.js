// Omgång 176: "Bestäm f'(1)" besvaras med "f'(1)=…", inte bara med talet.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const ren = (x) => (x || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
test('Svarsraden namnger funktionsvärdet, derivatan eller sannolikheten', () => {
  const fel = [];
  for (const f of ['uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
    const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w);
    for (const q of Object.values(w).find(Array.isArray)) {
      if (q.historisk || q.alternativ) continue;
      const delar = q.spelDelar?.length ? q.spelDelar.map((d) => [q.id + d.etikett, d.t || d.fraga, d.s]) : [[q.id, q.t, q.s]];
      for (const [id, t, s] of delar) {
        const svar = [...(s || '').matchAll(/<strong>Svar:<\/strong>\s*([\s\S]*?)<\/p>/g)].map((m) => ren(m[1]).replace(/\.$/, ''));
        if (svar.length !== 1 || !/(?:Bestäm|Beräkna)(?: exakt| det exakta värdet av| värdet av)? \\\([a-zA-Z](?:'|\^\{\\prime+\})*\([^=]*?\)\\\)(?=[ .,?]|$)/.test(ren(t))) continue;
        if (/^(\\\()?-?[\d{},\\ .−]+(\\\))?$/.test(svar[0])) fel.push(`${f} ${id}: ${svar[0]}`);
      }
    }
  }
  assert.deepEqual(fel, []);
});
