// Omgång 22: inga dubbletter som bara skiljer sig i TeX-skrivsätt, och kortets svarsrader stämmer med delfrågornas (2026-12-22).
const test = require('node:test');
const a = require('node:assert/strict');
const fs = require('fs');
const path = require('path');

const las = f => { const s = fs.readFileSync(path.join(__dirname, '..', f), 'utf8'); return JSON.parse(s.slice(s.indexOf('['), s.lastIndexOf(']') + 1)); };
const norm = h => String(h || '').replace(/<svg[\s\S]*?<\/svg>/g, m => m).replace(/<(?!\/?(svg|path|line|text|circle|rect|poly))[^>]+>/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>')
  .replace(/&nbsp;|[\u00a0\u202f]/g, ' ').replace(/\\(,|;|!|quad|qquad|left|right|displaystyle|limits|big|Big)(?![a-z])/g, '').replace(/\\[dt]?frac/g, '\\frac')
  .replace(/\\(lt|gt)(?![a-z])/g, (m, x) => (x === 'lt' ? '<' : '>')).replace(/\\[()[\]]/g, '').replace(/[{}\s.,:?]/g, '').toLowerCase();
const svar = h => [...String(h).matchAll(/Svar:<\/strong>([\s\S]*?)<\/p>/g)].map(m => m[1].replace(/<[^>]+>/g, '').replace(/[\s\u00a0.]/g, ''));
const BANKER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];

test('inget kort eller delkort är samma uppgift som ett annat', () => {
  const fel = [];
  for (const f of BANKER) {
    const sett = new Map();
    for (const u of las(`${f}.js`)) {
      if (u.historisk || u.spel === false) continue;
      const D = (u.spelDelar || []).filter(d => d.spel !== false);
      for (const t of D.length ? D.map(d => d.t || (u.spelIntro || '') + (d.fraga || '')) : [u.t]) {
        const k = norm(t);
        if (k.length < 12) continue;
        if (sett.has(k) && sett.get(k) !== u.id) fel.push(`${f} ${sett.get(k)} = ${u.id}`);
        sett.set(k, u.id);
      }
    }
  }
  a.deepEqual(fel, []);
});

test('de omskrivna flerdelskorten har samma svarsrad i kortet och i delfrågan', () => {
  const kort = { uppgifter: ['9.13'], uppgifterma1: ['0.1330', '0.1336', '0.1340', '0.1337', '0.1338', '0.1370', '1.1808'], uppgiftermato1: ['1.169', '2.303', '1.1098'], uppgiftermato2: ['1.126', '1.78', '3.23', '3.06', '3.47', '3.104'] };
  for (const [f, ids] of Object.entries(kort)) for (const u of las(`${f}.js`)) if (ids.includes(u.id)) a.deepEqual(svar(u.s), u.spelDelar.flatMap(d => svar(d.s)), u.id);
});

test('integraler, potenser och trigonometri är rätt räknade', () => {
  const Q = Object.fromEntries(las('uppgiftermato2.js').map(u => [u.id, u]));
  const I = (f, p, q, n = 20000) => { let s = 0; const h = (q - p) / n; for (let i = 0; i < n; i++) s += f(p + (i + .5) * h) * h; return s; };
  const nara = (x, y, id) => a.ok(Math.abs(x - y) < 1e-5, `${id}: ${x} ≠ ${y}`);
  nara(Q['3.23'].rättSvar[0], I(x => 3 * x * x + 4, 0, 2), '3.23'); nara(Q['3.06'].rättSvar[2], I(x => 3 / x, 1, Math.E), '3.06'); nara(Q['3.485'].rättSvar, I(x => 1 / x, 1, Math.E ** 3), '3.485');
  nara(Q['3.481'].rättSvar, I(x => 3 * x * x, 0, 3), '3.481'); nara(Q['3.484'].rättSvar, I(Math.sin, 0, Math.PI / 2), '3.484'); nara(Q['3.104'].rättSvar[2], I(Math.sin, Math.PI / 2, Math.PI), '3.104');
  nara(Q['3.190'].rättSvar[1], I(Math.cos, Math.PI / 6, Math.PI / 2), '3.190'); nara(Q['1.126'].rättSvar[2], Math.tan(315 * Math.PI / 180), '1.126'); nara(Math.E ** 2 - 1, I(Math.exp, 0, 2), '3.47');
  a.equal(Q['3.47'].rättSvar[2], 'e^2-1');
});
