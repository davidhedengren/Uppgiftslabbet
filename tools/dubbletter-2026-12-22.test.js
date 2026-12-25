// Dubbletter som bara skiljer sig i mellanslag, uppställning eller formelkod (2026-12-22, tools/dubbletter-2026-12-22.py).
const test = require('node:test');
const a = require('node:assert/strict');
const fs = require('fs');
const path = require('path');

const las = f => { const s = fs.readFileSync(path.join(__dirname, '..', f), 'utf8'); return JSON.parse(s.slice(s.indexOf('['), s.lastIndexOf(']') + 1)); };
const BANKER = ['uppgifter.js', 'uppgifter2.js', 'uppgifterma1.js', 'uppgiftermatf1.js', 'uppgiftermato1.js', 'uppgiftermato2.js'];
// Kort med samma text men olika figurer är olika uppgifter, så figuren får bli kvar i jämförelsen.
const norm = h => String(h || '').replace(/<(?!\/?(svg|path|line|circle|polyline|polygon|rect|text|ellipse)\b)[^>]+>/g, '').replace(/&nbsp;/g, '')
  .replace(/&lt;|\\lt/g, '<').replace(/&gt;|\\gt/g, '>').replace(/\\[dt]?frac/g, '\\frac').replace(/\{,\}/g, ',')
  .replace(/\\displaystyle|\\left|\\right|\\[,;!]/g, '').replace(/\\[[\]()]/g, '').replace(/[\s{}~.:;?]/g, '').toLowerCase();

test('ingen uppgift är samma som en annan med annan uppställning', () => {
  const fel = [];
  for (const f of BANKER) {
    const sett = new Map();
    for (const u of las(f)) {
      if (u.historisk || !u.t) continue;
      const k = norm(u.t) + '|' + JSON.stringify((u.alternativ || []).map(x => (x && x.txt) || x));
      if (sett.has(k)) fel.push(`${f}: ${u.id} är samma uppgift som ${sett.get(k)}`);
      sett.set(k, u.id);
    }
  }
  a.deepEqual(fel, []);
});

test('ingen fristående formel slutar med punkt mitt i meningen', () => {
  const fel = [];
  for (const f of BANKER) for (const u of las(f)) for (const h of [u.t, u.spelIntro, ...(u.spelDelar || []).flatMap(d => [d.t, d.fraga])])
    if (/\.\s*\\\]\s*<\/p>\s*<p>(för|där|och|då|när|om) /.test(String(h || ''))) fel.push(`${f}: ${u.id}`);
  a.deepEqual(fel, []);
});

test('de nya svaren', () => {
  const Q = f => Object.fromEntries(las(f).map(u => [u.id, u]));
  const ma1 = Q('uppgifterma1.js'), ma3 = Q('uppgiftermato1.js'), ma4 = Q('uppgiftermato2.js');
  a.equal(ma1['1.1767'].rättSvar, 5);
  for (const x of ma3['1.1321'].rättSvar) a.equal(2 * x ** 3 - 18 * x, 0);
  a.equal(ma3['3.1103'].rättSvar, 2 ** 4 - 1);
  a.equal(ma3['3.286'].rättSvar, (9 + 9) - (1 + 3));
  a.deepEqual(ma4['3.40'].rättSvar, [9, 0.5, 6, '2e^3-2']);
  const r = Math.PI / 180;
  for (const v of ma4['1.243'].rättSvar) a.ok(Math.abs(Math.sin(2 * v * r) - Math.sqrt(3) * Math.sin(v * r)) < 1e-12);
  for (const id of ['1.38', '1.145', '1.70', '3.40', '3.34']) {
    const u = ma4[id];
    a.equal(u.rättSvar.length, u.spelDelar.length, id);
    for (const d of u.spelDelar) { a.ok(u.t.includes(d.fraga.slice(3, -4)), id); a.match(d.s, /facit-rubrik/); }
  }
});

test('pappret stavas likadant och långa tal i frågor är grupperade', () => {
  const fel = [];
  for (const f of BANKER) for (const u of las(f)) {
    if (/papperet/.test([u.t, u.s, u.ledtrad, ...(u.spelDelar || []).flatMap(d => [d.t, d.fraga, d.s, d.ledtrad])].join(' ').replace(/<svg[\s\S]*?<\/svg>/g, ''))) fel.push(`${f}: ${u.id} papperet`);
    const x = String(u.t || '').replace(/<svg[\s\S]*?<\/svg>|<(code|pre)[\s\S]*?<\/\1>|\\\(.*?\\\)|\\\[[\s\S]*?\\\]|<[^>]+>/g, ' ');
    if (/(?<![\d,.])\d{5,} ?(km|kr|cm|m|K|timmar|är|delbart)\b/.test(x)) fel.push(`${f}: ${u.id} långt tal`);
  }
  a.deepEqual(fel, []);
});
