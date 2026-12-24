// Omgång 181: svaret på "Bestäm förändringsfaktorn", "Bestäm det största värdet", "Vilken rest …?" m.m. säger vad talet är.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const ren = (x) => (x || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
const TAL = /^(?:cirka )?(?:\\\()?[-−]?[\d{},\\ \u00a0]*(?:\\d?frac\{?-?\d+\}?\{?\d+\}?)?(?:\\sqrt\{?\d+\}?)?(?:\\\))?(?:[ \u00a0]?%)?\.?$/i;
const NAMN = /förändringsfaktor|årsränta|månadsränta|räntesats|största (?:möjliga )?(?:funktions)?värde|minsta (?:möjliga )?(?:funktions)?värde|gemensamma (?:multipel|delare)|konstanttermen|konstanta termen|[Kk]oefficienten framför|[Vv]ilken koefficient|[Vv]ilken rest|resten|kardinaltalet|absolutbeloppet|^Hur lång är vektorn|^Bestäm längden av vektorn|^Hur stor är risken|\\int|\\lim|\\cap|\\cup|^(?:Bestäm|Vilket är) talet/;
test('Svarsraden säger vilket tal det är', () => {
  const fel = [];
  for (const f of ['uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
    const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w);
    for (const q of Object.values(w).find(Array.isArray)) {
      if (q.historisk || q.alternativ) continue;
      const delar = q.spelDelar?.length ? q.spelDelar.filter((d) => !d.alternativ).map((d) => [q.id + d.etikett, d.fraga || d.t, d.s]) : /<li>/.test(q.t) ? [] : [[q.id, q.t, q.s]];
      for (const [id, t, s] of delar) {
        const svar = [...(s || '').matchAll(/<strong>Svar:<\/strong> ?([\s\S]*?)<\/p>/g)];
        if (svar.length !== 1 || !(TAL.test(svar[0][1].trim()) || /^\\\(\\\{[^=]*\\\}\\\)\.?$/.test(svar[0][1].trim()))) continue;
        const sista = ren(t).split(/(?<=[.?])\s+(?=[A-ZÅÄÖ])/).filter((m) => /^(Bestäm|Beräkna|Vad|Vilken|Vilket|Hur)/.test(m)).at(-1) || '';
        if (/^Beräkna|Vilke[nt] av |kan (inte )?vara/.test(sista)) continue; // en ren uträkning kan besvaras med bara talet
        if (NAMN.test(sista)) fel.push(`${f} ${id}: ${sista.slice(0, 110)} → ${svar[0][1]}`);
      }
    }
  }
  assert.deepEqual(fel, []);
});
