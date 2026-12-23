'use strict';
// Omgång 104: samma namn i fråga och svar, och variabler som variabler.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const BANKER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const las = (fil) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w); return Object.values(w)[0]; };
const FALT = ['t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion', 'spelDelar', 'alternativ'];
function strangar(o, ut = []) {
  if (typeof o === 'string') ut.push(o);
  else if (Array.isArray(o)) o.forEach((x) => strangar(x, ut));
  else if (o && typeof o === 'object') for (const k of FALT) if (o[k] != null) strangar(o[k], ut);
  return ut;
}
const lop = (s) => s.replace(/<img[^>]*>|<svg[\s\S]*?<\/svg>|<(pre|code|table)\b[\s\S]*?<\/\1>|\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]|<[^>]+>/g, '¤');

test('svar och ledtrådar säger inte "eleven" när frågan har ett namn', () => {
  for (const b of BANKER) for (const q of las(b)) {
    if (q.historisk || /elev|lärling|kollega|kompis/i.test(q.t || '')) continue;
    for (const s of strangar([q.ledtrad, q.alternativ])) assert.doesNotMatch(s, /\belevens?\b (har rätt|påstående|förslag|term|regel)/i, b + ' ' + q.id);
  }
});
test('axlar och koordinater har variabeln som formel', () => {
  for (const b of BANKER) for (const q of las(b)) for (const s of strangar(q)) {
    assert.doesNotMatch(lop(s), /(?<![\p{L}\d\\).,'′-])[xyz]-(axel|axl|koordinat|värde|led|enhet|riktning|komposant|riktad| (och|eller) )/u, b + ' ' + q.id);
  }
});
test('enheter efter tiopotenser står inte som variabler', () => {
  for (const b of BANKER) for (const q of las(b)) for (const s of strangar(q)) assert.doesNotMatch(s, /[⁰¹²³⁴-⁹] \\\([smhgN]\\\)/, b + ' ' + q.id);
});
