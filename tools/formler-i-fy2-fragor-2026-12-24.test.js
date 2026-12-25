// Kvalitetslyftet omgång 237: formler i Fy2:s texter är matematik, och "svartkropp" skrivs likadant överallt.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const w = {};
new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgifter2.js'), 'utf8'))(w);
const BANK = Object.values(w).find(Array.isArray).filter(q => !q.historisk);
const texter = q => [q.t, q.s, q.ledtrad, q.spelIntro, ...(q.spelDelar || []).flatMap(d => [d.t, d.fraga, d.s, d.ledtrad]),
  ...(q.alternativ || []).flatMap(a => [a.txt, a.kommentar])].filter(x => typeof x === 'string')
  .map(s => s.replace(/<svg[\s\S]*?<\/svg>|<table[\s\S]*?<\/table>/g, ''));

test('inga upphöjda tal eller storheter i HTML', () => {
  const fel = [];
  for (const q of BANK) for (const s of texter(q)) {
    const m = s.replace(/\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]/g, '').match(/<su[bp]>|<(em|i)>[A-Za-z]{1,2}<\/\1>/);
    if (m) fel.push(`${q.id}: ${m[0]}`);
  }
  assert.deepEqual(fel, []);
});

test('svartkropp är ett ord', () => {
  for (const q of BANK) for (const s of texter(q)) assert.doesNotMatch(s, /svarta? kropp/i, q.id);
});

test('kontrollprov', () => {
  const t = id => BANK.find(q => q.id === id).t;
  assert.match(t('6.10'), /farten \\\(0\{,\}75c\\\) relativt jorden/);
  assert.match(t('3.111'), /\\\(4\{,\}5\\cdot10\^\{4\}\\\) N\/C/);
  assert.match(t('4.52'), /E_n=-\\dfrac\{13\{,\}6\}\{n\^2\}/);
});
