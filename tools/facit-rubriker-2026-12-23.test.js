// Omgång 55: varje steg i facit har en rubrik som säger vad som görs.
const test = require('node:test'), a = require('node:assert/strict'), fs = require('fs'), path = require('path');
const BANKER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const las = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w)[0].filter(q => !q.historisk && q.spel !== false); };
const KORT = BANKER.flatMap(f => las(f).map(q => ({ id: `${f} ${q.id}`, q })));
const facit = q => [q.s || '', ...(q.spelDelar || []).map(d => d.s || '')];
const listor = s => s.match(/<ol class="facit-steglista"[\s\S]*?<\/ol>/g) || [];
const steg = ol => [...ol.matchAll(/<li>([\s\S]*?)<\/li>/g)].map(m => (m[1].match(/<p class="facit-rubrik">([\s\S]*?)<\/p>/) || [])[1]);

test('alla steg har en rubrik', () => {
  a.deepEqual(KORT.filter(({ q }) => listor(q.s || '').some(ol => steg(ol).some(r => !r))).map(k => k.id), []);
});
test('rubriken säger mer än "Räkna" eller "Sätt in"', () => {
  const tom = /^(Sätt in|Beräkna|Räkna|Räkna ut|Lös ekvationen|Förenkla|Derivera|Integrera|Svar|Uträkning|Beräkning)[.:]?$/;
  a.deepEqual(KORT.filter(({ q }) => listor(q.s || '').some(ol => steg(ol).some(r => tom.test(r)))).map(k => k.id), []);
});
test('två steg i rad har inte samma rubrik', () => {
  a.deepEqual(KORT.filter(({ q }) => facit(q).some(s => listor(s).some(ol => { const r = steg(ol); return r.some((x, i) => i && x === r[i - 1]); }))).map(k => k.id), []);
});
test('delar i facit innehåller en uträkning, inte bara svaret', () => {
  const tomma = KORT.filter(({ q }) => (q.s || '').split('<div class="facit-del">').slice(1).some(d => d.split('<p class="facit-svar">')[0].replace(/<[^>]+>/g, '').replace(/^\w+\)/, '').trim().length < 3));
  a.deepEqual(tomma.map(k => k.id), ['uppgifter2 2.535']);
});
