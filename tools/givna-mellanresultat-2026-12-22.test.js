// Omgång 20: givna mellanresultat i delfrågor ska stämma med tidigare svar, och de nya sammanhangen har rätt svar (2026-12-22).
const test = require('node:test');
const a = require('node:assert/strict');
const fs = require('fs');
const path = require('path');

const las = f => { const s = fs.readFileSync(path.join(__dirname, '..', f), 'utf8'); return JSON.parse(s.slice(s.indexOf('['), s.lastIndexOf(']') + 1)); };
const F2 = las('uppgifter2.js');
const ren = h => String(h || '').replace(/<sup>(.*?)<\/sup>/g, '^$1').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/[\u00a0\u202f]|\\,/g, ' ').replace(/\{,\}/g, ',').replace(/\s+/g, ' ').trim();
const tal = s => [...s.matchAll(/(?<![\d,^{−-])\d+(?: \d{3})*(?:,\d+)?/g)].map(m => parseFloat(m[0].replace(/ /g, '').replace(',', '.')));
const nr = z => { z = Math.abs(z); if (!z) return 0; while (z >= 10) z /= 10; while (z < 1) z *= 10; return z; };

test('givna värden i Fy2-delfrågor finns i kortet eller stämmer med ett svar', () => {
  const kanda = new Set(['1.69', '4.423']); // jämförelsevärden och en omräknad gitterkonstant
  const fel = [];
  for (const u of F2) {
    if (u.historisk || kanda.has(u.id) || (u.spelDelar || []).length < 2) continue;
    const kort = ren(u.t);
    const iKort = tal(kort).concat(tal(ren(u.s))).map(nr);
    const svar = [].concat(u.rättSvar ?? [], ...u.spelDelar.map(d => d.rättSvar ?? [])).filter(x => typeof x === 'number').map(nr);
    for (const d of u.spelDelar) for (const m of ren(d.t || d.fraga).split(/(?<=[.?!])\s+/)) {
      if (m.endsWith('?') || kort.includes(m) || /^(Beräkna|Bestäm|Ange|Visa|Rita|Avgör)/.test(m)) continue;
      for (const x of tal(m.replace(/\\cdot ?10\^\{?-?\d+\}?|·10(?:[⁻⁰-⁹¹²³]+|\^[−-]?\d+)/g, '')).filter(x => x > 0).map(nr)) {
        if (!iKort.some(k => Math.abs(k - x) < 1e-4) && !svar.some(s => Math.abs(s - x) < .015 * s || Math.abs(s - x) > 8.8)) fel.push(`${u.id}${d.etikett}: ${m}`);
      }
    }
  }
  a.deepEqual(fel, []);
});

test('svaren stämmer med talen i korten med nya sammanhang', () => {
  const M1 = Object.fromEntries(las('uppgifterma1.js').map(u => [u.id, u]));
  const M3 = Object.fromEntries(las('uppgiftermato1.js').map(u => [u.id, u]));
  const f2 = Object.fromEntries(F2.map(u => [u.id, u]));
  const V = {
    M1: { '0.827': 4 * 9 / 3, '0.683': Math.floor(2400 / 3.4), '0.692': 1680 / 4.8, '0.689': 1260 / 4.2, '0.690': 720 / 1.8, '0.691': 450, '0.1131': 1250, '0.1132': 1080 },
    M3: { '3.987': 16, '3.1105': 30, '3.990': 5, '3.1044': 16, '2.754': 5, '3.1096': 24, '3.1107': 20, '3.1062': 6, '3.911': 15, '3.1001': 6, '3.917': 400, '3.879': 3, '3.883': 15, '3.933': 11 },
    f2: { '5.59': 200, '6.60': 2 / Math.sqrt(1 - .95 ** 2), '6.63': 50 * Math.sqrt(1 - .81), '3.134': .9, '2.197': 10 ** 3.5 },
  };
  for (const [B, namn] of [[M1, 'M1'], [M3, 'M3'], [f2, 'f2']]) for (const [id, v] of Object.entries(V[namn])) {
    a.ok(Math.abs(B[id].rättSvar - v) < 1e-6 * Math.abs(v), `${id}: ${B[id].rättSvar} ≠ ${v}`);
  }
  a.notEqual(M1['0.795'].t.replace(/\D/g, ''), M1['0.827'].t.replace(/\D/g, ''));
});
