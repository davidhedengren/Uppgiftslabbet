// Omgång 117: ledtrådarna frågar efter mellanresultatet i stället för att skriva ut det.
const test = require('node:test'), assert = require('node:assert'), fs = require('fs'), path = require('path');
const ROT = path.join(__dirname, '..');
const FIL = { ma1: 'uppgifterma1.js', mato1: 'uppgiftermato1.js', mato2: 'uppgiftermato2.js', matf1: 'uppgiftermatf1.js', fy1: 'uppgifter.js' };
const las = f => { const w = {}; new Function('window', fs.readFileSync(path.join(ROT, f), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const B = Object.fromEntries(Object.entries(FIL).map(([k, f]) => [k, new Map(las(f).map(q => [q.id, q]))]));
const ren = s => String(s || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\u00a0/g, ' ');
const rader = fs.readFileSync(path.join(__dirname, 'ledtradar-utan-mellanresultat-2026-12-23.txt'), 'utf8').split(/\r?\n/).filter(r => r && r[0] !== '#');
const poster = rader.map(r => { const m = /^(\w+) ([\d.]+)([a-h]?) \| (.+)$/.exec(r); assert.ok(m, r); return { kurs: m[1], id: m[2], del: m[3], text: m[4] }; });
const ratt = (kurs, id, del) => { const q = B[kurs].get(id); return del ? { q, d: q.spelDelar.find(x => x.etikett.replace(')', '') === del) } : { q, d: q }; };

test('ledtrådarna är inlagda och ställer frågor', () => {
  for (const { kurs, id, del, text } of poster) {
    const { d } = ratt(kurs, id, del);
    assert.equal(ren(d.ledtrad).trim(), text.replace(/&lt;/g, '&lt;'), `${kurs} ${id}${del}`);
    assert.match(text, /\?/, id);
  }
});

test('den nya ledtråden innehåller inte svaret', () => {
  for (const { kurs, id, del, text } of poster) {
    const { q, d } = ratt(kurs, id, del);
    const svar = [].concat(d['rättSvar'] ?? []).filter(x => typeof x === 'number' && Math.abs(x) > 9).map(x => String(x).replace('.', ','));
    const fraga = ren(q.t + (q.spelIntro || '') + (d.t || '') + (d.fraga || ''));
    const tal = text.replace(/\{,\}/g, ',').match(/\d+(?:[ \u00a0]\d{3})*(?:,\d+)?/g) || [];
    for (const s of svar) if (!fraga.includes(s)) assert.ok(!tal.includes(s), `${kurs} ${id}${del}: ${s}`);
  }
});

test('talfaktorn i grundpotensform står inte i ledtråden', () => {
  for (const q of B.ma1.values()) for (const d of [q, ...(q.spelDelar || [])]) {
    const f = ren(d.t || d.fraga);
    if (!/^\s*Skriv [^?]*i grundpotensform/.test(f)) continue;
    const m = /\b([1-9],\d+)\b/.exec(ren(d.ledtrad).replace(/\{,\}/g, ','));
    assert.ok(!m || f.replace(/\{,\}/g, ',').includes(m[1]), `${q.id}${d.etikett || ''}: ${d.ledtrad}`);
  }
});
