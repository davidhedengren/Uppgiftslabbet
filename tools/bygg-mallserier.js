#!/usr/bin/env node
'use strict';
/* Bygger listan över mallserier och generisk återkoppling (kvalitetslyftet fas 1, 2026-12-16).
 *
 *   node tools/bygg-mallserier.js            skriver granskning/2026-12-16/mallserier.{md,json}
 *                                             och granskning/2026-12-16/aterkoppling.{md,json}
 *   node tools/bygg-mallserier.js --kontroll  skriver inget, avslutar med kod 1 om filerna inte
 *                                             stämmer med bankerna (för den som vill hålla dem aktuella)
 *
 * Skriptet läser bara bankerna. Det ändrar inga uppgifter: en mallserie är en anledning att läsa
 * uppgifterna tillsammans, inte ett bevis för att de måste skrivas om. Utdata är deterministisk
 * (ingen tidsstämpel), så att en ny körning bara ger diff när bankerna har ändrats.
 */
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const V = require('./variantnyckel.js');
const { generiskKommentar, upprepadeInledningar } = require('./granska-uppgifter.js');

const ROT = path.resolve(__dirname, '..');
const UTMAPP = path.join(ROT, 'granskning', '2026-12-16');
const BANKER = [
  { fil: 'uppgifterma1.js', kod: 'ma1', namn: 'Ma1', struktur: 'strukturma1.js', omr: 'OMRMA1' },
  { fil: 'uppgifterma2.js', kod: 'ma2', namn: 'Ma2', struktur: 'strukturma2.js', omr: 'OMRMA2' },
  { fil: 'uppgiftermato1.js', kod: 'mato1', namn: 'Ma3c', struktur: 'strukturmato1.js', omr: 'OMRMATO1' },
  { fil: 'uppgiftermato2.js', kod: 'mato2', namn: 'Ma4', struktur: 'strukturmato2.js', omr: 'OMRMATO2' },
  { fil: 'uppgiftermatf1.js', kod: 'matf1', namn: 'Ma5', struktur: 'strukturmatf1.js', omr: 'OMRMATF1' },
  { fil: 'uppgifter.js', kod: 'fy1', namn: 'Fy1', struktur: 'struktur.js', omr: 'OMR' },
  { fil: 'uppgifter2.js', kod: 'fy2', namn: 'Fy2', struktur: 'struktur2.js', omr: 'OMR2' },
  { fil: 'uppgifterai.js', kod: 'ai', namn: 'AI1', struktur: 'strukturai.js', omr: 'OMRAI', utanforJamforelse: true },
];

function globaler(fil) {
  const sb = { window: {} };
  vm.createContext(sb);
  new vm.Script(fs.readFileSync(path.join(ROT, fil), 'utf8'), { filename: fil }).runInContext(sb, { timeout: 30000 });
  return sb.window;
}
function lasBank(fil) {
  const g = globaler(fil);
  const namn = Object.keys(g).filter((k) => /^BANK/i.test(k) && Array.isArray(g[k]));
  if (namn.length !== 1) throw new Error(`${fil}: väntade en BANK-array`);
  return g[namn[0]];
}
function omradesnamn(b) {
  const omr = globaler(b.struktur)[b.omr] || {}, ut = {};
  for (const kap of Object.keys(omr)) for (const [k, v] of Object.entries(omr[kap] || {})) ut[k] = typeof v === 'string' ? v : (v && (v.namn || v.titel)) || k;
  return ut;
}
const kort = (s, n) => { const t = String(s); return t.length > n ? `${t.slice(0, n - 1)}…` : t; };
const md = (s) => String(s).replace(/\|/g, '\\|').replace(/\r?\n/g, ' ');
const unika = (a) => [...new Set(a.filter((x) => x !== undefined && x !== null && x !== ''))];
const familjText = (f) => (Array.isArray(f) ? f.join(' / ') : String(f || ''));
const efterId = (a, b) => String(a).localeCompare(String(b), 'sv', { numeric: true });

