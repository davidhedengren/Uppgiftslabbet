// Omgång 32: formler och variabler i flervalskorten är satta som matematik, lika i alla alternativ.
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const rot = path.join(__dirname, '..');
const las = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(rot, f), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const BANKER = ['uppgifterma1.js', 'uppgiftermatf1.js', 'uppgiftermato1.js', 'uppgiftermato2.js'].map((f) => [f, las(f)]);
const utan = (h) => String(h || '')
  .replace(/<svg[\s\S]*?<\/svg>|<table[\s\S]*?<\/table>|<(?:code|pre|kbd)[\s\S]*?<\/(?:code|pre|kbd)>/g, ' ')
  .replace(/\\\[[\s\S]*?\\\]|\\\([\s\S]*?\\\)/g, '§').replace(/<[a-zA-Z/!][^>]*>/g, ' ');
const kort = [];
for (const [f, bank] of BANKER) for (const q of bank) {
  if (q.historisk || /program/.test(q.omr) || q.omr === 'kalkylblad') continue;
  const hela = JSON.stringify(q);
  if (/[Pp]refix|kalkyl|cell|print\(|while |GeoGebra-kommando/.test(hela)) continue;
  for (const d of [q, ...(q.spelDelar || [])]) if (d.alternativ?.length) kort.push([`${f} ${q.id}${d.etikett || ''}`, d, q]);
}

test('Alternativ och kommentarer har inga formler som vanlig text', () => {
  assert.ok(kort.length > 700, String(kort.length));
  for (const [id, d] of kort) for (const a of d.alternativ) for (const x of [a.txt, a.kommentar]) {
    const r = utan(x);
    if (/GeoGebra|kommando|CAS|[Ss]kriv in |[Rr]ad \d|for t in|summa =/.test(r)) continue;
    assert.doesNotMatch(r, /(?<![\p{L}\d])[xyntk](?![\p{L}\d])/u, `${id}: ${x}`);
    assert.doesNotMatch(r, /(?<![\p{L}])[xyfgh][²³′″]|∫|e\^|[ˣᵏ]/u, `${id}: ${x}`);
  }
});

test('Rätt svar pekar fortfarande på ett av alternativen', () => {
  for (const [id, d] of kort) {
    if (typeof d.rättSvar !== 'string' || d.rättSvar.length < 2) continue;
    assert.ok(d.alternativ.some((a) => a.txt.toLowerCase() === d.rättSvar.toLowerCase()), `${id}: ${d.rättSvar}`);
  }
});

test('Ord har inte blivit formler', () => {
  for (const [id, , q] of kort) assert.doesNotMatch(JSON.stringify(q), /\\\\tan k\\\\\)|\\\\\(te\\\\\)|\\\\sin a\\\\\)(?!.*vinkel)/, id);
});
