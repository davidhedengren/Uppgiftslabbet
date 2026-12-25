/* Kvalitetslyftet omgång 267: en formel delas inte mellan vanlig text och matematikläge. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const FILER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const FALT = ['t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro'];

test('Funktionsnamn, tecken och farter i c står inne i formeln', () => {
  const fel = [];
  for (const fil of FILER) {
    const window = {};
    new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(window);
    const ga = (id, o) => {
      for (const f of FALT) if (typeof o[f] === 'string') {
        const text = o[f].replace(/<svg[\s\S]*?<\/svg>|<img[^>]*>|<table[\s\S]*?<\/table>|<p class="facit-svar">[\s\S]*?<\/p>/g, ' ').replace(/\\\[[\s\S]*?\\\]/g, ' ').replace(/<[^>]+>/g, ' ').replace(/&nbsp;|\u00a0/g, ' ');
        for (const r of [/(?<!\p{L})(?:sin|cos|tan|lg|ln|log)\s*\\\(/u, /\\\)\s*[=+·<>≈]\s*(?:\\\(|\d)/, /\d\s*[=≈]\s*\\\(/]) if (r.test(text)) fel.push(`${fil} ${id} ${f}: ${text.match(r)[0]}`);
        if (fil === 'uppgifter2' && /(?<!\d)0,\d+c(?!\p{L})/u.test(text.replace(/\\\([\s\S]*?\\\)/g, ' '))) fel.push(`${fil} ${id} ${f}: farten i c`);
      }
      for (const d of [...(o.spelDelar || []), ...(o.alternativ || [])]) ga(id, d);
    };
    for (const q of Object.values(window).find(Array.isArray)) if (!q.historisk) ga(q.id, q);
  }
  assert.deepEqual(fel, []);
});