function analyseraBank(b) {
  const bank = lasBank(b.fil), namn = omradesnamn(b);
  const anv = V.mallserier(bank, { metod: 'anvandare' });
  const serier = V.mallserier(bank).map((g) => ({
    omr: g.omr,
    omrNamn: namn[g.omr] || g.omr,
    nyckel: g.nyckel,
    id: g.uppgifter.map((u) => String(u.id)),
    traningsnivaer: unika(g.uppgifter.map((u) => u.traningsniva)).sort(),
    familjer: unika(g.uppgifter.map((u) => familjText(u.familj))).sort(),
    exempel: kort(V.renText(g.uppgifter[0].t), 220),
  })).sort((x, y) => x.omr.localeCompare(y.omr, 'sv') || efterId(x.id[0], y.id[0]));
  const kortserier = V.kortserier(bank).map((g) => ({
    omr: g.omr,
    omrNamn: namn[g.omr] || g.omr,
    nyckel: g.nyckel,
    kort: g.kort.map((k) => k.kortId),
    antalUppgifter: new Set(g.kort.map((k) => k.ursprungsId)).size,
    traningsnivaer: unika(g.kort.map((k) => k.traningsniva)).sort(),
    exempel: kort(V.renText(g.kort[0].html), 160),
  })).sort((x, y) => x.omr.localeCompare(y.omr, 'sv') || efterId(x.kort[0], y.kort[0]));

  /* Återkoppling: flervalskort som Kunskapsgymmet visar (spel !== false) och deras kommentarer. */
  const aterkoppling = [];
  for (const u of bank) {
    if (!u || u.spel === false) continue;
    for (const k of V.spelkort(u)) {
      const del = k.del && Array.isArray(u.spelDelar) ? u.spelDelar.find((d, i) => String((d && d.etikett) || String.fromCharCode(97 + i)).toLowerCase() === k.del) : null;
      const alt = del ? del.alternativ : (Array.isArray(u.spelDelar) && u.spelDelning === 'deluppgifter' ? null : u.alternativ);
      if (!Array.isArray(alt)) continue;
      let felGen = 0, rattGen = 0, tomma = 0; const texter = [];
      for (const a of alt) {
        if (!a || typeof a !== 'object') continue;
        const ratt = a.ratt === true || a.rätt === true || a.correct === true;
        const t = typeof a.kommentar === 'string' ? a.kommentar.trim() : '';
        if (t && generiskKommentar(t)) { if (ratt) rattGen++; else felGen++; texter.push(V.renText(t)); }
        else if (!t && !ratt) tomma++;
      }
      if (felGen || rattGen || tomma) aterkoppling.push({ kort: k.kortId, omr: u.omr, omrNamn: namn[u.omr] || u.omr, generiskaFel: felGen, generiskaRatt: rattGen, tommaFel: tomma, texter: unika(texter) });
    }
  }
  const inledningar = upprepadeInledningar(bank).map((x) => ({ omr: x.omr, omrNamn: namn[x.omr] || x.omr, inledning: x.inledning, antal: x.poster.length, antalIOmradet: x.antalIOmradet, id: x.poster.map((p) => p.id) }))
    .sort((x, y) => x.omr.localeCompare(y.omr, 'sv') || x.inledning.localeCompare(y.inledning, 'sv'));
  aterkoppling.sort((x, y) => x.omr.localeCompare(y.omr, 'sv') || efterId(x.kort, y.kort));
  return {
    fil: b.fil, kod: b.kod, namn: b.namn, utanforJamforelse: !!b.utanforJamforelse,
    uppgifter: bank.length,
    anvandarmetod: { grupper: anv.length, uppgifter: anv.reduce((s, g) => s + g.uppgifter.length, 0) },
    mallserier: serier,
    inledningar,
    kortserier,
    aterkoppling,
  };
}

