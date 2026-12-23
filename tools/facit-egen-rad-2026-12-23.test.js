// Omgång 56: uträkningar står på egen rad i facit, och texten under en rubrik upprepar inte rubriken.
const test = require('node:test'), a = require('node:assert/strict'), fs = require('fs'), path = require('path');
const BANKER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const las = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w)[0].filter(q => !q.historisk && q.spel !== false); };
const ALLA = Object.fromEntries(BANKER.map(f => [f, las(f)]));
const kort = (f, id) => ALLA[f].find(q => q.id === id);
const steg = s => [...(s || '').matchAll(/<li>([\s\S]*?)<\/li>/g)].map(m => m[1]);
const ren = s => s.replace(/<[^>]+>/g, '').replace(/[\s.:,\\]/g, '').toLowerCase();

test('texten under rubriken upprepar inte rubriken ord för ord', () => {
  const lika = [];
  for (const f of BANKER) for (const q of ALLA[f]) for (const x of steg(q.s)) {
    const r = (x.match(/<p class="facit-rubrik">([\s\S]*?)<\/p>/) || [])[1];
    for (const m of x.matchAll(/<p>([\s\S]*?)<\/p>/g)) if (r && ren(m[1]) === ren(r)) lika.push(`${f} ${q.id}`);
  }
  a.deepEqual(lika, []);
});
test('uträkningar som avslutar en mening står på egen rad', () => {
  for (const [f, id, formel] of [['uppgifter', '3.120', 'a=\\frac{6{,}0-55}{3{,}0}'], ['uppgifter2', '3.576', 'B=\\frac{0{,}038}'], ['uppgifterma1', '1.1369', '45+12\\cdot12'],
    ['uppgiftermatf1', '4.467', 'v=\\frac{mg}{k}'], ['uppgiftermato1', '4.538', '\\sin B=\\frac{10'], ['uppgiftermato2', '1.140', '\\tan60^\\circ=']])
    a.ok(kort(f, id).s.includes('<div class="facit-matte">\\[' + formel), `${f} ${id}`);
});
test('inga tomma stycken och balanserade taggar', () => {
  for (const f of BANKER) for (const q of ALLA[f]) for (const s of [q.s || '', ...(q.spelDelar || []).map(d => d.s || '')]) {
    a.ok(!/<p>\s*<\/p>/.test(s), `${f} ${q.id}`);
    for (const t of ['div', 'p', 'li', 'ol']) a.equal((s.match(new RegExp(`<${t}[ >]`, 'g')) || []).length, (s.match(new RegExp(`</${t}>`, 'g')) || []).length, `${f} ${q.id} ${t}`);
  }
});
test('Fy2 3.578, Fy1 4.690 och Ma3c 3.1092 har rätt formler', () => {
  a.doesNotMatch(kort('uppgifter2', '3.578').s, /N\\approx/);
  a.match(kort('uppgifter', '4.690').s, /\\\[a=\\frac\{45\}\{7\{,\}0\}/);
  const V = x => (800 + 100 * x) * (80 - 4 * x);
  const x = Array.from({ length: 21 }, (_, i) => i).sort((p, q) => V(q) - V(p))[0];
  a.equal(900 + 100 * x, kort('uppgiftermato1', '3.1092').rättSvar);
});
