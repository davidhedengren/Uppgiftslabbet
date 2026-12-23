/* Kvalitetslyftet omgång 127: konkreta föremål i stället för "en vara", "en maskin" och "en population".
   Se tools/konkreta-foremal-2026-12-23.py. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const ROT = path.join(__dirname, '..');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(ROT, f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const FIL = { ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2' };
const LISTA = {};
let kurs;
for (const rad of fs.readFileSync(path.join(__dirname, 'konkreta-foremal-2026-12-23.txt'), 'utf8').split(/\r?\n/)) {
  if (rad.startsWith('# ')) LISTA[kurs = rad.slice(2).trim()] = new Set();
  else if (rad.trim()) LISTA[kurs].add(rad.split(' | ')[0]);
}
const ren = s => (s || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ');

test('Listans kort börjar inte med ett abstrakt ord', () => {
  const fel = [];
  for (const [k, ids] of Object.entries(LISTA)) {
    const Q = new Map(bank(FIL[k]).map(q => [q.id, q]));
    for (const id of ids) if (/^\s*(?:En|Ett) (?:behållare|vara|population|produkt|system|mängd|ämne)(?![a-zåäö])/.test(ren(Q.get(id).t))) fel.push(k + ' ' + id);
  }
  assert.deepEqual(fel, []);
});

test('Samma föremål i fråga, facit, ledtråd och kommentarer', () => {
  const fel = [];
  for (const [k, ids] of Object.entries(LISTA)) {
    const Q = new Map(bank(FIL[k]).map(q => [q.id, q]));
    for (const id of ids) {
      const q = Q.get(id), hela = [q.t, q.s, q.ledtrad, ...(q.alternativ || []).flatMap(a => [a.txt, a.kommentar]), ...(q.spelDelar || []).flatMap(d => [d.t, d.fraga, d.s, d.ledtrad])].map(ren).join(' ');
      const m = hela.match(/(?<!\p{L})(?:behållar\p{L}*|detalj\p{L}*|varan|systemet)(?!\p{L})/u);
      if (m) fel.push(`${k} ${id}: ${m[0]}`);
    }
  }
  assert.deepEqual(fel, []);
});

test('Kort som säljs eller köps heter inte bara "En vara" i Matematik 1', () => {
  const fel = bank('uppgifterma1').filter(q => !q.historisk && /^\s*En vara (?:kostar|säljs)/.test(ren(q.t))).map(q => q.id);
  assert.deepEqual(fel.filter(id => id !== '1.432'), []);
});
