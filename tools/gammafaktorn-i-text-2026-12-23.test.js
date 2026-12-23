// Omgång 67: gammafaktorn heter samma sak överallt, grafer heter v-t-graf och ordförkortningar i index är raka.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const FALT = ['t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro'];
function texter(fil) {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'))(w);
  const ut = [];
  const ga = (o, id) => {
    for (const f of FALT) if (typeof o[f] === 'string') ut.push([id, o[f]]);
    for (const a of ['alternativ', 'spelDelar']) for (const d of o[a] || []) if (d && typeof d === 'object') ga(d, id);
  };
  for (const q of Object.values(w)[0]) ga(q, q.id);
  return ut;
}
const FY = [...texter('uppgifter.js'), ...texter('uppgifter2.js')];
const fel = (lista, re, ren = (s) => s) => [...new Set(lista.filter(([, s]) => re.test(ren(s))).map(([id]) => id))];

test('relativitet: gammafaktorn i text, γ bara i formler', () => {
  const kap6 = texter('uppgifter2.js').filter(([id]) => id.startsWith('6.'));
  const utan = (s) => s.replace(/<svg[\s\S]*?<\/svg>|\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]|<[^>]+>/g, ' ');
  assert.deepEqual(fel(kap6, /[Ll]orentzfaktor|\b[Gg]amma\b|γ/, utan), []);
});

test('grafernas namn skrivs v-t-graf och s-t-diagram', () => {
  assert.deepEqual(fel(FY, /(?:\\\([A-Za-z]\\\)|\b[A-Za-z])[-–](?:\\\([A-Za-z]\\\))-(?:graf|diagram)|\\\([A-Za-z]\\\)[-–][A-Za-z]-(?:graf|diagram)|\b[A-Za-z]–[A-Za-z]-(?:graf|diagram)/), []);
});

test('ordförkortningar i index är raka', () => {
  assert.deepEqual(fel(FY, /_\{(?:fr|Hg|el|FM|AM)\}/), []);
});