function skrivMallserierMd(res) {
  const r = [];
  const jmf = res.filter((b) => !b.utanforJamforelse);
  const summa = (f) => jmf.reduce((s, b) => s + f(b), 0);
  r.push('# Mallserier i bankerna (kvalitetslyftet fas 1)', '',
    'Byggd med `node tools/bygg-mallserier.js` ur bankerna i Uppgiftslabbet. Variantnyckeln definieras i',
    '`tools/variantnyckel.js` (version ' + V.VERSION + '). Se `agent/KVALITETSLYFT_FAS1_2026-12-16.md`.', '',
    '**En mallserie är en anledning att läsa uppgifterna tillsammans, inte ett bevis för att de måste skrivas om.**',
    'Behåll mängdträningen men variera vad eleven gör (beräkna baklänges, granska ett påstående, tolka ett diagram).', '',
    '## Metod', '',
    '- **Mallserie:** minst tre uppgifter i samma bank och område (`omr`) vars huvudtext `t` har minst 90 tecken, saknar',
    '  tabell och figur, och blir likadan när talen ersätts med `#` och mellanrum jämnas ut.',
    '- **Användarens metod** (granskningen 2026-12-16) ersätter bara tal av formen `12` och `1,5`. Den gav 61 grupper och',
    '  203 uppgifter på commit e864629 (27 664 huvuduppgifter i Ma1–Ma5 och Fy1–Fy2), och samma skript ger samma siffror',
    '  där. **Variantnyckeln** behandlar dessutom tusentalsavgränsare (`1 200`, `1\\,200`) och LaTeX-decimaler (`1{,}5`)',
    '  som ett tal och skiljer inte på versaler. Den hittar därför några fler grupper.',
    '- **Kortserie:** samma sak för korten som Kunskapsgymmet visar (delkort räknas för sig, med inledning och fråga),',
    '  utan längdkrav och med figurer som ordet [figur]. Minst tre olika uppgifter i samma område. Det är underlaget för',
    '  slumpningen i fas 3.', '',
    '## Sammanfattning', '',
    '| Bank | Uppgifter | Användarens metod: grupper | uppgifter | Variantnyckel: grupper | uppgifter | Kortserier | kort |',
    '|---|---:|---:|---:|---:|---:|---:|---:|');
  for (const b of res) r.push(`| ${b.namn}${b.utanforJamforelse ? ' (utanför jämförelsen)' : ''} | ${b.uppgifter} | ${b.anvandarmetod.grupper} | ${b.anvandarmetod.uppgifter} | ${b.mallserier.length} | ${b.mallserier.reduce((s, g) => s + g.id.length, 0)} | ${b.kortserier.length} | ${b.kortserier.reduce((s, g) => s + g.kort.length, 0)} |`);
  r.push(`| **Ma1–Ma5, Fy1–Fy2** | ${summa((b) => b.uppgifter)} | ${summa((b) => b.anvandarmetod.grupper)} | ${summa((b) => b.anvandarmetod.uppgifter)} | ${summa((b) => b.mallserier.length)} | ${summa((b) => b.mallserier.reduce((s, g) => s + g.id.length, 0))} | ${summa((b) => b.kortserier.length)} | ${summa((b) => b.kortserier.reduce((s, g) => s + g.kort.length, 0))} |`, '');

  r.push('## Mallserier per bank och område', '');
  for (const b of res) {
    if (!b.mallserier.length) continue;
    r.push(`### ${b.namn} (\`${b.fil}\`)`, '', '| Område | Uppgifter | Nivå | Familj | Exempel |', '|---|---|---|---|---|');
    for (const g of b.mallserier) r.push(`| ${md(g.omrNamn)} (\`${g.omr}\`) | ${g.id.join(', ')} | ${g.traningsnivaer.join(', ')} | ${md(kort(g.familjer.join('; '), 60))} | ${md(g.exempel)} |`);
    r.push('');
  }
  r.push('## Samma inledning många gånger i ett område', '',
    'De fyra första orden med matematik som § och tal som #. Flaggas när minst 8 uppgifter och minst 20 % av området',
    'delar inledningen. Inledningar som börjar med en vanlig instruktion (Lös, Beräkna, Bestäm …) räknas inte.',
    'Behåll inledningen när den behövs; i en kort fråga kan funktionen ofta stå direkt.', '',
    '| Bank | Område | Inledning | Antal | av | Första id:n |', '|---|---|---|---:|---:|---|');
  for (const b of res) for (const x of b.inledningar) r.push(`| ${b.namn} | ${md(x.omrNamn)} (\`${x.omr}\`) | ${md(x.inledning)} … | ${x.antal} | ${x.antalIOmradet} | ${md(kort(x.id.join(', '), 70))} |`);
  r.push('');
  r.push('## Kortserier per bank och område', '',
    'Kort i Kunskapsgymmet med samma text när talen bortses från, från minst tre olika uppgifter i samma område.',
    'Många är avsiktlig mängdträning (”Lös ekvationen …”). Slumpningen i fas 3 ska sprida dem, inte ta bort dem.', '');
  for (const b of res) {
    if (!b.kortserier.length) continue;
    r.push(`### ${b.namn}`, '', '| Område | Kort | Uppgifter | Nivå | Exempel |', '|---|---|---:|---|---|');
    for (const g of b.kortserier) r.push(`| \`${g.omr}\` | ${md(kort(g.kort.join(', '), 120))} (${g.kort.length}) | ${g.antalUppgifter} | ${g.traningsnivaer.join(', ')} | ${md(kort(g.exempel, 110))} |`);
    r.push('');
  }
  return r.join('\n');
}

