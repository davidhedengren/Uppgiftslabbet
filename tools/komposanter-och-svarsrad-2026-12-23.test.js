// Omgång 63: storheter med index står som matematik i löptext, svarsraden har samma form i alla
// banker och positiva tal står utan parentes i Fy1:s vektorsummor.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const BANKER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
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
const utanFigur = (s) => s.replace(/<svg[\s\S]*?<\/svg>|<img[^>]*>/g, '');
const loptext = (s) => utanFigur(s).replace(/\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]/g, '¤');

test('storheter med index är satta som matematik i löptext', () => {
  const fel = [];
  // 9.49 b är ett självbedömt svar som också lagras som ren text.
  for (const b of BANKER) for (const q of kort(b)) if (!(b === 'uppgifter' && q.id === '9.49')) for (const s of falt(q)) {
    const m = loptext(s).match(/.{0,20}(?:[A-Za-zρ][ₓᵧᵥₜₖₚₕₛₐₑ]|<sub>sol<\/sub>).{0,20}/);
    if (m) fel.push(`${b} ${q.id}: ${m[0]}`);
  }
  assert.deepEqual(fel, []);
});

test('svarsraden skrivs med fet stil bara på ordet Svar', () => {
  const fel = [];
  for (const b of BANKER) for (const q of kort(b)) for (const s of falt(q)) if (/<strong>Svar: /.test(s)) fel.push(`${b} ${q.id}`);
  assert.deepEqual(fel, []);
});

test('positiva tal står utan parentes i Fy1:s summor och kvadrater', () => {
  const fel = [];
  for (const q of kort('uppgifter')) for (const s of falt(q)) for (const m of utanFigur(s).matchAll(/\\\[[\s\S]*?\\\]/g)) {
    if (/\\sqrt\{\(\d+(?:\{,\}\d+)?\)\^|\d\+\(\d+(?:\{,\}\d+)?\)/.test(m[0])) fel.push(`${q.id}: ${m[0]}`);
  }
  assert.deepEqual(fel, []);
});
