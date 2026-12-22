// Omgång 33: samma variabel ser likadan ut i frågan, facit och ledtråden.
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const las = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const BANKER = ['uppgifterma1.js', 'uppgiftermatf1.js', 'uppgiftermato1.js', 'uppgiftermato2.js'].map((f) => [f, las(f)]);
const FALT = ['t', 'spelIntro', 'fraga', 's', 'ledtrad'];
const utan = (h) => String(h || '')
  .replace(/<svg[\s\S]*?<\/svg>|<table[\s\S]*?<\/table>|<(code|pre|kbd)[\s\S]*?<\/\1>/g, ' ')
  .replace(/\\\[[\s\S]*?\\\]/g, '¤').replace(/\\\([\s\S]*?\\\)/g, '§').replace(/<[a-zA-Z/!][^>]*>/g, ' ');

test('Ledtrådar har inga ensamma x eller y som vanlig text', () => {
  const fel = [];
  for (const [f, bank] of BANKER) for (const q of bank) {
    if (q.historisk || /program/.test(q.omr) || q.omr === 'kalkylblad') continue;
    if (/[Pp]refix|kalkyl|cell|print\(|while |GeoGebra-kommando/.test(JSON.stringify(q))) continue;
    for (const d of [q, ...(q.spelDelar || [])]) {
      const r = utan(d.ledtrad);
      if (/GeoGebra|kommando|CAS|[Ss]kriv in |[Ii]ntegral\(|tangentbord/.test(r)) continue;
      if (/(?<![\p{L}\d(,§=+−-])[ (][xy](?![\p{L}\d(,=^²³′)])/u.test(r)) fel.push(`${f} ${q.id}${d.etikett || ''}: ${r.trim()}`);
    }
  }
  assert.deepEqual(fel, []);
});

test('Inga formler är halvt omvandlade och inga ord eller enheter har blivit formler', () => {
  for (const [f, bank] of BANKER) for (const q of bank) for (const d of [q, ...(q.spelDelar || [])]) for (const k of FALT) {
    const x = String(d[k] || '');
    assert.doesNotMatch(utan(x), /§[²³′″⁴ˣ˒⁻]|[ᐟ˒ₚ]/, `${f} ${q.id} ${k}`);
    assert.doesNotMatch(x, /\ben \\\(by\\\)|Hur många \\\([a-z]\\\) går/, `${f} ${q.id} ${k}`);
  }
});
