'use strict';
// Kvalitetslyftet omgång 319: en svarsrad börjar med Ja eller Nej bara när texten ställer en ja/nej-fråga.
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const FILER = ['uppgifter.js', 'uppgifter2.js', 'uppgifterma1.js', 'uppgiftermatf1.js', 'uppgiftermato1.js', 'uppgiftermato2.js'];
const las = (fil) => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter((q) => !q.historisk && !q.alternativ);
};
const rens = (h) => String(h ?? '').replace(/<svg[^]*?<\/svg>|<img[^>]*>|\\\[[^]*?\\\]/g, ' ')
  .replace(/<\/(?:p|li|div|td)>|<br>/g, ' ¤ ').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
// Frågeord som inte går att besvara med Ja eller Nej. "Var" är också ett verb och får därför passera.
const FRAGEORD = /^(?:Vad|Vilk(?:en|et|a)|Hur|Varför|När|Vem|(?:På|I|Åt|Med|Till|Från|Vid|Efter|Under|För) (?:vad|vilk(?:en|et|a)|hur))(?!\p{L})/u;
const PASTAENDE = /avgör|undersök|ta ställning|påstå|säger|menar|tror|hävdar|resonerar|skriver|rimlig|motivera|kommentera|bedöm|faktor|delbar|\\\(x[+-]\d\\\)\.|"|”/i;

for (const fil of FILER) {
  test(`${fil}: Ja och Nej svarar på en ja/nej-fråga`, () => {
    const fel = [];
    for (const q of las(fil)) {
      const delar = q.spelDelar?.length ? q.spelDelar.map((d) => [q.id + d.etikett, d.t ?? d.fraga, d.s]) : [[q.id, q.t, q.s]];
      for (const [id, t, s] of delar) {
        const fraga = rens(t);
        const meningar = fraga.split(/(?<=[.?!:¤])\s+/).map((m) => m.replace(/^(?:¤|[a-h]\)|•)\s*/, '').trim());
        const jaNej = meningar.some((m) => /\?/.test(m) && (!FRAGEORD.test(m) || /, (?:och )?(?:är|kan|har|blir|är det|gäller) /.test(m)));
        if (jaNej || (PASTAENDE.test(fraga) && !/^Visa att/.test(fraga))) continue;
        for (const [, rad] of String(s).matchAll(/<p class="facit-svar">([^]*?)<\/p>/g)) {
          const svar = rens(rad).replace(/^Svar: /, '');
          if (/(?:^|[.!] )(?:Ja|Nej)[,.]/.test(svar)) fel.push(`${id}: ${fraga.slice(-90)} => ${svar.slice(0, 60)}`);
        }
      }
    }
    assert.deepEqual(fel, []);
  });
}
