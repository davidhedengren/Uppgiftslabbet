'use strict';
// Omgång 109: samma ord skrivs på samma sätt i alla kort.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const las = (fil) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w); return Object.values(w)[0]; };
const FALT = ['t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion', 'spelDelar', 'alternativ'];
const texter = (o, ut = []) => { if (typeof o === 'string') ut.push(o.replace(/<svg[\s\S]*?<\/svg>|<img[^>]*>/g, ' ')); else if (Array.isArray(o)) o.forEach((x) => texter(x, ut)); else if (o) for (const k of FALT) if (o[k]) texter(o[k], ut); return ut; };

test('däremellan, vänsterledet, dubbelrot och de andra orden skrivs på ett sätt', () => {
  for (const b of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) for (const q of las(b)) for (const s of texter(q)) {
    assert.doesNotMatch(s, /där emellan|(vänster|höger) led(?!\p{L})|dubbel rot|PIN-kod|area-formel|[Aa]nti-(upp|ned)kvark|(?<!\p{L})[Bb]etaminus|Venn-diagram|\p{Ll} Venndiagram/u, b + ' ' + q.id);
  }
});
