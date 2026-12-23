// Omgång 69: "varje punkt" i stället för "respektive punkt", och lika skiljetecken i svarsalternativen.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const BANKER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const FALT = ['t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion'];
const NAMN = 'fall|serie|hiss|bils|delsträcka|läge|punkt|massa|spänning|krafts|bild|våg|passage|stjärna|system|vilosystem|produkt|visare|modell|situation|grupp|sak|tabell|steglängd|resurs|målfunktion|aktivitet|diagonal|kolumn|term|kvadrant|intervall|gräns';

function kort(b, f) {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', b + '.js'), 'utf8'))(w);
  const ga = (o, id) => {
    f(o, id);
    for (const a of ['alternativ', 'spelDelar']) for (const d of o[a] || []) if (d && typeof d === 'object') ga(d, id);
  };
  for (const q of Object.values(w)[0]) ga(q, q.id);
}

test('respektive framför ett ensamt substantiv heter varje', () => {
  const fel = [];
  const re = new RegExp(`(?<!\\p{L})respektive (?:${NAMN})(?!\\p{L})`, 'u');
  for (const b of BANKER) kort(b, (o, id) => {
    for (const f of FALT) if (typeof o[f] === 'string' && re.test(o[f])) fel.push(`${b} ${id} ${f}`);
  });
  assert.deepEqual(fel, []);
});

test('alternativen i ett kort har alla punkt eller ingen punkt', () => {
  const fel = [];
  for (const b of BANKER) kort(b, (o, id) => {
    if (!Array.isArray(o.alternativ) || !o.alternativ.length) return;
    const slut = o.alternativ.map((a) => /[.!?]$/.test((a.txt || '').replace(/<[^>]+>/g, '').trim()));
    if (slut.some(Boolean) && !slut.every(Boolean)) fel.push(`${b} ${id}`);
  });
  assert.deepEqual(fel, []);
});