function skrivAterkopplingMd(res) {
  const r = [];
  r.push('# Generisk återkoppling i Kunskapsgymmets flervalskort (kvalitetslyftet fas 1)', '',
    'Byggd med `node tools/bygg-mallserier.js`. Underlag för fas 4 (pedagogisk återkoppling). Listan gäller kort som',
    'Kunskapsgymmet visar (`spel` inte `false`, delkort för sig). Generiska kommentarer känns igen med',
    '`GENERISKA_KOMMENTARER` i `tools/granska-uppgifter.js`, till exempel ”Pröva sambandet för de givna villkoren.” och',
    '”Se förklaringen i facit.”. Användaren räknade 2026-12-16 150 svarsalternativ i 73 spelbara Fy1-kort med den första.', '',
    '| Bank | Kort med generisk kommentar på fel svar | sådana alternativ | Kort med generisk kommentar på rätt svar | Fel alternativ utan kommentar |',
    '|---|---:|---:|---:|---:|');
  for (const b of res) {
    const a = b.aterkoppling;
    r.push(`| ${b.namn} | ${a.filter((x) => x.generiskaFel).length} | ${a.reduce((s, x) => s + x.generiskaFel, 0)} | ${a.filter((x) => x.generiskaRatt).length} | ${a.reduce((s, x) => s + x.tommaFel, 0)} |`);
  }
  r.push('');
  for (const b of res) {
    if (!b.aterkoppling.length) continue;
    r.push(`## ${b.namn} (\`${b.fil}\`)`, '', '| Område | Kort | Generiska på fel svar | på rätt svar | Fel utan kommentar | Kommentarer |', '|---|---|---:|---:|---:|---|');
    for (const x of b.aterkoppling) r.push(`| \`${x.omr}\` | ${x.kort} | ${x.generiskaFel} | ${x.generiskaRatt} | ${x.tommaFel} | ${md(x.texter.join(' / '))} |`);
    r.push('');
  }
  return r.join('\n');
}

function bygg() {
  const res = BANKER.map(analyseraBank);
  const json = (obj) => `${JSON.stringify(obj, null, 1)}\n`;
  return {
    'mallserier.json': json({ variantnyckelVersion: V.VERSION, banker: res.map(({ aterkoppling, ...rest }) => rest) }),
    'mallserier.md': `${skrivMallserierMd(res)}\n`,
    'aterkoppling.json': json({ banker: res.map((b) => ({ fil: b.fil, kod: b.kod, namn: b.namn, kort: b.aterkoppling })) }),
    'aterkoppling.md': `${skrivAterkopplingMd(res)}\n`,
  };
}

function main() {
  const filer = bygg();
  if (process.argv.includes('--kontroll')) {
    const inaktuella = Object.entries(filer).filter(([f, inn]) => !fs.existsSync(path.join(UTMAPP, f)) || fs.readFileSync(path.join(UTMAPP, f), 'utf8') !== inn).map(([f]) => f);
    if (inaktuella.length) { console.log(`Inaktuella: ${inaktuella.join(', ')}. Kör node tools/bygg-mallserier.js.`); process.exitCode = 1; }
    else console.log('Mallserielistan stämmer med bankerna.');
    return;
  }
  fs.mkdirSync(UTMAPP, { recursive: true });
  for (const [f, inn] of Object.entries(filer)) fs.writeFileSync(path.join(UTMAPP, f), inn, 'utf8');
  console.log(`Skrev ${Object.keys(filer).map((f) => path.join('granskning', '2026-12-16', f)).join(', ')}.`);
}

module.exports = { bygg, BANKER };
if (require.main === module) main();
