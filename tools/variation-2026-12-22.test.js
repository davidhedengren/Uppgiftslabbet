// Omgång 12: varierade frågor om komplexa tal, alla lösningar i stället för en omväg, och frågor som ledtrådar i Fy2 (2026-12-22).
const test = require('node:test');
const a = require('node:assert/strict');
const fs = require('fs');
const path = require('path');

const las = f => { const s = fs.readFileSync(path.join(__dirname, '..', f), 'utf8'); return JSON.parse(s.slice(s.indexOf('['), s.lastIndexOf(']') + 1)); };
const Q = f => Object.fromEntries(las(f).map(u => [u.id, u]));
const ren = h => String(h || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ');

const tal = s => { // "3-2i", "-1+5*i", "7", "i" → [re, im]
  const t = String(s).replace(/[*\s]/g, ''); let re = 0, im = 0;
  for (const m of t.matchAll(/([+-]?)(\d*)(i?)/g)) {
    if (!m[2] && !m[3]) continue;
    const v = (m[1] === '-' ? -1 : 1) * (m[2] ? +m[2] : 1);
    if (m[3]) im += v; else re += v;
  }
  return [re, im];
};
const plus = (x, y) => [x[0] + y[0], x[1] + y[1]];
const g = (k, x) => [k * x[0], k * x[1]];
const ggr = (x, y) => [x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0]];
const konj = x => [x[0], -x[1]];
const RAKNA = {
  'z_1+z_2': plus, 'z_1-z_2': (x, y) => plus(x, g(-1, y)), 'z_1z_2': ggr, '\\overline{z_1}': konj,
  '2z_1+z_2': (x, y) => plus(g(2, x), y), 'z_1-3z_2': (x, y) => plus(x, g(-3, y)), 'z_1^2': x => ggr(x, x), '\\overline{z_2}': (x, y) => konj(y),
  '\\overline{z_1}+z_2': (x, y) => plus(konj(x), y), 'z_1-\\overline{z_2}': (x, y) => plus(x, g(-1, konj(y))),
  'z_1\\overline{z_1}': x => ggr(x, konj(x)), '\\overline{z_1+z_2}': (x, y) => konj(plus(x, y)),
  'z_2-z_1': (x, y) => plus(y, g(-1, x)), 'iz_1': x => ggr([0, 1], x), 'z_1\\overline{z_2}': (x, y) => ggr(x, konj(y)),
};

test('Ma4 4.223–4.238 har fyra olika uppsättningar frågor med rätt svar', () => {
  const B = Q('uppgiftermato2.js');
  const satser = {};
  for (let n = 223; n <= 238; n++) {
    const u = B['4.' + n];
    const [, x, y] = u.spelIntro.match(/z_1=(.*?)\\\) och \\\(z_2=(.*?)\\\)/);
    const fragor = u.spelDelar.map(d => ren(d.fraga).trim());
    satser[fragor.join('|')] = (satser[fragor.join('|')] || 0) + 1;
    fragor.forEach((f, i) => {
      const uttryck = f.match(/\\\((.*?)\\\)/)[1];
      a.ok(RAKNA[uttryck], uttryck);
      let v = RAKNA[uttryck](tal(x), tal(y));
      if (/imaginärdelen/.test(f)) v = [v[1], 0];
      a.deepEqual(tal(u.rättSvar[i]).map(k => k + 0), v.map(k => k + 0), `${u.id} ${uttryck}`);
      a.ok(u.t.includes(uttryck), u.id);
      a.ok(u.spelDelar[i].ledtrad.includes('?'), u.id);
    });
  }
  a.deepEqual(Object.values(satser), [4, 4, 4, 4]);
});

test('ekvationer frågar efter alla lösningar, inte summan eller den största', () => {
  const fel = [];
  for (const f of ['uppgiftermato1.js', 'uppgiftermato2.js']) for (const u of las(f)) for (const h of [u.t, ...(u.spelDelar || []).map(d => d.t || d.fraga)])
    if (/summan av värdena|Ange den (största|minsta) lösningen|(Ange|och ange) den positiva lösningen/.test(ren(h).replace(/ange den positiva lösningen med/gi, ''))) fel.push(`${f} ${u.id}`);
  a.deepEqual([...new Set(fel)], []);
});

test('lösningarna stämmer', () => {
  const B = Q('uppgiftermato1.js');
  const F = {
    '1.425': x => x * x - 9, '1.426': x => x * x - 5 * x + 6, '1.427': x => x * x + x - 12, '1.428': x => x ** 3 - x,
    '2.514': x => 3 * x * x - 3, '2.515': x => 4 * x ** 3 - 64 * x, '2.517': x => 4 * x ** 3 - 12 * x * x, '2.684': x => 3 * x * x - 12 * x - 15,
    '1.475': x => Math.abs(x + 1) - 4, '1.534': x => Math.abs(x + 2) - 3, '1.476': x => (x - 2) * (x + 2),
  };
  for (const [id, f] of Object.entries(F)) {
    const u = B[id], noll = [];
    for (let x = -20; x <= 20; x++) if (Math.abs(f(x)) < 1e-9) noll.push(x);
    a.deepEqual(u.rättSvar, noll, id);
    for (const k of ['svarFormat', 'svarEtiketter', 'tolerans']) a.equal(u[k].length, noll.length, `${id} ${k}`);
    for (const x of noll) a.ok(u.s.split('Svar:')[1].includes(`x=${x}\\)`), id);
    a.equal(u.kgInstruktion, undefined, id);
  }
  a.deepEqual(Q('uppgiftermato2.js')['1.582'].rättSvar, [180, 360]);
});

test('alla ledtrådar i Fy1, Fy2, Matf1, Ma1, Ma3c och Ma4 ställer en fråga', () => {
  const fel = [];
  for (const u of [...las('uppgifter.js'), ...las('uppgifter2.js'), ...las('uppgiftermatf1.js'), ...las('uppgifterma1.js'), ...las('uppgiftermato1.js'), ...las('uppgiftermato2.js')]) if (!u.historisk) for (const [e, h] of [['', u.ledtrad], ...(u.spelDelar || []).map(d => [d.etikett, d.ledtrad])])
    if (ren(h).trim() && !h.includes('?')) fel.push(u.id + e);
  a.deepEqual(fel, []);
});

test('inget mindre än-tecken i en formel läses som en HTML-tagg', () => {
  const fel = [];
  for (const f of ['uppgifter.js', 'uppgifter2.js', 'uppgifterma1.js', 'uppgiftermatf1.js', 'uppgiftermato1.js', 'uppgiftermato2.js'])
    for (const u of las(f)) for (const m of JSON.stringify(u).matchAll(/\\\\\(.*?\\\\\)|\\\\\[.*?\\\\\]/g)) if (/<[a-zA-Z]/.test(m[0]) && !/<(br|b|i|em|sub|sup|span|svg|p|div)\b/.test(m[0])) fel.push(`${f} ${u.id}: ${m[0].slice(0, 60)}`);
  a.deepEqual(fel, []);
});
