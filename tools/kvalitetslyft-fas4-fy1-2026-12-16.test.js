'use strict';
/*
 * Kvalitetslyftet fas 4 (2026-12-16): handskriven återkoppling i 75 Fy1-kort, i två omgångar: kopplingar, kretsar och
 * nuklider (33) samt kärnfysikens övriga områden (42). Bygg: tools/bygg-fy1-aterkoppling-2026-12-16.py och
 * tools/bygg-fy1-aterkoppling-karnfysik-2026-12-16.py. Logg: agent/KVALITETSLYFT_FAS4_FY1_2026-12-16.md.
 * Webbläsarkontroll: tools/kvalitetslyft-fas4-fy1-2026-12-16.browser.cjs.
 */
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifter.js'), 'utf8'), c);
const BANK = JSON.parse(JSON.stringify(c.window.BANK));
const ren = (s) => String(s || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
const GENERISK = /^(pröva sambandet för de givna villkoren|(se|jämför med) förklaringen i facit|det är tvärtom|rätt|fel|detta stämmer)\.?$/i;

/* Kort-id → det rätta alternativet (rättningen ska vara oförändrad). 8.82c har tre rätta. */
const RATT = {
  '8.5c': ['Kylskåpet tillför värme till rummet.'],
  '8.37c': ['Skillnaden är för liten för en säker slutsats med dessa avrundade uppgifter.'],
  '8.46b': ['Strömmen, tiden och energin spelar också roll.'],
  '8.54a': ['Summan av strömmarna in är lika stor som summan ut.'],
  '8.54d': ['De är oförändrade.'],
  '8.93d': ['Den stora strömmen utvecklar värme i batteriets inre resistans.'],
  '8.95c': ['De är lika stora.'],
  '8.96b': ['Ja, totalströmmen är cirka 12,2 A.'],
  '8.96c': ['Den skyddar ledningarna mot överhettning genom att bryta vid överström.'],
  '8.98d': ['Nej, värmeeffekten kan inte överstiga den tillförda effekten.'],
  '8.99c': ['Seriekopplingen.'],
  '8.126a': ['Krets B, med parallellkopplade lampor.'],
  '8.126b': ['Parallellkopplingen.'],
  '8.126c': ['I serie slocknar alla. I parallellkopplingen lyser de andra vidare.'],
  '8.162c': ['Startmotorn får mindre ström och mindre effekt.'],
  '8.164c': ['Större totalström ger större inre spänningsfall och lägre polspänning.'],
  '8.8d': ['Den hoprullade kabeln avger värmen sämre.'],
  '8.76b': ['Fallet med våt hud.'],
  '8.76c': ['Våt hud har lägre resistans.'],
  '8.82c': ['Halvera längden.', 'Dubbla arean.', 'Välj ett material med halva resistiviteten.'],
  '9.21c': ['Den är oförändrad.'],
  '9.33a': ['Mycket energi krävs per partikel för att dela kärnan helt i fria protoner och neutroner.'],
  '9.33b': ['Den frigörs.'],
  '9.33c': ['Den frigörs.'],
  '9.36b': ['De har samma protonantal men olika neutronantal.'],
  '9.36c': ['De har samma antal och fördelning av elektroner.'],
  '9.40a': ['Isotoper.'],
  '9.40c': ['Alla har en elektron.'],
  '9.59b': ['Den ger hanterliga tal som är lättare att jämföra.'],
  '9.64a': ['Antalet protoner och neutroner tillsammans.'],
  '9.65c': ['Båda kan ge produkter med större total bindningsenergi.'],
  '9.67b': ['Den starka kärnkraften.'],
  '9.67c': ['De bidrar till bindningen utan att öka protonernas elektriska bortstötning.'],
  /* Andra omgången (kärnfysik, tools/bygg-fy1-aterkoppling-karnfysik-2026-12-16.py). */
  '9.10a': ["Radon-222, atomnummer 86."],
  '9.76b': ["Bly-206."],
  '9.110a': ["Uran-234, atomnummer 92."],
  '9.111a': ["Uran-235, atomnummer 92."],
  '9.119a': ["Radon-222, atomnummer 86."],
  '9.49b': ["Produkterna har lika stora rörelsemängder och Eₖ = p²/(2m)."],
  '9.111c': ["Deras sammanlagda rörelsemängd måste vara noll."],
  '9.69c': ["Till rörelseenergi hos produkterna och eventuell foton- eller neutrinoenergi."],
  '9.73c': ["Nej, de bestämmer bara den sammanlagda ändringen."],
  '9.8a': ["Energi som frigörs vid sönderfallet."],
  '9.26b': ["Den infångade elektronen ingår redan i moderatomens massa."],
  'KG-FY1-BP-04b': ["En positron bildas och atomernas elektronantal skiljer sig med ett."],
  '9.72c': ["När masskillnaden är mindre än två elektronmassor."],
  '9.47a': ["Beta-plus."],
  '9.47b': ["Beta-minus."],
  '9.47c': ["Beta-minus."],
  '9.47d': ["Beta-plus."],
  '9.1c': ["Nytt radon kan fyllas på samtidigt som det gamla sönderfaller."],
  '9.11c': ["Varje halvering lämnar hälften av det som fortfarande återstår."],
  '9.43a': ["I genomsnitt sker 15 radioaktiva sönderfall per sekund."],
  '9.79c': ["Aktiviteten minskar bara lite under brandvarnarens brukstid."],
  '9.80c': ["Man måste känna till startmängden argon och hur mycket argon som har stannat kvar."],
  '9.83c': ["Det finns så lite kol-14 kvar att bakgrund och små föroreningar får stor betydelse."],
  '9.2c': ["Andelen blir mindre men inte exakt noll."],
  '9.7a': ["Alfa."],
  '9.7b': ["Gamma."],
  '9.7c': ["Den avger mycket energi på en kort sträcka."],
  '9.283': ["Energin avges i en liten mängd levande vävnad nära källan."],
  '9.15c': ["Strålningen avger energi på en kort sträcka inne i lungvävnaden."],
  '9.89b': ["Alfastrålning."],
  '9.91c': ["Kortare tid, större avstånd och lämplig skyddsskärm."],
  '9.95c': ["Alfapartiklarna avger sin energi tätt på en kort sträcka."],
  '9.16c': ["En mindre massa uran-235 behövs."],
  '9.24c': ["De kan orsaka nya klyvningar av andra urankärnor."],
  '9.3c': ["De radioaktiva kärnorna fortsätter att sönderfalla."],
  '9.12c': ["Energin bevaras."],
  '9.28c': ["Två processer minskar mängden samtidigt."],
  '9.56b': ["Aktiviteten hinner minska mycket."],
  '9.56c': ["Transporten blir enklare, men aktiviteten finns kvar längre i patienten."],
  '9.92c': ["Strålningen koncentreras till tumören och frisk vävnad kan återhämta sig mellan behandlingarna."],
  '8.2a': ["Batteriets inre resistans begränsar också strömmen."],
  '9.55a': ["En träskål från 1600-talet."],
};

function kort(kid) {
  const hel = BANK.find((x) => x.id === kid);
  if (hel) return { q: hel, d: hel };
  const uid = kid.replace(/[a-z]$/, '');
  const q = BANK.find((x) => x.id === uid);
  assert.ok(q, uid);
  const d = q.spelDelar.find((x) => uid + x.etikett === kid);
  assert.ok(d, kid);
  return { q, d };
}

test('75 kort: varje alternativ har en egen kommentar, ingen är generisk', () => {
  assert.equal(Object.keys(RATT).length, 75);
  const alla = new Set();
  for (const kid of Object.keys(RATT)) {
    const { d } = kort(kid);
    assert.equal(d.svarstyp, 'alternativ', kid);
    for (const a of d.alternativ) {
      const k = ren(a.kommentar);
      assert.ok(k.length >= 60, `${kid}: för kort kommentar till ”${a.txt}”`);
      assert.doesNotMatch(k, GENERISK, `${kid}: ${a.txt}`);
      assert.doesNotMatch(k, /pröva sambandet|förklaringen i facit/i, `${kid}: ${a.txt}`);
      assert.ok(!alla.has(k), `${kid}: samma kommentar finns redan i ett annat kort eller alternativ`);
      alla.add(k);
    }
  }
});

test('rättningen är oförändrad: samma rätta alternativ och samma antal alternativ', () => {
  for (const [kid, ratt] of Object.entries(RATT)) {
    const { d } = kort(kid);
    assert.deepEqual(d.alternativ.filter((a) => a.ratt).map((a) => a.txt).sort(), ratt.slice().sort(), kid);
    assert.ok(d.alternativ.length >= 3, kid);
    if (ratt.length === 1) assert.equal(d.rättSvar, ratt[0], kid);
  }
});

test('ingen kommentar avslöjar ett tal ur en annan dels svar som inte redan står i kortet', () => {
  const tal = (x) => {
    const ut = [];
    const lagg = (v) => {
      if (typeof v !== 'number' || !isFinite(v)) return;
      for (const s of [String(+v.toPrecision(3)), String(+v.toPrecision(2)), String(Math.round(v))]) ut.push(s.replace('.', ','));
    };
    (Array.isArray(x) ? x.flat(3) : [x]).forEach(lagg);
    return [...new Set(ut)].filter((s) => s.replace(/[,0-]/g, '').length > 0);
  };
  for (const kid of Object.keys(RATT)) {
    const { q, d } = kort(kid);
    const synligt = ren(d.t) + ' | ' + d.alternativ.map((a) => ren(a.txt)).join(' | ');
    const kommentarer = d.alternativ.map((a) => ren(a.kommentar)).join(' | ');
    for (const annan of q.spelDelar || []) {
      if (annan === d) continue;
      for (const s of tal(annan.rättSvar)) {
        const re = new RegExp(`(^|[^0-9,])${s.replace(',', '\\,')}(?![0-9])`);
        if (re.test(kommentarer)) assert.ok(re.test(synligt), `${kid}: talet ${s} (del ${annan.etikett}) står i en kommentar`);
      }
    }
  }
});

test('Fy1 har inga ”Pröva sambandet …” eller ”Se förklaringen i facit.” kvar', () => {
  const s = JSON.stringify(BANK);
  assert.doesNotMatch(s, /Pröva sambandet för de givna villkoren/);
  assert.doesNotMatch(s, /"kommentar":"Se förklaringen i facit\.?"/);
});

test('kommentarerna utgår från tankefelet i just det svaret (stickprov)', () => {
  const k = (kid, txt) => ren(kort(kid).d.alternativ.find((a) => a.txt === txt).kommentar);
  assert.match(k('8.5c', 'Kylskåpet kyler hela rummet.'), /vart tar värmen vägen\?.*baksidan/);
  assert.match(k('8.96b', 'Nej, totalströmmen är cirka 2,8 A.'), /kilowatt/);
  assert.match(k('8.76b', 'Inget av fallen.'), /samma enhet/);
  assert.match(k('8.95c', 'Resistorns spänning är ems plus batteriets inre spänningsfall.'), /dras ifrån/);
  assert.match(k('8.126c', 'I serie lyser de andra vidare. I parallellkopplingen slocknar alla.'), /bytt plats/);
  assert.match(k('9.36b', 'De har samma neutronantal men olika protonantal.'), /bytt plats/);
  assert.match(k('9.59b', 'Den betyder att atomers massor ändras.'), /byta enhet/);
  assert.match(k('9.65c', 'Alla reaktioner frigör energi oavsett produkter.'), /järnkärnor/);
  assert.match(k('9.10a', 'Radon-226, atomnummer 86.'), /masstalet måste också ändras/);
  assert.match(k('9.2c', 'Andelen blir exakt noll efter tre skikt.'), /tre tredjedelar/);
  assert.match(k('9.26b', 'Elektroner har ingen massa.'), /0,00055 u/);
  assert.match(k('9.47d', 'Beta-minus.'), /9 protoner och 6 neutroner/);
  assert.match(k('9.91c', 'Endast att byta dosenhet från mSv till µSv.'), /1 000 µSv/);
  assert.match(k('9.56c', 'Transporten blir svårare och aktiviteten minskar snabbare i patienten.'), /vänt på/);
});
