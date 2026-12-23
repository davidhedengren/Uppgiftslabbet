// Omgång 62: räkneuttryck i löptext har mellanrum, punkter i mattebankerna är satta som matematik,
// formler är inte uppdelade i bitar och Ma3c-facit upprepar inte rubriken i stycket under den.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const FYSIK = ['uppgifter', 'uppgifter2'];
const MATTE = ['uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const FALT = ['t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro'];

function kort(b) {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', b + '.js'), 'utf8'))(w);
  return Object.values(w)[0];
}
function* falt(o) {
  for (const f of FALT) if (typeof o[f] === 'string') yield o[f];
  for (const d of o.spelDelar || []) yield* falt(d);
  for (const a of o.alternativ || []) if (a && typeof a === 'object') yield* falt(a);
}
const utanKod = (s) => s.replace(/<svg[\s\S]*?<\/svg>|<img[^>]*>|<code[\s\S]*?<\/code>|<table[\s\S]*?<\/table>/g, '\u0001');
const loptext = (s) => utanKod(s).split(/<[^>]*>|\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]/);
const KOD = /\^|sqrt|Integral\(|OM\(/;

test('räkneuttryck i löptext har mellanrum runt räknetecknet', () => {
  const fel = [];
  for (const b of [...FYSIK, ...MATTE]) for (const q of kort(b)) for (const s of falt(q)) for (const d of loptext(s)) {
    if (!KOD.test(d) && /[\d)°%][·−×÷]\(?−?\d(?<!·1(?=0(?:[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]|$)))/.test(d)) fel.push(`${b} ${q.id}: ${d.trim().slice(0, 80)}`);
  }
  assert.deepEqual(fel, []);
});

test('punkter och uppdelade formler är satta som matematik i mattebankerna', () => {
  const fel = [];
  for (const b of MATTE) for (const q of kort(b)) for (const s of falt(q)) {
    for (const d of loptext(s)) if (/(?<![\w)])\(−?\d+(?:,\d+)?[,;] −?\d+(?:,\d+)?\)|[A-Za-z0-9][ᵗˣᵏ]/.test(d)) fel.push(`${b} ${q.id}: ${d.trim().slice(0, 80)}`);
    if (/\\\)\\\(|\(\\\([^()]*\\\)\)\\\(/.test(utanKod(s))) fel.push(`${b} ${q.id}: uppdelad formel`);
  }
  assert.deepEqual(fel, []);
});

test('Ma3c-facit upprepar inte rubriken och betecknar arean med T eller A', () => {
  const ord = (x) => new Set(x.replace(/<[^>]+>/g, ' ').toLowerCase().match(/\\\(.*?\\\)|[a-zåäö]{3,}|\d+/g) || []);
  for (const q of kort('uppgiftermato1')) {
    if (/^4\.5[3-6]\d$/.test(q.id)) assert.doesNotMatch(q.s, /\\\[K(?:_\{\\max\})?=/, q.id);
    if (!/^(?:1\.9[56]\d|2\.12[0-5]\d|3\.12[1-4]\d|4\.5[3-6]\d)$/.test(q.id)) continue;
    assert.doesNotMatch(q.s, /<p>\s*<\/p>/, q.id);
    for (const m of q.s.matchAll(/<p class="facit-rubrik">((?:(?!<\/p>)[\s\S])*)<\/p>\s*<p>((?:(?!<\/p>)[\s\S])*)<\/p>/g)) {
      const a = ord(m[1]), b = [...ord(m[2])];
      if (b.length >= 3) assert.ok(b.filter((x) => a.has(x)).length / b.length < 0.8, `${q.id}: ${m[2]}`);
      assert.doesNotMatch(m[1], /\bvid (?:noll|ett|tre|femtio)$/, `${q.id}: ${m[1]}`);
    }
  }
});
