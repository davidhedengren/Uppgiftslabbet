/* Kvalitetslyftet omgång 124: enheten vid svarsrutan är densamma som i facits svarsrad.
   Se tools/svarsruta-med-facits-enhet-2026-12-23.py. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const ROT = path.join(__dirname, '..');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(ROT, f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const FILER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const ENHET = String.raw`[kMGcdmµn]?(?:m[²³]?|Pa|N|J|W|Hz|Sv|Gy|Bq|Ω|V|A|C|F|T|s|g|eV|Wh)`;
const ren = s => s.replace(/\\(?:mathrm|text)\s*\{([^{}]*)\}/g, '$1').replace(/\\mathrm\s+/g, '').replace(/\\Omega/g, 'Ω').replace(/\\mu\s*/g, 'µ')
  .replace(/\\[,;: ]/g, ' ').replace(/\^\{?2\}?/g, '²').replace(/\^\{?3\}?/g, '³').replace(/\\[()]|<[^>]+>/g, '').replace(/&nbsp;|\u00a0/g, ' ').replace(/μ/g, 'µ');

test('Enheten vid svarsrutan står också i facits svar', () => {
  const fel = [], hel = new RegExp(`^${ENHET}$`);
  let antal = 0;
  const koll = (id, s, enhet) => {
    if (typeof enhet !== 'string' || !hel.test(enhet)) return;
    const rader = [...(s || '').matchAll(/<strong>Svar:<\/strong>([\s\S]*?)<\/p>/g)];
    if (rader.length !== 1) return;
    const skrivna = [...ren(rader[0][1]).matchAll(new RegExp(String.raw`[\d⁰¹²³⁴-⁹}]\s*(${ENHET})(?![\p{L}\d²³/·⁻])`, 'gu'))].map(m => m[1]);
    if (!skrivna.length) return;
    antal++;
    if (!skrivna.includes(enhet)) fel.push(`${id}: ${enhet} mot ${skrivna}`);
  };
  for (const f of FILER) for (const q of bank(f)) {
    if (q.alternativ || q.historisk) continue;
    if (!Array.isArray(q.rättSvar)) koll(f + ' ' + q.id, q.s, q.svarEnhet);
    (q.spelDelar || []).forEach((d, i) => koll(f + ' ' + q.id + d.etikett, d.s, d.svarEnhet || (Array.isArray(q.svarEnhet) ? q.svarEnhet[i] : null)));
  }
  assert.deepEqual(fel, []);
  assert.ok(antal > 4000, String(antal));
});

test('Svaret är omräknat till den nya enheten', () => {
  const fy1 = bank('uppgifter'), fy2 = bank('uppgifter2');
  const nara = (q, i, v) => { const r = i === null ? q.rättSvar : q.rättSvar[i]; assert.ok(Math.abs(r - v) < 1e-3 * v, q.id + ': ' + r); };
  nara(fy1.find(q => q.id === '6.436'), 0, 998 * 9.82 * 10 / 1000);
  nara(fy1.find(q => q.id === '8.930'), null, 230 / 0.22 / 1000);
  nara(fy1.find(q => q.id === '2.384'), null, 0.34 * 6);
  nara(fy2.find(q => q.id === '3.348'), null, 720 / 80);
  nara(fy2.find(q => q.id === '2.426'), null, 340 / 60);
});
