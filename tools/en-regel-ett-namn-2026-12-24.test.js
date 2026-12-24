/* Kvalitetslyftet omgång 268: samma regel har samma namn i hela kursen. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const REGLER = {
  uppgifter: [/Cirkul(?:är |)area: /, /Cirkelarea: /, /(?:uppåt|nedåt) positivt: /],
  uppgifter2: [/ågsamband/, /nduktiv reaktans/],
  uppgiftermato1: [/[Ff]örändringskvot/, /[Cc]entral differenskvot/, /ymmetrisk ändringskvot/, /Deriveringsregeln[^<]{0,20}: \\\((?:D|f\(x\)=x\^n)/, /D\\,x\^n=nx/, /\\d?frac\{d\}\{dx\}x\^n=nx/, /Kontinuitet(?: vid \\\(x=a\\\))?: \\\(\\lim_\{x\\to a\}/, /Supplementvinkeln har samma sinusvärde:/],
  uppgiftermato2: [/D\\,x\^n=nx/, /(?:Deriveringsregeln|Derivatan av en potens)[^<]{0,20}: \\\(D\(x\^n\)/, /Potensregeln: \\\(\\left\(re/, /Absolutbelopp: \\\(\|a\+bi/, /(?:Additions|Subtraktions)formeln: \\\(\\(?:sin|cos)/, /Dubbla vinkeln: \\\(\\(?:sin|cos)2/],
};
for (const [fil, regler] of Object.entries(REGLER)) test(fil + ': ett namn per regel', () => {
  const window = {}, fel = [];
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(window);
  const ga = (id, o) => {
    for (const f of ['t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion']) for (const r of regler) if (r.test(o[f] || '')) fel.push(`${id} ${f}: ${o[f].match(r)[0]}`);
    for (const d of [...(o.spelDelar || []), ...(o.alternativ || [])]) ga(id, d);
  };
  for (const q of Object.values(window).find(Array.isArray)) if (!q.historisk) ga(q.id, q);
  assert.deepEqual(fel, []);
});
