// Omgång 18: varierade frågor om extrempunkter, primitiva funktioner och tangenter i Ma3c, och konkretare ledtrådar i Fy1 (2026-12-22).
const test = require('node:test');
const a = require('node:assert/strict');
const fs = require('fs');
const path = require('path');

const las = f => { const s = fs.readFileSync(path.join(__dirname, '..', f), 'utf8'); return JSON.parse(s.slice(s.indexOf('['), s.lastIndexOf(']') + 1)); };
const ren = h => String(h || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
const FILER = ['uppgifter.js', 'uppgifter2.js', 'uppgifterma1.js', 'uppgiftermatf1.js', 'uppgiftermato1.js', 'uppgiftermato2.js'];
const M3 = Object.fromEntries(las('uppgiftermato1.js').map(u => [u.id, u]));

// "-(t-2)(t-6)", "x^2-36" → funktion
const funk = s => { const js = s.replace(/x/g, 't').replace(/\^/g, '**').replace(/(\d)t/g, '$1*t').replace(/\)\(/g, ')*('); return new Function('t', `return ${js.replace(/^-\(/, '-1*(')}`); };

// kort: true = f' går från + till − i svaret (max), false = från − till + (min)
const BYTE = {
  '3.840': true, '3.907': true, '3.914': false, '3.925': true, '3.1056': true, '3.1059': false, '3.931': false, '3.852': false, '3.924': false, '3.976': true,
  '2.778': false, '3.972': true, '3.929': true, '3.843': false, '3.1102': false, '3.975': false, '3.977': false, '3.876': true,
};

test('extrempunkterna räknas om ur derivatan i frågan, och svaret finns inom tidsintervallet', () => {
  for (const [id, max] of Object.entries(BYTE)) {
    const u = M3[id], m = u.t.match(/[fghNK]'\([xt]\)=([^\\]+)\\\)/), f = funk(m[1]), x = u.rättSvar;
    a.equal(Math.abs(f(x)), 0, id);
    a.ok(max ? f(x - .1) > 0 && f(x + .1) < 0 : f(x - .1) < 0 && f(x + .1) > 0, id);
    const g = u.t.match(/0\\le t\\le(\d+)/);
    if (g) { a.ok(x > 0 && x < +g[1], id); a.ok(u.svarEnhet, id); a.ok(!/[fg]'\(x\)|\(x-/.test(u.s), `${id} gammalt namn i facit`); }
  }
  // 3.976 och 3.1056 skiljer sig bara i funktionens namn och tecknet framför parenteserna
  a.ok(new Set(Object.keys(BYTE).map(id => ren(M3[id].t).replace(/\\\(.*?\\\)/g, '§'))).size >= Object.keys(BYTE).length - 1, 'frågorna är olika');
});

test('primitiva funktioner i sammanhang ger rätt värde', () => {
  // id: [primitiv funktion utan C, villkorets t, villkorets värde, sökt t]
  const P = { '3.861': [t => t * t, 0, 2, 1], '3.862': [t => 3 * t ** 3, 0, -1, 1], '3.1012': [t => 2 * t ** 3 - t * t, 1, 2, 2], '3.1010': [t => t ** 4, 1, 5, 2],
    '3.1074': [t => t * t, 0, 2, 2], '3.945': [t => 3 * t ** 3, 0, 2, 1], '3.1013': [t => t ** 4, 1, 3, 2], '3.875': [t => t ** 3, 0, -1, 2] };
  for (const [id, [F, t0, v, t]] of Object.entries(P)) {
    a.equal(M3[id].rättSvar, F(t) - F(t0) + v, id);
    if (/^3\.(1074|945|1013|875)$/.test(id)) a.ok(!/F\(|\bx\b/.test(ren(M3[id].s)), id);
  }
});

test('en tangent dras till en graf eller kurva, och frågor säger alla i stället för samtliga', () => {
  const fel = [];
  for (const f of FILER) for (const u of las(f)) for (const h of [u.t, u.spelIntro, ...(u.spelDelar || []).flatMap(d => [d.t, d.fraga])]) {
    if (/tangentens ekvation till|[Tt]angenten till \\[([]f\(x\)=/.test(ren(h))) fel.push(`${f} ${u.id} tangent`);
    if (/\bsamtliga\b/i.test(ren(h))) fel.push(`${f} ${u.id} samtliga`);
  }
  a.deepEqual(fel, []);
});

test('tre Fy1-kort har all information i delfrågan och bara en gång', () => {
  const F = Object.fromEntries(las('uppgifter.js').map(u => [u.id, u]));
  const d = (id, e) => F[id].spelDelar.find(x => x.etikett === e);
  a.match(d('9.335', 'a').t, /uran-238/);
  for (const e of ['a', 'b']) a.equal((d('9.85', e).t.match(/halveringstiden/g) || []).length, 1);
  a.equal((d('9.4', 'a').t.match(/<table>/g) || []).length, 1);
  a.ok(Math.abs(Math.log(2) / (6 * 3600) - 3.209e-5) < 1e-8);
});
