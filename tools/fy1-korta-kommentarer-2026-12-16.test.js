'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const {spelkort} = require('./variantnyckel');
const src = fs.readFileSync(require.resolve('../uppgifter.js'), 'utf8');
const bank = JSON.parse(src.slice(src.indexOf('['), src.lastIndexOf(']') + 1));
const svar = {
  "3.737": "3 m/s² (0–2 s), 0 (2–5 s), −6 m/s² (5–6 s)",
  "4.889": "Balansvågen jämför massor, och g påverkar båda sidor lika",
  "4.893": "Sladdens kraft uppåt på lampan och lampans kraft nedåt på sladden",
  "4.895": "Lagen drar lika hårt i repet. A vinner för att marken ger A en större friktionskraft än B",
  "4.1086": "Den fördubblas",
  "4.1087": "A:s acceleration är hälften så stor som B:s",
  "4.1102": "Den ökar lika mycket som den övre bokens tyngd",
  "4.1135": "Den beror på normalkraften och på materialen i ytorna",
  "4.1163": "Förlängningen tredubblas",
  "4.1164": "A sträcks 2,5 gånger så mycket som B",
  "4.1193": "Vinkelrätt ut från planet",
  "4.1194": "Vilofriktionen från planet",
  "4.1226": "Avståndet halveras",
  "4.1244": "Momentarmen för handens kraft blir större",
  "5.704": "Den blir fyra gånger så stor",
  "5.707": "Bil A har dubbelt så stor rörelseenergi",
  "5.806": "A har halva farten jämfört med B",
  "6.703": "Lika stort i alla tre",
  "6.722": "Lika stor som tyngden",
  "6.744": "Större area ger mindre tryck",
  "6.762": "0 K, alltså −273 °C",
  "7.263": "Den är oförändrad, 0 °C",
  "7.267": "Vattnet avdunstar och tar energi från huden",
  "8.5c": "Kylskåpet tillför värme till rummet.",
  "8.646": "Strömmen ökar och ersättningsresistansen minskar",
  "8.652": "Bladen går ihop, eftersom elektroner dras upp mot knappen",
  "8.654": "A är positivt laddad eller oladdad",
  "8.660": "Lampa 2 har kortslutits, så att strömmen går förbi den",
  "8.842": "De stöter bort varandra",
  "8.843": "Elektroner har flyttats från tröjan till ballongen",
  "8.845": "Sidan närmast staven",
  "8.851": "Elektroner leds till jorden och kulan blir oladdad",
  "9.473": "Ultraviolett strålning",
  "9.474": "Mikrovågor",
  "9.479": "En foton blått ljus",
  "9.480": "Den fördubblas",
  "9.487": "Några millimeter aluminium",
  "9.488": "Alfastrålning",
  "9.489": "Gammafotoner saknar laddning och växelverkar sällan med atomerna",
  "9.490": "Betastrålning",
  "9.498": "En positron och en neutrino",
  "9.499": "En proton i kärnan fångar en elektron och blir en neutron",
  "9.500": "Den sänder ut gammastrålning",
  "9.501": "Beta-minus",
  "9.502": "Beta-minus",
  "9.515": "En proton",
  "9.516": "En alfapartikel",
  "9.520": "Summan av masstalen och den totala elektriska laddningen",
  "9.522": "En heliumkärna med två protoner och två neutroner",
  "9.530": "Den starka kraften avtar inte med avståndet, och energin bildar nya kvarkpar",
  "9.533": "Den starka kraften har kort räckvidd, men den elektriska repulsionen verkar mellan alla protoner",
  "9.534": "Den elektromagnetiska kraften",
  "9.535": "De flesta neutriner passerar genom hela jorden utan att växelverka",
  "9.536": "Den elektriska repulsionen och den starka kraften",
  "9.559": "En elektron blir över i atomen och dessutom skapas en positron",
  "9.455": "Varje klyvning frigör nya neutroner som kan klyva fler kärnor",
  "9.456": "Att bromsa neutronerna så att de lättare klyver uran-235",
  "9.457": "De fångar fler neutroner och antalet klyvningar minskar",
  "9.465": "I stjärnornas inre",
  "9.466": "Helium",
  "9.469": "Massan minskar och energi frigörs",
  "9.472": "Bränslet måste vara extremt varmt och hållas inneslutet",
  "9.569": "Nukleonerna är svagare bundna i den nya kärnan än i järn-56"
};
const kort = new Map();
for (const q of bank) {
  for (const k of spelkort(q)) {
    if (!Object.hasOwn(svar, k.kortId)) continue;
    const d = k.del ? q.spelDelar.find(x => x.etikett === k.del) : q;
    kort.set(k.kortId, {q, d});
  }
}

test('Fy1 kapitel 3–9, samma rätta val, verktyg och kort', () => {
  assert.equal(kort.size, 63);
  for (const [id, {q, d}] of kort) {
    assert.notEqual(q.spel, false, id);
    assert.deepEqual(d.alternativ.filter(a => a.ratt).map(a => a.txt), [svar[id]], id);
    assert.equal(d.alternativ.length, ['8.5c', '9.490', '9.502'].includes(id) ? 3 : 4, id);
    for (const del of [q, ...(q.spelDelar || [])]) {
      assert.equal(del.miniräknare ?? q.miniräknare, true, id);
      assert.equal(del.geogebra ?? q.geogebra, false, id);
    }
  }
});

test('Varje rätt val har en egen förklaring som tillför något utöver svaret', () => {
  const sedda = new Set();
  for (const [id, {d}] of kort) {
    const k = d.alternativ.find(a => a.ratt).kommentar;
    assert.ok(k && k.length > 40 && !sedda.has(k), id);
    assert.doesNotMatch(k, /^(rätt[.!]|det stämmer|se facit)|du har /i, id);
    assert.notEqual(k.replace(/\.$/, ''), svar[id].replace(/\.$/, ''), id);
    sedda.add(k);
    for (const a of d.alternativ.filter(a => !a.ratt)) {
      assert.ok(a.kommentar && a.kommentar !== k, id);
    }
  }
});

test('Kylskåpet, felval och slutsats ger var sin del av förklaringen', () => {
  const alt = kort.get('8.5c').d.alternativ;
  const rätt = alt.find(a => a.ratt).kommentar;
  assert.match(rätt, /[Ee]lenergi.*värme.*stiger/);
  assert.match(alt.find(a => a.txt.includes('kyler')).kommentar, /baksidan/);
  assert.match(alt.find(a => a.txt.includes('påverkas')).kommentar, /sladden/);
  for (const a of alt.filter(a => !a.ratt)) {
    assert.doesNotMatch(a.kommentar, /temperaturen stiger|blir varmare|kompressorn/);
    assert.ok((rätt + a.kommentar).length <= 220);
  }
});

test('Energiutbyte och bevarad laddning, samma fysik i uppgift, kommentar och facit', () => {
  const korttext = id => JSON.stringify(kort.get(id).d);
  assert.match(kort.get('9.469').d.t, /uran-235.*väte till helium/);
  assert.doesNotMatch(korttext('9.569'), /järn har störst/i);
  assert.match(kort.get('9.569').d.s, /nästan högst.*svagare bundna/);
  assert.doesNotMatch(korttext('9.520'), /laddning(en|arna) \(atomnum/);
  assert.match(kort.get('9.520').d.s, /elektron med motsatt laddning/);
});
