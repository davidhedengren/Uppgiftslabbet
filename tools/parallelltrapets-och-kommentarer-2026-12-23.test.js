'use strict';
// Omgång 108: "en parallelltrapets" i alla kurser, och kommentarer som förklarar.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const las = (fil) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w); return Object.values(w)[0]; };
const BANKER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const FALT = ['t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion', 'spelDelar', 'alternativ'];
const texter = (o, ut = []) => { if (typeof o === 'string') ut.push(o.replace(/<svg[\s\S]*?<\/svg>|<img[^>]*>/g, ' ')); else if (Array.isArray(o)) o.forEach((x) => texter(x, ut)); else if (o) for (const k of FALT) if (o[k]) texter(o[k], ut); return ut; };

test('trapets och parallellogram är n-ord, och mol heter en mol', () => {
  for (const b of BANKER) for (const q of las(b)) for (const s of texter(q)) {
    assert.doesNotMatch(s, /\bett (parallell)?trapets\b|\bett parallellogram\b|\bett mol\b|trapetset|Summera trapetsen\b|parallellogrammet|(två|tre|fyra|fem|alla) (lika )?(parallell)?trapets\b/i, b + ' ' + q.id);
  }
});
test('kommentarerna säger varför alternativet är fel', () => {
  const tomma = new Set(['Detta beskriver inte potentialskillnad.', 'Effekten kan vara olika.', 'Jämvikten avgör storleken.', 'Den håller inte ihop atomen.', 'Föremålen ska byta plats.', 'Motkraften är motriktad.', 'Kraften ger en förflyttning.', 'Flödet ändras fortfarande.', 'Stjärnan flyttar sig i diagrammet.', 'Pilen går uppåt.', 'Tvärsnittsarean påverkar resistansen.']);
  for (const b of ['uppgifter', 'uppgifter2']) for (const q of las(b)) for (const a of q.alternativ || []) assert.ok(!tomma.has(a.kommentar), b + ' ' + q.id + ': ' + a.kommentar);
});
