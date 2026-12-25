/* Kvalitetslyftet omgång 295: svarsinstruktionerna skriver formler som i frågan, och texterna har svenska citattecken. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter(q => !q.historisk); };
const BANKER = ['uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];

test('instruktionernas formler och variabler är formler', () => {
  const fel = [];
  for (const f of BANKER) for (const q of bank(f)) for (const o of [q, ...(q.spelDelar || [])]) {
    // det eleven ska skriva på tangentbordet står efter ”till exempel” och visas som det skrivs
    const x = (o.kgInstruktion || '').replace(/\\\([\s\S]*?\\\)/g, '').replace(/till exempel .*$/, '').replace(/Skriv i för den imaginära enheten/, '');
    if (/formen [a-z]|kx|(?:Ange|Skriv|Svara med|Fyll i) (?:först )?[a-z](?![\p{L})])|·[a-z]|[a-z] = |som bi|[ⁿ⁰-⁹]/u.test(x)) fel.push(`${f} ${q.id}: ${o.kgInstruktion}`);
  }
  assert.deepEqual(fel, []);
});

test('löpande text i matematiken har svenska citattecken', () => {
  const fel = [], F = /^(?:t|s|ledtrad|fraga|spelIntro|kgInstruktion|txt|kommentar|miss|sist)$/;
  for (const f of BANKER) for (const q of bank(f)) {
    if (f === 'uppgifterma1' && ['6.434', '6.459'].includes(q.id)) continue; // programkod
    const ga = (o, k) => {
      if (typeof o === 'string') { if (F.test(k) && /["“„]/.test(o.replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]*>/g, ''))) fel.push(`${f} ${q.id} ${k}`); }
      else if (o && typeof o === 'object') for (const i in o) ga(o[i], Array.isArray(o) ? k : i);
    };
    ga(q, '');
  }
  assert.deepEqual(fel, []);
});
