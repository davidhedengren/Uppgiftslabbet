#!/usr/bin/env node
'use strict';
/*
 * Kandidatlista: delkort som inte använder inledningens data (användarens finslipning 2026-12-16, punkt 3).
 *
 * Kunskapsgymmet visar en uppgift med deluppgifter som en kedja a → b → c med hela inledningen överst. En del som
 * inte använder några av inledningens tal (ofta en begreppsfråga sist) får då data som eleven inte behöver, som
 * elpris och effekt i Fy1 8.5c. Skriptet FLAGGAR sådana delar och ändrar ingenting: varje uppgift ska läsas för
 * hand innan den eventuellt får `kgFristaendeDelar: true` och egna deltexter (se
 * tools/bygg-fy1-fristaende-delkort-2026-12-16.py och agent/KVALITETSLYFT_FRISTAENDE_DELKORT_2026-12-16.md).
 *
 * Villkor: inledningen (spelIntro, annars det gemensamma första stycket) har minst två tal; delen är ett flerval
 * eller saknar numeriskt svar; varken delens fråga, alternativ eller facit innehåller något av inledningens tal.
 *
 *   node tools/bygg-fristaende-delkort-lista.js   # skriver granskning/2026-12-16/fristaende-delkort.md
 */
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const ROT = path.resolve(__dirname, '..');
const BANKER = [['Fy1', 'uppgifter.js'], ['Ma1', 'uppgifterma1.js'], ['Ma3c', 'uppgiftermato1.js'], ['Fy2', 'uppgifter2.js'],
  ['Ma2', 'uppgifterma2.js'], ['Ma4', 'uppgiftermato2.js'], ['Ma5', 'uppgiftermatf1.js']];

const ren = (s) => String(s || '').replace(/\{,\}/g, ',').replace(/\\[,;! ]/g, ' ').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\\[a-zA-Z]+/g, ' ')
  .replace(/\s+/g, ' ').trim();
/* Tal med minst två tecken eller med decimal, så att ”1” och ”2” i vanlig text inte räknas. */
const tal = (s) => [...new Set((ren(s).match(/\d+(?:[,.]\d+)?/g) || []).filter((x) => x.length >= 2 || /[,.]/.test(x))
  .map((x) => x.replace('.', ',')))];

function lasBank(fil) {
  const c = { window: {} };
  vm.runInNewContext(fs.readFileSync(path.join(ROT, fil), 'utf8'), c);
  return Object.values(c.window).find(Array.isArray);
}

function kandidater(bank) {
  const ut = [];
  for (const q of bank) {
    if (q.spel === false || q.spelDelning !== 'deluppgifter' || !Array.isArray(q.spelDelar) || q.spelDelar.length < 2) continue;
    if (q.kgFristaendeDelar === true) continue;
    const intro = q.spelIntro || (String(q.t || '').match(/^<p>[\s\S]*?<\/p>/) || [''])[0];
    const introTal = tal(intro);
    if (introTal.length < 2) continue;
    for (const d of q.spelDelar) {
      if (d.spel === false) continue;
      // Bara delar utan talsvar: flerval eller fritext. Talsvar kan ligga på delen eller i huvuduppgiftens listor.
      const i = q.spelDelar.indexOf(d);
      const format = d.svarFormat !== undefined ? d.svarFormat : (Array.isArray(q.svarFormat) ? q.svarFormat[i] : q.svarFormat);
      const svar = d.rättSvar !== undefined ? d.rättSvar : (Array.isArray(q.rättSvar) ? q.rättSvar[i] : undefined);
      const harTal = (v) => typeof v === 'number' || (Array.isArray(v) && v.some(harTal)) || (typeof v === 'string' && /\d/.test(v));
      if (!Array.isArray(d.alternativ) && (harTal(svar) || /numer|tal|uttryck|ekvation|koordinat|intervall/i.test(String(format || '')))) continue;
      const egen = [d.fraga, d.t && d.t.replace(intro, ''), d.s, ...(d.alternativ || []).flatMap((a) => [a.txt, a.kommentar])].join(' ');
      const egnaTal = tal(egen);
      if (introTal.some((x) => egnaTal.includes(x))) continue;
      ut.push({ id: q.id, et: d.etikett, omr: q.omr, intro: ren(intro).slice(0, 110), fraga: ren(d.fraga || d.t).slice(-110) });
    }
  }
  return ut;
}

const rader = ['# Delkort som inte använder inledningens data (kandidater)', '',
  'Byggd med `node tools/bygg-fristaende-delkort-lista.js`. Heuristisk lista: varje rad är ett skäl att läsa uppgiften, inte',
  'att ändra den. Kunskapsgymmet visar inledningen överst i kedjan a → b → c, så en del som inte använder talen får data',
  'som eleven inte behöver. Åtgärd efter läsning: `kgFristaendeDelar: true` och egna deltexter med bara de data varje del',
  'behöver (förebild Fy1 8.5, `agent/KVALITETSLYFT_FRISTAENDE_DELKORT_2026-12-16.md`). Ibland är det bättre att låta',
  'kedjan vara, till exempel när delen bygger på samma situation och läses bäst efter de andra delarna.', '',
  '| Bank | Kandidater | Uppgifter |', '|---|---:|---:|'];
const detaljer = [];
for (const [namn, fil] of BANKER) {
  const k = kandidater(lasBank(fil));
  rader.push(`| ${namn} | ${k.length} | ${new Set(k.map((x) => x.id)).size} |`);
  if (!k.length) continue;
  detaljer.push('', `## ${namn} (\`${fil}\`)`, '', '| Kort | Område | Inledning | Delens fråga |', '|---|---|---|---|');
  for (const x of k) detaljer.push(`| ${x.id}${x.et} | \`${x.omr}\` | ${x.intro.replace(/\|/g, '\\|')} | ${x.fraga.replace(/\|/g, '\\|')} |`);
}
const ut = path.join(ROT, 'granskning', '2026-12-16', 'fristaende-delkort.md');
fs.writeFileSync(ut, rader.concat(detaljer).join('\n') + '\n');
console.log(rader.slice(9).join('\n'));
console.log('Skrev', path.relative(ROT, ut));
