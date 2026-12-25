// Omgång 57: gradtecken på nollan i intervall, ett svar per svarsrad, fakultet i formeln och inga tomma steg.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const BANKER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const FALT = ['t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro'];
const kort = BANKER.flatMap((b) => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', b + '.js'), 'utf8'))(w);
  return Object.values(w)[0].map((q) => ({ b, q }));
});
const texter = (q) => [q, ...(q.spelDelar || []), ...(q.alternativ || [])]
  .flatMap((o) => FALT.map((k) => o[k]).filter((s) => typeof s === 'string'));

test('intervall i grader har gradtecken även på nollan', () => {
  const re = /(?<![\d,}^.])0\s*(?:\\leq?|\\lt|&lt;|<)\s*[a-zA-Z]\s*(?:\\leq?|\\lt|&lt;|<)\s*\d+\s*\^\\circ/;
  for (const { b, q } of kort) for (const s of texter(q)) assert.doesNotMatch(s, re, `${b} ${q.id}`);
});

test('svarsraden skriver inte samma bråk två gånger', () => {
  const norm = (x) => x.replace(/\\[dt]?frac/g, '\\frac').replace(/[{}\s]/g, '');
  for (const { b, q } of kort) for (const s of texter(q)) {
    for (const m of s.matchAll(/\\\(([^()]*frac[^()]*)\\\) \(\\\(([^()]*frac[^()]*)\\\)\)/g)) {
      assert.notEqual(norm(m[1]), norm(m[2]), `${b} ${q.id}`);
    }
  }
});

test('fakultetstecknet står i formeln', () => {
  for (const { b, q } of kort) for (const s of texter(q)) assert.doesNotMatch(s, /\\\(\(?n(?:\+1)?\)?\\\)\)?!/, `${b} ${q.id}`);
});

test('varje steg har innehåll efter rubriken i de ändrade korten', () => {
  const src = fs.readFileSync(path.join(__dirname, 'gradtecken-utfyllnad-2026-12-23.py'), 'utf8');
  const tabell = src.slice(src.indexOf('UTFYLLNAD = {'), src.indexOf('TEXT = ['));
  const ids = new Set([...tabell.matchAll(/'(\d\.\d+)': \[/g)].map((m) => m[1]));
  assert.ok(ids.size > 30);
  for (const { b, q } of kort) {
    if (!(b === 'uppgiftermato1' && ids.has(q.id)) && !(b === 'uppgiftermatf1' && q.id === '1.804')) continue;
    for (const m of q.s.matchAll(/<li>([\s\S]*?)<\/li>/g)) {
      const kvar = m[1].replace(/<p class="facit-rubrik">[\s\S]*?<\/p>/, '').replace(/<[^>]+>/g, '').trim();
      assert.ok(kvar.length > 0, `${b} ${q.id}: ${m[1].slice(0, 80)}`);
    }
  }
});
