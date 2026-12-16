#!/usr/bin/env node
'use strict';
/*
 * Dubbla förklaringar i flervalskort (kvalitetslyft fas 4, användarens finslipning 2026-12-16, punkt 1).
 *
 * När eleven väljer fel visar Kunskapsgymmet (kollaAlt) kommentaren till det valda felalternativet och till alla
 * rätta alternativ. Om de två säger nästan samma sak läser eleven samma förklaring två gånger. Listan jämför
 * varje felkommentar med varje rätt kommentar i samma kort och tar med par som delar en hel mening eller många
 * innehållsord. Den är heuristisk: varje kort läses och ändras för hand (aldrig massändring).
 *
 *   node tools/bygg-dubbla-forklaringar-lista.js [bankfil …]   # standard: Fy1, Ma1 och Ma3c
 * Skriver granskning/2026-12-16/dubbla-forklaringar.md och .json.
 */
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const ROT = path.resolve(__dirname, '..');
const BANKER = process.argv.slice(2).length ? process.argv.slice(2) : ['uppgifter.js', 'uppgifterma1.js', 'uppgiftermato1.js'];
const NAMN = { 'uppgifter.js': 'Fy1', 'uppgifter2.js': 'Fy2', 'uppgifterma1.js': 'Ma1', 'uppgifterma2.js': 'Ma2', 'uppgiftermato1.js': 'Ma3c', 'uppgiftermato2.js': 'Ma4', 'uppgiftermatf1.js': 'Ma5' };
const GRANS_ORD = 0.5;   // andel gemensamma innehållsord i den kortare kommentaren
const MIN_ORD = 6;       // kortare kommentarer än så tas inte med på ordlikhet

const STOPP = new Set(('och att det den som med för till från inte eller men när där hur vad vilken vilket vilka också '
  + 'därför eftersom alltså samma andra annan blir blev bara kommer finns måste skulle kunna eleven svaret alternativet '
  + 'rätt fel här detta dessa sedan efter innan under över mellan utan genom mycket mindre större lika varje alla ingen '
  + 'något några hela ändå redan just både dock than').split(' '));

function lasBank(fil) {
  const ctx = { window: {} };
  vm.runInNewContext(fs.readFileSync(path.join(ROT, fil), 'utf8'), ctx);
  return Object.values(ctx.window).find(Array.isArray);
}

const ren = (s) => String(s || '').replace(/<[^>]+>/g, ' ').replace(/\\[()[\]]/g, ' ').replace(/\s+/g, ' ').trim();
const meningar = (s) => ren(s).split(/(?<=[.!?])\s+/).map((m) => m.toLowerCase().replace(/[.!?]$/, '').trim()).filter((m) => m.split(' ').length >= 5);
const ord = (s) => new Set(ren(s).toLowerCase().split(/[^a-zåäöéü0-9{},]+/).filter((w) => w.length >= 4 && !STOPP.has(w)));

function kort(bank) {
  const ut = [];
  for (const q of bank) {
    if (Array.isArray(q.alternativ) && q.alternativ.length) ut.push({ id: q.id, alt: q.alternativ });
    for (const d of q.spelDelar || []) {
      if (Array.isArray(d.alternativ) && d.alternativ.length) ut.push({ id: q.id + (d.etikett || ''), alt: d.alternativ });
    }
  }
  return ut;
}

function jamfor(k) {
  const fynd = [];
  const ratt = k.alt.filter((a) => a.ratt && ren(a.kommentar));
  const fel = k.alt.filter((a) => !a.ratt && ren(a.kommentar));
  for (const r of ratt) {
    const rm = new Set(meningar(r.kommentar));
    const ro = ord(r.kommentar);
    for (const f of fel) {
      const gemensamma = meningar(f.kommentar).filter((m) => rm.has(m));
      const fo = ord(f.kommentar);
      const minst = Math.min(fo.size, ro.size);
      const delat = [...fo].filter((w) => ro.has(w)).length;
      const andel = minst ? delat / minst : 0;
      if (gemensamma.length || (minst >= MIN_ORD && andel >= GRANS_ORD)) {
        fynd.push({ andel: Math.round(andel * 100) / 100, meningar: gemensamma.length, fel: f.txt, felKommentar: ren(f.kommentar), ratt: r.txt, rattKommentar: ren(r.kommentar) });
      }
    }
  }
  return fynd;
}

const resultat = [];
for (const fil of BANKER) {
  for (const k of kort(lasBank(fil))) {
    const f = jamfor(k);
    if (f.length) resultat.push({ bank: NAMN[fil] || fil, id: k.id, toppandel: Math.max(...f.map((x) => x.andel)), par: f });
  }
}
resultat.sort((a, b) => a.bank.localeCompare(b.bank) || b.toppandel - a.toppandel);

const md = ['# Dubbla förklaringar i flervalskort', '',
  `Byggd med \`node tools/bygg-dubbla-forklaringar-lista.js\`. Ett par tas med när felkommentaren och den rätta kommentaren `
  + `delar en hel mening, eller när minst ${GRANS_ORD * 100} % av innehållsorden i den kortare är gemensamma. `
  + 'Heuristisk lista: läs varje kort och ändra för hand.', ''];
for (const bank of [...new Set(resultat.map((r) => r.bank))]) {
  const rader = resultat.filter((r) => r.bank === bank);
  md.push(`## ${bank} (${rader.length} kort)`, '');
  for (const r of rader) {
    md.push(`### ${r.id} (andel ${r.toppandel})`, '');
    for (const p of r.par) {
      md.push(`- Fel ”${p.fel}”: ${p.felKommentar}`, `  - Rätt ”${p.ratt}”: ${p.rattKommentar}`, `  - Gemensamma meningar ${p.meningar}, ordandel ${p.andel}`);
    }
    md.push('');
  }
}
const ut = path.join(ROT, 'granskning', '2026-12-16');
fs.writeFileSync(path.join(ut, 'dubbla-forklaringar.md'), md.join('\n'));
fs.writeFileSync(path.join(ut, 'dubbla-forklaringar.json'), JSON.stringify(resultat, null, 1) + '\n');
const antal = {};
for (const r of resultat) antal[r.bank] = (antal[r.bank] || 0) + 1;
console.log(Object.entries(antal).map(([b, n]) => `${b} ${n}`).join(', ') || 'inga fynd');
