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
    M3: { '3.987': 16, '3.1105': 30, '3.990': 5, '3.1044': 16, '2.754': 5, '3.1096': 24, '3.1107': 20, '3.1062': 8, '3.911': 15, '3.1001': 6, '3.917': 400, '3.879': 3, '3.883': 15, '3.933': 11 },
    f2: { '5.59': 200, '6.60': 2 / Math.sqrt(1 - .95 ** 2), '6.63': 50 * Math.sqrt(1 - .81), '3.134': .9, '2.197': 10 ** 3.5 },
  };
  for (const [B, namn] of [[M1, 'M1'], [M3, 'M3'], [f2, 'f2']]) for (const [id, v] of Object.entries(V[namn])) {
    a.ok(Math.abs(B[id].rättSvar - v) < 1e-6 * Math.abs(v), `${id}: ${B[id].rättSvar} ≠ ${v}`);
  }
  a.notEqual(M1['0.795'].t.replace(/\D/g, ''), M1['0.827'].t.replace(/\D/g, ''));
});

test('delfrågans svar är samma som kortets svar', () => {
  const fel = [];
  for (const f of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) for (const u of las(`${f}.js`)) {
    const D = u.spelDelar || [];
    if (u.id === '3.132' && f === 'uppgiftermato1') continue; // egna data i delfrågorna, se agent/FELRAPPORTER_2026-11-02_1338.md
    if (u.historisk || !Array.isArray(u.rättSvar) || u.rättSvar.length !== D.length) continue;
    D.forEach((d, i) => {
      const x = [].concat(d.rättSvar), y = [].concat(u.rättSvar[i]);
      if (x.some((v, j) => typeof v === 'number' && typeof y[j] === 'number' && Math.abs(v - y[j]) > .03 * Math.abs(y[j]) + 1e-12)) fel.push(`${f} ${u.id}${d.etikett}: ${x} ≠ ${y}`);
    });
  }
  a.deepEqual(fel, []);
  a.match(las('uppgifter.js').find(u => u.id === '9.98').spelDelar[0].s, /Svar:<\/strong>\s46,0\s/);
});

test('facit talar inte om "kortet", och textindex och grundämnen står rakt', () => {
  const fel = [];
  for (const u of las('uppgifter.js').concat(F2)) {
    const h = JSON.stringify([u.t, u.s, u.spelDelar]);
    if (/[Kk]ortet anger|[Kk]ortets givna|_\{(tot|kond|kyl|öppen|täppt|Tokyo)\}|_\{\d+\}(U|Ba|Kr|He|Ni)(?![a-z])/.test(h) && !u.historisk) fel.push(u.id);
  }
  a.deepEqual(fel, []);
});
