// Omgång 23: delfrågor pekar tillbaka på samma föremål i stället för att presentera det på nytt (2026-12-22).
const test = require('node:test');
const a = require('node:assert/strict');
const fs = require('fs');
const path = require('path');

const las = f => { const s = fs.readFileSync(path.join(__dirname, '..', f), 'utf8'); return JSON.parse(s.slice(s.indexOf('['), s.lastIndexOf(']') + 1)); };
const BANKER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const ren = h => String(h || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]/g, '§').replace(/<[^>]+>/g, ' ').replace(/[\u00a0\u202f]|&nbsp;/g, ' ').replace(/ +/g, ' ').trim();

test('delfrågor inleds inte med samma föremål som just har beskrivits', () => {
  const Q = Object.fromEntries(las('uppgifter.js').map(u => [u.id, u]));
  const nya = { '8.28': ['c', /Tråden har resistansen/], '8.61': ['b', /Tråden har resistansen/], '8.163': ['c', /Batteriet har ems/], '8.445': ['a', /använder torktumlaren\?/], '9.394': ['b', /Kärnan har 6 nukleoner/],
    '6.470': ['b', /Statyn har massan/], '5.423': ['b', /Därefter rör sig astronauten/], '9.66': ['c', /densiteten hos vanligt järn\?/], '8.452': ['b', /Batteriet tar upp/], '9.380': ['b', /den andra tumören\?/] };
  for (const [id, [e, m]] of Object.entries(nya)) { const d = Q[id].spelDelar.find(x => x.etikett === e); a.match(ren(d.t), m, id); a.match(ren(d.fraga), m, id); }
  a.match(Q['6.65'].spelDelar[1].kgInstruktion, /998 kg\/m³/);
});

test('frågorna saknar provfraser, avbrutna slut och dubbla ord', () => {
  const fel = [];
  for (const f of BANKER) for (const u of las(`${f}.js`)) {
    if (u.historisk) continue;
    const D = u.spelDelar || [];
    for (const t of [u.t, ...D.map(d => d.t || d.fraga)].map(ren)) {
      if (/[Ee]ndast svar (krävs|fordras)/.test(t)) fel.push(`${f} ${u.id} endast svar`);
      if (/,$/.test(t)) fel.push(`${f} ${u.id} slutar med komma`);
    }
    for (const x of [u.t, u.s, u.ledtrad, ...D.flatMap(d => [d.t, d.fraga, d.s, d.ledtrad])].flatMap(h => String(h || '').split(/<\/?(?:p|div|li|td|th|tr|br|ol|text)[^>]*>/).map(ren))) {
      const m = x.match(/(?<![\p{L}\d])(\p{L}{2,}) \1(?!\p{L})/u);
      if (m && !/^(minus|vågtopp|fördubblas) /i.test(m[0])) fel.push(`${f} ${u.id} ${m[0]}`);
    }
  }
  a.deepEqual(fel, []);
});
